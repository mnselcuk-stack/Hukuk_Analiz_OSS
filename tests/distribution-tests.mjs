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
 const baseline=pass("restart"),checkpoint=pass("checkpoint");const a=byId.get("DOC-A"),b=byId.get("DOC-B"),rule=byId.get("DOC-RULE");
 const proposed=/proposed (\d+) test units; realized (\d+) test units/.exec(a?.lines[1]||"");
 const claimA=/difference of (\d+) test units/.exec(a?.lines[2]||"");
 const claimB=/X difference of (\d+) and separate Y of (\d+) test units/.exec(b?.lines[1]||"");
 const x=proposed?Number(proposed[1])-Number(proposed[2]):null;
 const aClaim=claimA?Number(claimA[1]):null,bX=claimB?Number(claimB[1]):null,bY=claimB?Number(claimB[2]):null;
 const sameOperation=b?.lines[2]?.includes("counted once across cases")===true;
 const yUnsupported=b?.lines[3]?.includes("no independent realization record for Y")===true;
 const ruleBlocks=rule?.lines[1]?.includes("cannot be treated as a verified entitlement")===true;
 const complete=[aClaim,bX,bY].every(Number.isFinite);
 const derived={x,aClaim,bX,bY,naiveTotal:complete?aClaim+bX+bY:null,uniqueClaimTotal:complete&&sameOperation&&aClaim===bX?aClaim+bY:null,unverifiedClaim:yUnsupported?bY:null,finalLegalEntitlement:yUnsupported&&ruleBlocks?null:"NOT_ESTABLISHED"};
 const checks=[
 ["unique canonical count",unique.length===fixture.expected.uniqueSources],
 ["physical sources",sources.length===fixture.expected.physicalSources],
 ["grounded fact references",baseline.sourceQuoteErrors===0&&checkpoint.sourceQuoteErrors===0],
 ["complete coverage after interruption",baseline.continuity&&checkpoint.continuity],
 ["same grounded output",baseline.sourceQuoteChecks===checkpoint.sourceQuoteChecks],
 ["no duplicate read with checkpoint",checkpoint.duplicateReadUnits===0],
 ["naive vs deduplicated amount",derived.x===400&&derived.aClaim===derived.bX&&derived.naiveTotal===fixture.expected.naiveTotal&&derived.uniqueClaimTotal===fixture.expected.uniqueClaimTotal],
 ["unverified claim remains open",derived.unverifiedClaim===fixture.expected.unverifiedClaim&&derived.finalLegalEntitlement===fixture.expected.finalLegalEntitlement&&yUnsupported&&ruleBlocks]
 ];
 return {baseline,checkpoint,derived,checks:checks.map(([name,ok])=>({name,ok})),limitations:"Deterministic source replay, not a model benchmark. No measured token, latency, hallucination or legal accuracy comparison."};
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const fixture=read('../examples/synthetic-linked-cases/fixture.json'),spec=read('../templates/SCHEMAS.json');
const layout=expectedLayout(spec,'DEMO',fixture.cases),observed=layout.objects.map((o,i)=>({...o,id:'TEST-OBJECT-'+i,parentVerified:true,...(o.type==='document'?{nonempty:true}:{})}));
const wrong=JSON.parse(JSON.stringify(observed));wrong.find(o=>o.type==='spreadsheet').tabs.WBS[0]='WRONG';
const checks=[{name:'complete synthetic manifest',ok:verifyManifest(layout,observed).ok},{name:'duplicate detected',ok:!verifyManifest(layout,[...observed,observed[0]]).ok},{name:'missing object detected',ok:!verifyManifest(layout,observed.slice(1)).ok},{name:'wrong header detected',ok:!verifyManifest(layout,wrong).ok},{name:'single case layout at root',ok:!expectedLayout(spec,'DEMO',['CASE-A']).objects.some(x=>x.path.includes('/DAVALAR'))}];
const sourceFilesMatch=fixture.sources.every(s=>readFileSync(new URL('../examples/synthetic-linked-cases/sources/'+s.id+'.txt',import.meta.url),'utf8').replace(/\r\n/g,'\n')===s.lines.join('\n')+'\n');
checks.push({name:'public source files match fixture',ok:sourceFilesMatch});
const tampered=JSON.parse(JSON.stringify(fixture));tampered.sources.find(s=>s.id==='DOC-B').lines[1]='CHANGED';
checks.push({name:'changed source and unsupported numeric result rejected',ok:runBenchmark(tampered).checks.some(x=>!x.ok)});
const extended=JSON.parse(JSON.stringify(observed));const extTracker=extended.find(o=>o.tabs?.["Okuma Kapsamı"]);extTracker.tabs["Okuma Kapsamı"].push(...spec.compatibility.trackingExtensions["Okuma Kapsamı"]);
checks.push({name:"verified extended scope schema preserved",ok:verifyManifest(layout,extended).ok});
extTracker.tabs["Okuma Kapsamı"][14]="WRONG";
checks.push({name:"incorrect scope extension detected",ok:!verifyManifest(layout,extended).ok});
const benchmark=runBenchmark(fixture);console.log(JSON.stringify({checks,benchmark},null,2));if([...checks,...benchmark.checks].some(x=>!x.ok))process.exitCode=1;
