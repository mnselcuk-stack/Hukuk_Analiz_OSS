import {summarizeTrials} from '../tools/score-trials.mjs';
function testScorer(score){
 const base={run_id:"TEST-R",mode:"restart",model_version:"FAKE-MODEL-FOR-TEST",connector:"FAKE",settings_id:"TEST-SETTINGS",evidence_id:"TEST-EVIDENCE",paired_trial:"TEST-P",outcome:"completed",review_type:"independent",source_units:12,required_references:7,verified_unique_units:12,correct_references:7,incorrect_claims:0,checked_claims:7,repeated_read_units:8,resumed_correctly:null,original_ids_preserved:null,input_tokens:100,output_tokens:20,cached_tokens:10,elapsed_seconds:10,tool_calls:5,limitations:["fabricated unit-test numbers only"]};
 const c={...base,run_id:"TEST-C",mode:"checkpoint",repeated_read_units:0,resumed_correctly:true,original_ids_preserved:true,input_tokens:70,output_tokens:20,cached_tokens:5,elapsed_seconds:7,tool_calls:3};
 const reject=fn=>{try{fn();return false}catch{return true}};
 const full=score([base,c]),missing=score([base,{...c,input_tokens:null,cached_tokens:null}]),failed=score([base,{...c,outcome:"failed",verified_unique_units:4}]),self=score([base,{...c,review_type:"producer"}]),unpaired=score([base]),wrong=score([base,{...c,incorrect_claims:1}]),badContinuation=score([base,{...c,resumed_correctly:false}]);
 return [
 {name:"paired measured delta",ok:full.eligiblePairs===1&&full.aggregate.total_tokens.mean_delta===-30&&full.aggregate.repeated_read_units.mean_delta===-8},
 {name:"unknown tokens not zero",ok:missing.aggregate.total_tokens.paired_n===0&&missing.aggregate.total_tokens.mean_delta===null},
 {name:"failure retained and excluded",ok:failed.outcomes.failed===1&&failed.eligiblePairs===0},
 {name:"producer review not independent",ok:self.eligiblePairs===0},
 {name:"unpaired trial retained",ok:unpaired.pairs[0].status==="unpaired"},
 {name:"incorrect claims exclude pair",ok:wrong.eligiblePairs===0},
 {name:"continuity failure excludes pair",ok:badContinuation.eligiblePairs===0},
 {name:"duplicate run rejected",ok:reject(()=>score([base,base]))},
 {name:"mismatched settings rejected",ok:reject(()=>score([base,{...c,settings_id:"OTHER"}]))},
 {name:"invalid denominators rejected",ok:reject(()=>score([base,{...c,verified_unique_units:13}]))},
 {name:"cached tokens cannot exceed input",ok:reject(()=>score([base,{...c,cached_tokens:71}]))},
 {name:"unobserved placeholder rejected",ok:reject(()=>score([{...base,input_tokens:undefined}]))}
 ];
}
const checks=testScorer(summarizeTrials);console.log(JSON.stringify({checks},null,2));if(checks.some(x=>!x.ok))process.exitCode=1;
