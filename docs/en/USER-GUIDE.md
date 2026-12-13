# English user and contributor guide
This is an AI-operated Google Drive case research and management system, not a standalone legal application. The Turkish v2.1 documents are normative; this guide explains operation in English and retains their Turkish command names and native record schemas.

## Setup and use
Connect an AI executor with actual authorized Google Drive, Docs and Sheets read/write access. In a private conversation send KURULUM, the public repository URL, a short project code and permitted case source-folder links. The executor reads the full standard, searches existing projects, preserves existing work, creates missing native files and verifies IDs, parents, schema and content. Single case lives at Dava Analiz/gpt-N; linked cases use gpt-N-M/DAVALAR/gpt-N and a separate common analysis area. Shared legislation and case-law folders are maintained once. No Apps Script, API key or standalone installation is required. Apps Script is a separate optional helper. A skill does not grant connector access.

The required central records are the main project plan, handoff protocol, master tracker (20 base tabs plus the decisions/submitted statements ledger), A:Z reading ledger, 24-field evidence table, evidence document, source map, active checkpoint journal and 15-column technical log with its open/error view. Each case has the 00–10 folder tree and OCR source family folders, a personalized plan and seven actual startup records: plan, charter/current cursor, WBS, source scope, gate/risk record, placement manifest, case tracker. For linked cases add O-00–08 and OG0–OG4 and shared analysis. Retain original source locations; no routine copying of source materials.

At setup the executor produces two handoff Markdown texts, persistent project instruction, first BAŞLAT prompt and an independent KURULUM review prompt for the user to copy into another authorized AI. The reviewer inspects the same records without reinstalling or editing the producer's work. Generating a prompt is not actual independent review or acceptance. User approves scope by starting from the supplied scope and retains all decisions and approvals.

## Binding operational principles (English orientation)
1. Inventory, read and assess every unique permitted source in full, page by page and row by row.
2. Selective inspection, keywords or summaries never substitute for full reading.
3. Sampling is quality control only, not proof of full coverage.
4. Preserve prior verified work; reread missing or unverified scope, not everything again.
5. Use prepared text/PDF; inspect the matching image/original only on concrete need, and examine tables and original spreadsheets at row/cell level.
6. Evaluate favorable, adverse and neutral evidence impartially.
7. A case theory is a testable hypothesis; legal, financial, risk and strategy results follow the full assessment.
8. Record identity, denominator, ranges, assessment and blockers; inaccessible content is not complete.
9. Batch within actual capacity; limits never justify skipping sources or claiming unfinished work.
10. Urgent deadlines run in a separate parallel lane without reducing the main scope.
11. These rules override inconsistent subordinate workflow rules. Target: 100% scope, reading and evaluation. No fabricated completion.

## Stages and acceptance
M-1 reconcile physical IDs, source families, canonical IDs, archive members, derivatives and duplicates. Do not infer equivalence from names. M-2 read the complete unique corpus, record precise locations and adequate factual summaries; preserve table values, formulas, units, subdocument boundaries and all material content. A–R are reading records; S–Z are M-3 assessment fields. M-3 evaluate material, monetary, legal and hypothesis effects, contrary evidence and uncertainty. M-4 reproduce calculations; distinguish claim, proposal, assessment, finality, collection and payment; avoid shared double counting. M-5 use official law at the event date and current version, full judgments and contrary arguments; never infer holdings from snippets. M-6 evaluate counterarguments, procedural and fee risks, proof gaps and alternatives. M-7 separate case reports and common strategy; user decides filings. M-8 independent review, correction, retest, delivery and user acceptance.
For linked cases M-3/O through M-7/O run with their parent stage; no parent closure without the shared record. WBS-00–12 includes management, inventory, procedure, claims, entities, finance, technical causation, law, counterarguments, case reports, shared strategy, quality and delivery; 08.R and 10.D cover fees and filing/evidence plans. O-00–08 track group setup, preceding procedure, shared actions, overlapping claims, shared evidence, finance, law, strategy and review.

G0 setup/authority/verification and acceptance; G1 source/procedure interim gate, not full corpus closure; G2 material and financial verification; G3 verified full source scope and assessment, reproducible figures, actual legal sources, adverse evidence, risks, independent quality review and owner approval; G4 final delivery/independent review and owner acceptance. OG0–OG4 are separate group gates. Critical blockers remain open. Evidence provenance: original/signed, verified copy, OCR/raw text, previous analysis, interpretation/hypothesis. Tags [D], [K], [C], [H], [?] distinguish direct evidence, copy/OCR, calculation, hypothesis and unknown.

## Commands
KURULUM: actual native setup or existing-project reconciliation.
BAŞLAT: read the binding plan and current checkpoint; start the first accessible open task after urgent work.
DEVAM: resume from verified records, preserve scope and write/read back each batch; continue independent accessible work despite blocked tasks. Stop safely on actual capacity, required decision or access limits.
DURUM: report status and scope, no new reading.
TARA: inventory delta; not reading or assessment.
KONTROL: source-based review, severity, impact, correction and retest; self-review is not independent review. Independent reviewer does not alter case positions or evidence without permission.

Single active journal, single authoritative task queue, verified cursor and revision/decision ledger; one writer per record block. Preserve prior versions, no destructive changes, no invented percentages when denominators are unknown. No actual court submission, unattended background action, or legal outcome promised. For full field definitions use the Turkish schemas, CSV templates and A–M data dictionary. English labels here are explanatory, not replacements for native column identities.

## Develop and evaluate
Use the synthetic fixture and local checklist/validator. Run node tests/distribution-tests.mjs and optional node tests/installer-mock.mjs (only a mock). See benchmarks/PROTOCOL.md for real AI comparison methodology, TEST-RESULTS.md for measured evidence and RELEASE-READINESS.md for limitations. No private Drive IDs, actual cases or credentials in contributions.
