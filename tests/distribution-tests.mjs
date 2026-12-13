import {readFileSync} from 'node:fs';
import {expectedLayout,verifyManifest} from '../tools/drive-checklist.mjs';
function runBenchmark(fixture){
 const sources=fixture.sources, canonical=new Map(), byId=new Map(sources.map(s=>[s.id,s])), unique=[];
 for(const s of sources){const k=s.lines.join("\n");if(!canonical.has(k)){canonical.set(k,s.id);unique.push(s)}}
 const compare=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const facts=fixture.expected.facts;
 function pass(mode){let processed=[],reads=0,bytes=0;const read=s=>{reads+=s.lines.length;bytes+=s.lines.join("\n").length;if(!processed.includes(s.id))processed.push(s.id)};
 // The baseline restarts from scratch after the first half; the checkpoint variant resumes.
 for(const s of unique.slice(0,fixture.interruptAfter))read(s);
 const prior=JSON.stringify({processed});if(mode==="restart"){processed=[];for(const s of unique)read(s)}else{processed=JSON.parse(prior).processed;for(const s of unique.filter(s=>!processed.includes(s.id)))read(s)}
 const supported=facts.filter(f=>{const s=byId.get(f.source);return processed.includes(f.source)&&s?.lines[f.line-1]===f.quote});
 return {mode,uniqueSources:processed.length,readUnits:reads,duplicateReadUnits:reads-unique.reduce((n,s)=>n+s.lines.length,0),charactersRead:bytes,sourceQuoteChecks:supported.length,sourceQuoteErrors:facts.length-supported.length,continuity:unique.every(s=>processed.includes(s.id)),coverageUnits:unique.reduce((n,s)=>n+s.lines.length,0)};
 }
 const baseline=pass("restart"),checkpoint=pass("checkpoint");const checks=[
 ["unique canonical count",unique.length===fixture.expected.uniqueSources],
 ["physical sources",sources.length===fixture.expected.physicalSources],
 ["grounded fact references",baseline.sourceQuoteErrors===0&&checkpoint.sourceQuoteErrors===0],
 ["complete coverage after interruption",baseline.continuity&&checkpoint.continuity],
 ["same grounded output",baseline.sourceQuoteChecks===checkpoint.sourceQuoteChecks],
 ["no duplicate read with checkpoint",checkpoint.duplicateReadUnits===0],
 ["naive vs deduplicated amount",fixture.expected.naiveTotal===400+400+200&&fixture.expected.uniqueClaimTotal===400+200],
 ["unverified claim remains open",fixture.expected.unverifiedClaim===200&&fixture.expected.finalLegalEntitlement===null]
 ];
 return {baseline,checkpoint,checks:checks.map(([name,ok])=>({name,ok})),limitations:"Deterministic source replay, not a model benchmark. No measured token, latency, hallucination or legal accuracy comparison."};
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const fixture=read('../examples/synthetic-linked-cases/fixture.json'),spec=read('../templates/SCHEMAS.json');
const layout=expectedLayout(spec,'DEMO',fixture.cases),observed=layout.objects.map((o,i)=>({...o,id:'TEST-OBJECT-'+i,parentVerified:true,...(o.type==='document'?{nonempty:true}:{})}));
const wrong=JSON.parse(JSON.stringify(observed));wrong.find(o=>o.type==='spreadsheet').tabs.WBS[0]='WRONG';
const checks=[{name:'complete synthetic manifest',ok:verifyManifest(layout,observed).ok},{name:'duplicate detected',ok:!verifyManifest(layout,[...observed,observed[0]]).ok},{name:'missing object detected',ok:!verifyManifest(layout,observed.slice(1)).ok},{name:'wrong header detected',ok:!verifyManifest(layout,wrong).ok},{name:'single case layout at root',ok:!expectedLayout(spec,'DEMO',['CASE-A']).objects.some(x=>x.path.includes('/DAVALAR'))}];
const benchmark=runBenchmark(fixture);console.log(JSON.stringify({checks,benchmark},null,2));if([...checks,...benchmark.checks].some(x=>!x.ok))process.exitCode=1;
