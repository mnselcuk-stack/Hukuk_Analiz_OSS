# Optional offline tools / İsteğe bağlı doğrulama araçları
No credentials, network requests or new runtime dependency for the main AI–Drive method. Node.js is needed only for contributors choosing local checks.
- node tools/drive-checklist.mjs plan DEMO CASE-A CASE-B: generate an expected layout and header checklist.
- node tools/drive-checklist.mjs verify DEMO observed.json CASE-A CASE-B: compare an observed manifest against that checklist. The executor gathers actual Drive objects and reads their schema; offline checks cannot access Drive or validate permissions.
Manifest is a JSON array of objects with path, type (folder/document/spreadsheet), id (unique opaque identifier), parentVerified (true only after actual check), nonempty (true for read-back documents), tabs (header arrays for spreadsheets) and technicalOpenView (technical log). Use private local manifests for real projects; never publish case paths/IDs. Never invent observed records from the expected checklist. Extra legitimate analysis files are allowed; duplicate identities/paths or missing required records are errors.
- node tests/distribution-tests.mjs: public synthetic source/layout/replay regression.
- node tests/installer-mock.mjs: optional Apps Script mock regression, not live execution.
