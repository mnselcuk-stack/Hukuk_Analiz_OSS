// Optional offline setup checklist and manifest validator; never contacts Google or writes to Drive.
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
export function expectedLayout(spec,project,cases){
 if(typeof project!=="string"||!/^[A-Za-z0-9_-]{1,60}$/.test(project)||!Array.isArray(cases)||cases.length===0||cases.some(c=>typeof c!=="string"||!/^[A-Za-z0-9_-]{1,60}$/.test(c))||new Set(cases).size!==cases.length)throw Error("Use unique synthetic or opaque case codes and a project code.");
 const objects=[];const add=(path,type,extra={})=>objects.push({path,type,...extra});
 const folder=path=>add(path,"folder"),doc=path=>add(path,"document"),sheet=(path,tabs)=>add(path,"spreadsheet",{tabs,...(Object.hasOwn(tabs,"Okuma Kapsamı")?{optionalTrackingExtensions:spec.compatibility?.trackingExtensions??{}}:{})});
 const tracker=ids=>{const t=JSON.parse(JSON.stringify(spec.tracking));t["Capraz Etki"].splice(4,1,...ids.map(c=>c+" etkisi"));return t;};
 const ocr=base=>{folder(base+"ocr");for(const n of spec.ocrDirectories)folder(base+"ocr/"+n)};
 folder("_ORTAK");folder("_ORTAK/MEVZUAT");folder("_ORTAK/ICTIHAT");const root="gpt-"+cases.join("-");folder(root);const p=root+"/";
 doc(p+"00-ANA-PROJE-PLANI-v2.1__"+project+"__BUTUNLESIK-DAVA-YONETIMI");doc(p+"00-ONCE-BUNU-OKU__DAVALAR__DEVIR-VE-CALISMA-PROTOKOLU");
 sheet(p+"00-"+project+"__BAGIMSIZ-ORTAK-TAKIP-v1.4",tracker(cases));sheet(p+project+"-OKUMA-KUTUGU-v1",{Untitled:spec.reading});sheet(p+project+"-TEZ-KANIT-TABLOSU-v1",{Untitled:spec.evidence});doc(p+project+"-ORTAK-KANIT-DOSYASI-v1");
 folder(p+"Günlük");doc(p+"Günlük/"+project+"-AKTIF-ISLEM-GUNLUGU-v1");sheet(p+"Günlük/"+project+" Teknik İşlem Günlüğü",{"Açık ve Hatalı":spec.technical,"Kayıtlar":spec.technical});objects.at(-1).technicalOpenView=spec.technicalOpenView;
 doc(p+"00-OCR-TEK-KAYNAK__"+project+"__KAYNAK-HARITASI-VE-OKUMA-DURUMU");ocr(p);
 if(cases.length>1){folder(p+"DAVALAR");folder(p+"ORTAK-STRATEJI-VE-CAPRAZ-ANALIZ");for(const n of spec.commonDirectories)folder(p+"ORTAK-STRATEJI-VE-CAPRAZ-ANALIZ/"+n)}
 for(const id of cases){const base=cases.length>1?p+"DAVALAR/gpt-"+id+"/":p;if(cases.length>1){folder(base.slice(0,-1));ocr(base)}for(const n of spec.caseDirectories)folder(base+n);
 const plan=base+spec.caseDirectories[0]+"/";doc(plan+"00-DAVAYA-OZEL-ANA-PLAN");for(const n of ["00","01","02","03","04","08","09"])doc(plan+id+"__"+n+"-AKTIF-STANDART");sheet(plan+id+"__06-DAVA-TAKIP",tracker([id]));
 for(const [i,n] of [[1,"GUNCEL-DURUM"],[2,"WBS-00-12 BASLANGIC-YERLESIM-KAYDI"],[3,"TEK-OCR-KAPSAM-VE-ACIK-ISTISNALAR"],[9,"G0-G4-RISK-ISTISNA-KABUL"],[11,"KAYNAK-HEDEF-YERLESIM-MANIFESTOSU"]])doc(base+spec.caseDirectories[i]+"/"+n);
 }
 return {version:spec.version,project,cases,objects};
}
export function verifyManifest(expected,observed){
 const errors=[];if(!Array.isArray(observed))return {ok:false,errors:["Observed manifest must be an array"]};const ids=new Set(),seen=new Set();
 for(const x of observed){if(!x||typeof x.path!=="string"||typeof x.id!=="string"||!x.id||seen.has(x.path)||ids.has(x.id))errors.push("Missing/duplicate identity or path");else{seen.add(x.path);ids.add(x.id)}}
 for(const e of expected.objects){const m=observed.filter(x=>x?.path===e.path);if(m.length!==1){errors.push("Missing or duplicate path: "+e.path);continue}const x=m[0];if(x.type!==e.type)errors.push("Wrong type: "+e.path);if(x.parentVerified!==true)errors.push("Unverified parent: "+e.path);if(e.type==="document"&&x.nonempty!==true)errors.push("Empty/unverified document: "+e.path);if(e.type==="spreadsheet"){for(const [tab,h] of Object.entries(e.tabs)){const actual=x.tabs?.[tab], extension=e.optionalTrackingExtensions?.[tab];if(JSON.stringify(actual)!==JSON.stringify(h)&&!(extension&&JSON.stringify(actual)===JSON.stringify([...h,...extension])))errors.push("Header mismatch: "+e.path+" / "+tab)}if(e.technicalOpenView&&JSON.stringify(x.technicalOpenView)!==JSON.stringify(e.technicalOpenView))errors.push("Technical view mismatch: "+e.path)}}
 return {ok:errors.length===0,expected:expected.objects.length,observed:observed.length,errors};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){const [mode,project,...args]=process.argv.slice(2);const spec=JSON.parse(readFileSync(new URL('../templates/SCHEMAS.json',import.meta.url),'utf8'));if(mode==='plan'){console.log(JSON.stringify(expectedLayout(spec,project,args),null,2));}else if(mode==='verify'){const [manifest,...cases]=args;const result=verifyManifest(expectedLayout(spec,project,cases),JSON.parse(readFileSync(manifest,'utf8')));console.log(JSON.stringify(result,null,2));if(!result.ok)process.exitCode=1;}else{console.error('Usage: node tools/drive-checklist.mjs plan PROJECT CASE-A [CASE-B] | verify PROJECT MANIFEST.json CASE-A [CASE-B]');process.exitCode=2;}}
