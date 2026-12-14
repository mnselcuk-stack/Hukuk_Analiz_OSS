> English translation of the corresponding Turkish public operating document. Native names, command tokens and schema identifiers are retained; the Turkish source is authoritative in case of ambiguity. Translation has not been independently reviewed.

# KURULUM — AI using a Google Drive connection
This is the primary setup method of the existing system. GitHub is the distribution source; the user's private Google Drive is the work environment; an authorized AI is the executor. Apps Script, code execution and private API keys are not mandatory.

## The user's single initial command
```
KURULUM
Open-source standard: https://github.com/mnselcuk-stack/Hukuk_Analiz_OSS
Short project name: [PROJE]
Permitted case-folder link(s): [ÖZEL DRIVE BAĞLANTILARI]
```
The user provides the short name and links in a private conversation. Sources and working records must not be transferred to public GitHub. GPT/Claude or an equivalent executor must have actual Drive, Docs and Sheets read/write tools. With read-only permissions, do not claim installation; report missing authority. An executor with the connection does not offload setup work to the user.

## Binding execution sequence
1. Actually read ANA-PROJE-PLANI-v2.1, WBS-GATES, KOMUTLAR, KURULUM and all relevant templates from GitHub. Apply the general standard in full; do not record personal facts, claims or theories before verification. Verify case identity, authorized roots and current access. Keep sources private.
2. Search the user's Dava Analiz area for the same case and earlier project records. If present, audit, adapt and complete omissions; preserve files, approvals, reading and calculations. Do not create duplicate projects, active journals or trackers. Do not delete/move incompatible old records; make a reasoned ARŞİV redirect and RAID entry. Report inability to locate the root safely rather than guess.
3. For a new project use real Drive folders at Dava Analiz/gpt-N (single case) or Dava Analiz/gpt-N-M (linked cases). Determine the short project name with the user. For a single case place the case tree at the project root, for multiple cases under DAVALAR/gpt-N, DAVALAR/gpt-M. Shared legislation/case law is maintained once in Dava Analiz/_ORTAK/MEVZUAT and ICTIHAT.
4. Create the required records below as real Google Docs and Sheets; Markdown-only output, file lists or folders are insufficient. Before each step, look for an existing file of the same name and type; read existing records before writing. Read back file identity, actual parent, type and content headers.
5. Write permitted source families and root links in Kaynak and the source map. UYAP/OCR/GİB/CİMER/UETS and other relevant authorized sources; add new sources to the existing system. Read at original locations, with no routine physical copying. Report scope to the user; sending the supplied BAŞLAT text accepts the reported initial scope. Keep inaccessible source records open.
6. Record WBS 00–12, separate G0–G4 and M-1–M-8 tasks; for linked cases also O-00–O-08, OG0–OG4 and M-3/O…M-7/O substeps. Do not mark unperformed work complete. Identify urgent deadlines and record unverified deadlines as open tasks.
7. Actually test read/write authority in your session; read created records back. Do not verify authority on another platform's behalf. Report duplicate or contradictory records explicitly; do not delete prior work. G0 remains open until independent review and user acceptance.
8. Give the user actual links, scope, access/write/readback results, open issues, two project handoff files, permanent instructions, ready BAŞLAT text and an independent KURULUM audit command to paste into another authorized AI. Automatically running another AI is not required. Generating an audit command is not actual independent review. The user returns the audit result; the executor fixes omissions.

