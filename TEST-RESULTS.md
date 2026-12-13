# Local logic checks
- PASS: valid configuration
- PASS: empty configuration blocked
- PASS: duplicate case blocked
- PASS: source target equality blocked
- PASS: 26 reading columns
- PASS: 15 technical columns
- PASS: 20 base tracking tabs plus decisions
- PASS: dynamic cross-case columns
- PASS: all WBS and subpackages
- PASS: initial gates not accepted
- PASS: 16 initial tasks for two cases
- PASS: no private identifiers or Drive source URLs in generated text

These checks ran on the pure configuration/schema/seed functions in JavaScript during packaging. Google Apps Script services, file creation, permission and actual idempotency, AI execution and legal correctness were not tested here. No inherited utility CI is claimed.

## Supplemental tests (pre-correction revision)
- Actual Google Drive connector pilot: 4 native folders including root, 4 native Docs, 3 native Sheets; 21 tracking tabs, 26-column reading schema, evidence schema; two synthetic sources fully read (10 paragraphs), 2 reading entries, 3 evidence entries and a checkpoint written and read back. Five working file identities remained unchanged on repeated lookup. This is a partial connector-driven pilot, not execution of the complete installer.
- Synthetic analysis: X = 1000 - 600 = 400; repeated X counted once; separate Y claim 200 remains unverified. No legal outcome asserted. M-8 and all acceptance gates remain open.
- Isolated JavaScript mock of the published pre-correction installer: 6/6 checks passed (first run, identical second run, 21 tabs, open initial gates, existing work preserved, duplicate folder rejected). Mock created 63 folders including fixture folders, 37 files and 67 sheet tabs. This is not Google Apps Script runtime evidence. The follow-up source change adds two case-start records and an operational dictionary; JavaScript syntax compiled successfully; re-run of changed code and real Apps Script execution still pending.

## Corrected installer regression
- PASS: full first installation
- PASS: second execution identical
- PASS: 21 tracking tabs
- PASS: all initial gates open
- PASS: existing work preserved
- PASS: seven startup records per case
- PASS: A-M dictionary included
- PASS: no source mutation
- PASS: 26 reading columns
- PASS: duplicate rejected
Mock totals (including fixture folders): 63 folders, 41 files, 67 sheet tabs. Run locally: node tests/installer-mock.mjs. No real Google runtime or independent reviewer.

## Primary-method correction
Direct authorized AI–Drive installation is the primary operating method; optional Apps Script runtime is not a blocker for this method. The earlier native connector pilot is partial evidence; full native setup/rerun tests and a user-copyable audit packet are tracked separately. Independent review actually performed is distinct from generation of the prompt.
