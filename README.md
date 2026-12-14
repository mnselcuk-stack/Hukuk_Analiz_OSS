# Hukuk Analiz OSS — Bütünleşik Dava Analiz ve Yönetim Sistemi

**[Proje internet sitesi ve sponsorluk](https://insaniseyler.com/hukuk-analiz.html)**
**Google Drive üzerinde çalışan, yapay zekâ tarafından yürütülen, kaynak temelli ve denetlenebilir açık kaynak dava yönetimi standardı.** Çalışan özel v2.1 sisteminin genelleştirilmiş dağıtımıdır; gerçek dava ve özel kaynak kayıtları dağıtım dışıdır.

## Hemen başla / Getting started
Google Drive, Docs ve Sheets üzerinde fiilî okuma/yazma erişimi bulunan GPT, Claude veya başka bir yetkili AI yürütücüsüne aşağıdaki komutu kendi özel sohbetinde ver:
```
KURULUM [PROJE]
Standart: https://github.com/mnselcuk-stack/Hukuk_Analiz_OSS
İzinli dava klasörleri: [KENDİ ÖZEL DRIVE BAĞLANTILARIN]
```
Yürütücü [kurulum standardını](docs/KURULUM.md) okuyup gerçek klasörleri, Google Docs ve Sheets kayıtlarını oluşturur; mevcut projeyi yeniden kurmaz. Kullanıcıya iki proje yönlendirme belgesi, kalıcı talimat, BAŞLAT ve başka AI'ya yapıştırabileceği bağımsız denetim komutu sunar. Sonraki oturumlarda BAŞLAT / DEVAM / DURUM / TARA / KONTROL aynı merkezi kayıtlardan çalışır. Apps Script veya ayrı yazılım kurulumu gerekmez.

## Sistem
- [Ana proje planı v2.1](docs/ANA-PROJE-PLANI-v2.1.md) — proje anayasası, M-1–M-8, tam kaynak kapsamı, kaynak ve kanıt izlenebilirliği, iki katmanlı analiz, devir ve denetim.
- [Kurulum](docs/KURULUM.md) — doğrudan Drive yöntemi, mevcut proje uyarlaması ve zorunlu gerçek kayıtlar.
- [İş paketleri ve kabul](docs/WBS-GATES.md) — WBS-00–12, O-00–08, G0–G4/OG0–OG4.
- [Komutlar](docs/KOMUTLAR.md), [kullanıcı komut şablonları](docs/KULLANICI-KOMUTLARI.md), [AI yönlendirme dosyaları](templates/ai/README.md).
- [Vaka planı](templates/DAVAYA-OZEL-PLAN.md), [şemalar](templates/SCHEMAS.json), [A–M veri sözlüğü](templates/KAYIT-VERI-SOZLUGU-A-M.md), [CSV şablonları](templates/README.md).
- [İsteğe bağlı Apps Script](apps-script/Code.gs) — yalnız yardımcı otomasyon, asıl çalışma biçimi değildir. [Ayrı testleri](tests/installer-mock.mjs) vardır.

## Evidence and status
The primary implementation is an AI executor using authorized native Google Drive, Docs and Sheets tools, not an Apps Script or standalone executable. The private operational methodology has been generalized for public use. A separate synthetic native connector pilot verified actual file creation, writes, reading and analysis records. Full distribution conformance and reproducible acceptance are tracked in [TEST-RESULTS.md](TEST-RESULTS.md), [RELEASE-READINESS.md](RELEASE-READINESS.md) and [requirements crosswalk](docs/AKTARIM-DENETIMI.md). Independent project review is delivered as a user-copyable prompt; actual review results and human approval are distinct from generating the prompt. No adoption, legal outcome or autonomous background execution is asserted. Earlier unrelated utility CI is not test evidence for this system.

Apache-2.0. Use only authorized private sources. Never publish actual case content or private Drive identifiers here.

## Open-source distribution / Açık kaynak dağıtımı
[English README](README.en.md) · [English user guide](docs/en/USER-GUIDE.md) · [Codex repository skill](.agents/skills/hukuk-analiz-drive/SKILL.md) · [Synthetic example](examples/synthetic-linked-cases/README.md) · [Benchmark protocol](benchmarks/PROTOCOL.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md).
Optional offline checklist: `node tools/drive-checklist.mjs plan DEMO CASE-A CASE-B`. Run `node tests/distribution-tests.mjs` for deterministic regression. These utilities do not contact Drive, grant access or replace AI–Drive installation. Real model tokens and comparative AI accuracy have not yet been measured.

[Offline tools and manifest format](tools/README.md).

[İngilizce teknik doküman dizini / English operating-document index](docs/en/README.md).

## Gerçek model deneyinin ölçüm aracı
[Deney protokolü ve kayıt şeması](benchmarks/PROTOCOL.md), [isteğe bağlı ölçüm karşılaştırıcısı](tools/score-trials.mjs). Gerçek ölçüm kayıtlarını doğrular, eşleşmeyen/başarısız denemeleri saklar ve ölçülmeyen değerleri null bırakır. Asıl Drive kurulumu için gerekmez. [Doğrulanmış kaynak anlık görüntüsü (ZIP)](https://github.com/mnselcuk-stack/Hukuk_Analiz_OSS/archive/refs/tags/v2.1-drive-rc3.zip) yayımlanan ön sürüme sabitlenmiştir.

## Sürüm dağıtımı
[v2.1-drive-rc3 ön sürüm notları](releases/v2.1-drive-rc3.md) · [GitHub Releases](https://github.com/mnselcuk-stack/Hukuk_Analiz_OSS/releases). Ön sürüm yayımlama iş akışı yalnız sabit sürüm için ve her iki platformun testleri geçtikten sonra çalışır. Release sonucu GitHub üzerinden doğrulanır; normal Drive kurulumunu değiştirmez.

Yayımlanan [rc2](https://github.com/mnselcuk-stack/Hukuk_Analiz_OSS/releases/tag/v2.1-drive-rc2) etiketi korunmaktadır. [rc3 düzeltme sürümü notları](releases/v2.1-drive-rc3.md); 14.12.2026 tarihinde yayımlandı; [GitHub Releases](https://github.com/mnselcuk-stack/Hukuk_Analiz_OSS/releases) üzerinden doğrulanır.
