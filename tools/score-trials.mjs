// Optional, offline analysis of actual recorded paired trials. Does not run models or contact Drive.
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
export function summarizeTrials(records){
 if(!Array.isArray(records)||records.length===0)throw Error("Provide a nonempty array of observed trial records");
 const counts=["verified_unique_units","correct_references","incorrect_claims","checked_claims","repeated_read_units","input_tokens","output_tokens","cached_tokens","tool_calls"],bools=["resumed_correctly","original_ids_preserved"];
 const unique=new Set(),pairs=new Map();
 for(const r of records){
  if(!r||typeof r!=="object"||Array.isArray(r))throw Error("Invalid trial record");
  for(const k of ["run_id","paired_trial","model_version","connector","settings_id","evidence_id"])if(typeof r[k]!=="string"||!r[k].trim())throw Error("Missing "+k);
  if(unique.has(r.run_id))throw Error("Duplicate run ID");unique.add(r.run_id);
  if(!["restart","checkpoint"].includes(r.mode)||!["completed","failed","interrupted"].includes(r.outcome))throw Error("Invalid mode/outcome");
  if(r.source_units!==12||r.required_references!==7)throw Error("Unexpected fixture denominator");
  for(const k of counts)if(r[k]!==null&&(!Number.isSafeInteger(r[k])||r[k]<0))throw Error("Invalid/missing "+k);
  for(const k of bools)if(r[k]!==null&&typeof r[k]!=="boolean")throw Error("Invalid/missing "+k);
  if(r.elapsed_seconds!==null&&(!Number.isFinite(r.elapsed_seconds)||r.elapsed_seconds<0))throw Error("Invalid/missing elapsed_seconds");
  if((r.verified_unique_units??0)>12||(r.correct_references??0)>7)throw Error("Coverage exceeds denominator");
  if((r.incorrect_claims===null)!==(r.checked_claims===null)||r.incorrect_claims!==null&&r.incorrect_claims>r.checked_claims)throw Error("Invalid claim denominator");
  if(r.cached_tokens!==null&&(r.input_tokens===null||r.cached_tokens>r.input_tokens))throw Error("Invalid cached input token subset");
  if(!["independent","producer","unreviewed"].includes(r.review_type))throw Error("Unknown review type");
  if(!Array.isArray(r.limitations)||r.limitations.some(x=>typeof x!=="string"))throw Error("Invalid limitations");
  const p=pairs.get(r.paired_trial)||{};if(p[r.mode])throw Error("Duplicate mode for pair");p[r.mode]=r;pairs.set(r.paired_trial,p);
 }
 const results=[],metrics=["verified_unique_units","correct_references","repeated_read_units","input_tokens","output_tokens","total_tokens","cached_tokens","elapsed_seconds","tool_calls","factual_error_rate"];
 const get=(r,k)=>k==="total_tokens"?r.input_tokens===null||r.output_tokens===null?null:r.input_tokens+r.output_tokens:k==="factual_error_rate"?r.checked_claims>0&&r.incorrect_claims!==null?r.incorrect_claims/r.checked_claims:null:r[k];
 for(const [id,p] of pairs){
  if(!p.restart||!p.checkpoint){results.push({pair:id,status:"unpaired",delta:null});continue;}
  const a=p.restart,b=p.checkpoint;
  if(["model_version","connector","settings_id"].some(k=>a[k]!==b[k]))throw Error("Noncomparable pair "+id);
  const qualityComparable=[a,b].every(r=>r.outcome==="completed"&&r.verified_unique_units===12&&r.correct_references===7&&r.checked_claims>0&&r.incorrect_claims===0&&r.review_type==="independent");
  const continuity=b.resumed_correctly===true&&b.original_ids_preserved===true;
  const delta=Object.fromEntries(metrics.map(k=>{const x=get(a,k),y=get(b,k);return [k,x===null||y===null?null:y-x]}));
  results.push({pair:id,status:a.outcome==="completed"&&b.outcome==="completed"?"completed":"incomplete",qualityComparable,continuity,delta});
 }
 const valid=results.filter(r=>r.status==="completed"&&r.qualityComparable&&r.continuity);
 const aggregate=Object.fromEntries(metrics.map(k=>{const v=valid.map(r=>r.delta[k]).filter(x=>x!==null);return [k,{paired_n:v.length,mean_delta:v.length?v.reduce((a,b)=>a+b,0)/v.length:null}]}));
 return {runs:records.length,outcomes:Object.fromEntries(["completed","failed","interrupted"].map(x=>[x,records.filter(r=>r.outcome===x).length])),pairs:results,eligiblePairs:valid.length,aggregate,limitations:"Input records must come from observed trials and review evidence. This calculator cannot authenticate telemetry or reviewer independence. Missing measurements stay null. Deltas are checkpoint minus restart. No causal claim from this aggregation alone."};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){try{console.log(JSON.stringify(summarizeTrials(JSON.parse(readFileSync(process.argv[2],'utf8'))),null,2));}catch(e){console.error(e.message);process.exitCode=1;}}