## Required central record set
Keep native Turkish names and identifiers unchanged.
| Location | Name | Type/content |
|---|---|---|
| Root | 00-ANA-PROJE-PLANI-v2.1__PROJE__BUTUNLESIK-DAVA-YONETIMI | Google Doc; general standard, unverified case fields |
| Root | 00-ONCE-BUNU-OKU__DAVALAR__DEVIR-VE-CALISMA-PROTOKOLU | Google Doc; record links and work sequence |
| Root | 00-PROJE__BAGIMSIZ-ORTAK-TAKIP-v1.4 | Google Sheet; SCHEMAS.json tracking tabs; case-effect columns use new case codes |
| Root | PROJE-OKUMA-KUTUGU-v1 | Google Sheet, Untitled, A:Z; single reading and evaluation record |
| Root | PROJE-TEZ-KANIT-TABLOSU-v1 | Google Sheet; general evidence fields; special calculations only with approved hypothesis |
| Root | PROJE-ORTAK-KANIT-DOSYASI-v1 | Google Doc |
| Günlük/ | PROJE-AKTIF-ISLEM-GUNLUGU-v1 | Google Doc; GÜNCEL NOKTA, GK-n, executor and readback anchor |
| Günlük/ | PROJE Teknik İşlem Günlüğü | Google Sheet; Açık ve Hatalı, Kayıtlar; 15 technical fields and open/error command view |
| Root | 00-OCR-TEK-KAYNAK__PROJE__KAYNAK-HARITASI-VE-OKUMA-DURUMU | Google Doc |
| Root | ocr/UYAP, GİB, UETS, CİMER | Folders; use original source links; may remain empty |
| Root (linked cases) | ORTAK-STRATEJI-VE-CAPRAZ-ANALIZ | SCHEMAS.json commonDirectories; separate common substantive analysis |
Schema source: templates/SCHEMAS.json and matching CSVs. Twenty core tracking tabs and the later adopted Karar ve Sunulmuş Beyan Kütüğü; no special analysis tabs without approval. Initial rows must contain actual source, task, status and gate records. When genuine case content is absent, mark DOĞRULANMADI.

## Independent record set per case
The 00–10 and ocr tree in SCHEMAS.json caseDirectories. Seven startup records per case:
(1) Completed nonpersonal case-plan template under 00-DAVAYA-OZEL-ANA-PROJE-PLANI, plus concrete copies of the effective method documents 00,01,02,03,04,08,09.
(2) 00-ONCE-BUNU-OKU/GUNCEL-DURUM: charter, effective version, last cursor and open tasks.
(3) 01-PROJE-YONETIMI/WBS-00-12 BASLANGIC-YERLESIM-KAYDI.
(4) 02-KAYNAK-KUTUGU/TEK-OCR-KAPSAM-VE-ACIK-ISTISNALAR.
(5) 08-KALITE-RISK-KABUL/G0-G4-RISK-ISTISNA-KABUL.
(6) 10-KAYNAK-REFERANSLARI/KAYNAK-HEDEF-YERLESIM-MANIFESTOSU.
(7) A separate case-tracking Google Sheet in the plan folder.
Do not put fabricated reports in 03–07 or 09 before analysis. Store each concrete output in the actual case folder; common outputs in the common area. Use template contents as given; fill special fields from sources.

## Handoff and independent control
Generate and deliver two Markdown handoff files (00-PROJE-BUTUNLESIK-DAVA-YONETIMI-GPT-CLAUDE-ORTAK-CALISMA-SISTEMI.md and 01-DEVIR-KAYDI-GUNCEL.md) from templates/ai using actual private record links. Only these two files and permanent instructions are placed in the platform project area. Provide BAŞLAT and KONTROL texts ready for use. An independent reviewer opens the same Drive records, does not reinstall or change the executor's records; reports UYGUN/ŞARTLI UYGUN/UYGUN DEĞİL (compliant/conditionally compliant/noncompliant), source basis, severity and correction. Templates: docs/KULLANICI-KOMUTLARI.md.

## Optional Apps Script
apps-script/Code.gs is a separate optional helper. It is not required for the direct AI–Drive method. Users choosing it enter their own private CONFIG values and approve Google permissions in their own environment; actual Apps Script testing has separate status. Helper omissions are not acceptance blockers for the primary method. Script setup also requires the same standard, actual record verification, handoff and audit command.

### Technical journal view
Apply SCHEMAS.json technicalOpenView: Kayıtlar has 15 column headers on row 1; Açık ve Hatalı has an explanation in A1, same headers A2:O2 and the actual filter formula in A3. This is not a second manual ledger. Run the formula in your Sheets environment to verify open/error and closed examples; keep acceptance open if the result cannot be read. Preserve the existing formula and history.
The technical view must not error when Kayıtlar is empty. Use the empty-record guard in the current SCHEMAS.json formula. Controlled tests verify the initial empty view, then open/error/later-closed/transferred/partial records, then an empty view after all records close. Do not automatically change the formula in a real project; first record the difference and impact.

