# Hukuk Analiz OSS

Public release candidate v0.2.0-rc1 — licensing decision pending.

Reusable verification and evidence-processing tools extracted from an existing AI-assisted legal research system. This repository is a standalone candidate, not the complete legal case management product.

## Components

- `araclar/deterministik.py` — offline, deterministic checks for dates, money, identifiers, evidence matching, correction records and conditional deadline and closure calculations.
- `araclar/model_bridge.py` — optional Codex/Claude CLI integration, structured review outputs and failure classification.
- `araclar/ofis_store.py` — cooperative single-writer store with integrity hashes, immutable snapshots and explicit recovery.

No real case records, customer data, private configuration, API keys or commercial desktop application are included. The code uses the Python standard library. CLI integrations require separately installed and authenticated provider tools.

## Quick start

Python 3.12 is the tested target on Windows and Ubuntu.

```sh
python -m unittest discover -s araclar -p "test_*.py" -v
python demo.py
```

The public repository independently passed all 67 synthetic tests on Windows and Ubuntu (134 test executions), and the offline demo succeeded on both. See [TEST-RESULTS.md](TEST-RESULTS.md) for the exact tested revision and CI evidence. No live AI-service integration or legal-rule accuracy test is claimed.

## Safety and scope

Format checks and hashes do not prove identity, source authenticity, or legal validity. There is no production legal-rule register or verified holiday calendar. Never rely on this software alone for legal deadlines. The storage module provides cooperative application-level controls, not OS-level isolation. The CLI bridge may send supplied text to a provider and is not a proven security sandbox. Use only synthetic or explicitly authorized data. See SECURITY.md.

## Türkçe

Mevcut Hukuk Analiz sisteminden ayrıştırılmış üç bağımsız Python modülü ve 67 sentetik test. Dava belgeleri ve ticari uygulama kapsam dışıdır. Hukuki ve teknik sonuçlar bağımsız insan denetimi gerektirir.

## License

No open-source license has been granted yet. Public visibility does not itself authorize reuse or redistribution. The project owner's licensing decision is pending.
