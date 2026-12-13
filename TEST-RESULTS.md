# Verified test evidence / Doğrulanmış test kanıtı

Public GitHub Actions [run 49152957620](https://github.com/mnselcuk-stack/Hukuk_Analiz_OSS/actions/runs/49152957620), 13 December 2026. Tested revision: [ca8b8722f993e697c67232ccf4bd2d2a82dfad4f](https://github.com/mnselcuk-stack/Hukuk_Analiz_OSS/commit/ca8b8722f993e697c67232ccf4bd2d2a82dfad4f).

| Platform | Python | Tests | Outcome | Offline demo |
| --- | --- | --- | --- | --- |
| Ubuntu | 3.12.16 | 67 | OK (0.479 s) | Success |
| Windows | 3.12.10 | 67 | OK (1.358 s) | Success |

Both job logs were inspected. 67 distinct test methods, 134 executions in total; no reported skips or failures. The preceding private staging run is separate evidence and is not counted here.

Scope: deterministic verification (36 tests), CLI bridge (9 tests), cooperative storage (22 tests). No live Codex/Claude authentication or inference, real court data, legal correctness assessment, penetration test, or OS isolation certification is implied. Results apply to the tested commit, not automatically to future changes.

Reproduction:
```sh
python -m unittest discover -s araclar -p "test_*.py" -v
python demo.py
```
