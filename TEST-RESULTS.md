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

## Direct native AI–Drive setup / real connector execution
- Executed a fresh synthetic single-case setup using only authorized Google Drive, Docs and Sheets tools, no Apps Script. 18 nonempty Google Docs and 5 Google Sheets, including the main and case trackers, evidence and reading tables, technical log, seven required case startup records and seven active standard documents. No genuine case data.
- Real second-pass existing-object reconciliation: 17 parent folders inspected, 45 expected objects found, 45 distinct IDs, zero missing/duplicate names; no new objects created on that pass. Selected original file IDs remained unchanged. This is an actual lookup-and-preserve rerun of the direct method, not an automated Apps Script run.
- 46/46 sheet-header checks passed against the public schema before technical-view alignment. Both trackers: 15 WBS rows (including subpackages), 8 stage tasks, 5 open gates and a source root record read back. All 18 documents were read back nonempty. Subsequently the real technical open/error view layout and original filter formula were written and read back; calculated formula output not yet verified.
- Filled two project handoff texts, permanent instruction, BAŞLAT and independent setup audit prompt were produced in a private synthetic handoff document and read back. Actual independent reviewer findings/user approval not asserted.
- Scope limits: complete single-case structural installation and lookup reconciliation tested; full direct multi-case installation and full historical instruction crosswalk remain open. Earlier two-case pilot is evidence for limited analysis/records, not full multi-case setup. No private identifiers or URLs are included in these public results.

## Public distribution regression and deterministic replay
5/5 manifest/layout checks and 8/8 replay checks passed in isolated JavaScript during packaging. The checked-in Node entry points are intended to reproduce these checks; native Node execution is separately verified when available. Baseline restart: 20 line reads, 8 repeated lines; checkpoint: 12 reads, 0 repeated lines. Both processed 12 unique units and matched 7 exact fixture references. These are deterministic replay results, not model evaluation. Actual token usage, real model error rates and paired AI/Drive performance are unmeasured.

Follow-up: 7/7 distribution checks and 8/8 replay checks passed using exact public source texts and updated deterministic functions in isolated JavaScript. Amounts are parsed from fictional source lines; mutation of a source line fails reference and numeric checks. This is not a model-generated prediction or a live connector benchmark.

## Cross-platform CI
First run 49180918793: Linux 25/25 checks passed; Windows public distribution tests passed but optional installer mock failed because the test's CONFIG matcher assumed LF newlines. Fixed test normalization and repository text attributes; follow-up CI is required to verify the fix.
