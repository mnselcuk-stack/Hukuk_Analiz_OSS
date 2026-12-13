# Hukuk Analiz OSS — Integrated Legal Case Analysis and Management

**Google Drive-native, AI-executed legal research workflow.** Turkish documentation. Generalized from the operational v2.1 shared case-management standard, not a Python/Rust application. This release replaces the earlier unrelated utility-only snapshot on main. Earlier Git history and licensing grants remain.

## Install / Kurulum
1. [Kurulum](docs/KURULUM.md) talimatını okuyun.
2. [Apps Script](apps-script/Code.gs) kodunu kendi Google Apps Script projenize kopyalayın; CONFIG alanına yalnız kendi özel Drive klasör kimliklerinizi yazın.
3. validateConfiguration ve KURULUM çalıştırın. Native Drive folders, Google Docs and Google Sheets are created in your own private workspace. Independently verify G0.
4. GPT/Claude or another authorized AI executor uses the generated project instructions and central records. BAŞLAT / DEVAM / DURUM / TARA / KONTROL.

## What is included?
- [Binding standard](docs/ANA-PROJE-PLANI-v2.1.md): complete-source coverage, canonical identity, full reading and evidence evaluation, M-1..M-8, audit and recovery.
- [Work packages](docs/WBS-GATES.md): WBS-00..12, common O-00..08, G0..G4 and OG0..OG4 in the main standard.
- [Commands](docs/KOMUTLAR.md): setup, continuation, status, scan, independent audit.
- [Case template](templates/DAVAYA-OZEL-PLAN.md), [sheet schema](templates/SCHEMAS.json) and [CSV headers](templates/README.md).
- [Installation script](apps-script/Code.gs): idempotent named folders, native documents, sheets, initial WBS/gates/task queue, access/readback checks. No private case data, private source IDs or API credentials in distribution.

The AI executor must actually have permitted Drive access and supported tools. The installer is a new adaptation; its configuration and structure have local logic checks, **real Google Apps Script execution and end-to-end independent acceptance have not yet been demonstrated for this public distribution**. No automatic cloud agent, quota-reset scheduler, legal outcome promise, or autonomous court filing is included. The prior Python CI is not test evidence for this system.

## License
Apache-2.0. Personal and case data are excluded; use only material you are authorized to process.

## Additional verification
The public installer was exercised in an isolated JavaScript mock of Drive/Docs/Sheets. A separate native Google Drive connector pilot verified real file creation, writes and readback on synthetic data. Neither substitutes for executing the Apps Script in Google's runtime or an independent reviewer. See [acceptance evidence](TEST-RESULTS.md) and [requirements review](docs/AKTARIM-DENETIMI.md).