Use all A–F fields in templates/DAVAYA-OZEL-PLAN.md; a short plan title is insufficient. Apply source boundaries, case labels, source/target version trace and output metadata from the master plan. G0 verifies the transfer of plan fields as well as source/target identity and seven startup records.

### Existing-project adaptation — required compliance review
Classify every requirement as UYGUN / KISMEN UYGUN / EKSİK / DOĞRULANAMADI (compliant/partly compliant/missing/unverified). Compare existing plans, commands, folders, sources, sheets, journals, reading, analyses and reports with the current standard; track sourced gaps, preserved work, repairs, remaining obstacles and verification in existing RAID/task records. Verify past acceptance with evidence; open tasks for missing reading/analysis/sources/verification. Preserve urgent deadlines, existing actions and user decisions; a new platform project or parallel record is not required. Retain prior work, file names and placement. New binding documents/journals require explicit user approval; mark the superseded document ARŞİV with replacement reference in the same round. The other system's review is not a second adaptation. Deliver existing status, compliance, preserved progress, resolved/remaining tasks, effective plan/journal links, permanent instructions and BAŞLAT texts. Each platform tests its own read/write access.

### Existing tracking schema compatibility
Use the 21 base tracker tabs for new setups. Preserve existing equivalent dated/case-specific headers, verified extra fields and special working tabs. Map differences field by field; report wrong headers, missing required fields and actual conflicts separately. SCHEMAS.json compatibility.trackingExtensions defines 18 additional Okuma Kapsamı fields verified in an existing single-case implementation (14 base + 18 = 32 columns). Preserve them when present; add to a new project only for concrete need and an owner decision. Keep the single A:Z reading ledger and central tracker. Map actual identities for dated/case-specific headers, legacy GK/EK management references and dynamic preceding/case columns; do not delete or reinstall automatically.

### Binding application of the combined M-2 quality threshold
Detailed bibliographic metadata, coverage, quantitative evidence and relationships together with subdocument/page/article separation, all material table rows and targeted visual repair constitute the minimum quality threshold. Neither model name nor summary character count is a criterion. Retain the direct original source and existing prepared METİN link in the ledger. Complete KISMİ reading only from missing ranges; an inadequate summary does not automatically invalidate sound TAM reading coverage. Check adequacy of all old and new summaries in successive batches. Separately record subdocument relationships, annex lists and missing annexes. Preserve material statements faithfully with short quotations and precise locations when needed, and table-row values in the existing ledger or evidence table in retrievable form. Link summaries to full row records. Distinguish access barriers, source quality, OCR errors, genuinely blank fields and absent annexes; unresolved material fields do not qualify as TAM. Reconcile contradictory current status and old repair notes with source and reason. At G0 check transfer into master and case plans, reading ledger, permanent executor instruction and BAŞLAT/DEVAM; at M-2 check actual application. Do not open a separate quality ledger.


### Legacy management record codes
Convert only management EK-n prefixes to GK-n; retain numbers, historical reference links and source-document names. Never change actual petition annex EK-n references or source references. Additional research/case-law notes are İLAVE, file name ILAVE. Check the active journal, handoff, tracker/ledger management references and readback anchors within the same record system. Do not automatically change ambiguous EK references; verify type first. G0 checks this distinction.

Link verification: match each actual plan, tracker, journal and source link in the handoff against verified object identity. A written URL alone does not prove access. In particular match the case tracker ID in its own plan folder to the plan/handoff link. Correct faulty management links in place; preserve source names and historical references. Deliver permanent instructions and BAŞLAT text usable separately on each authorized platform, pointing to the same central records.

The optional helper takes the existing Dava Analiz folder ID as its target and uses the same gpt-case root naming as the primary standard. If an earlier differently named helper root exists, stop for AI reconciliation; never automatically move it or create a second project. The helper creates only a setup skeleton and record links; actual case identity, source scope, personalized plan, user handoff/audit prompt delivery and G0 acceptance require the authorized AI. Formula write/readback is covered by a local mock; actual calculated values were tested separately in native Sheets. Live Apps Script runtime remains unverified.
