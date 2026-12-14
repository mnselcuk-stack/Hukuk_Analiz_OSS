# WBS ve ortak iş paketleri

## WBS-00 — Proje yönetimi ve başlatma
Girdi: İzinli dava kökleri
Çıktı ve kabul: Kişiselleştirilmiş plan, berat, yerleşim, takip ve erişim testleri. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: Yok; kapı: G0.

## WBS-01 — Kaynak, envanter ve delil bütünlüğü
Girdi: WBS-00
Çıktı ve kabul: Kanonik envanter, tam okuma, kaynak/istisna bağlantıları. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-00; kapı: G1.

## WBS-02 — Usul, kronoloji, tebligat
Girdi: Mahkeme ve idare kayıtları
Çıktı ve kabul: İşlem ve tebligat/süre çizelgesi; kritik tarih türleri ve kaynakları. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-01; kapı: G1.

## WBS-03 — İddia, savunma, ara karar
Girdi: Taraf beyanları ve mahkeme kayıtları
Çıktı ve kabul: Her esaslı iddia, cevap, delil ve eksik matrisi. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-01,02; kapı: G2.

## WBS-04 — Taraflar, şirketler, rapor ve sicil
Girdi: Kimlik, rapor, devir kayıtları
Çıktı ve kabul: Kimlik, rapor ve devir zinciri; çelişki/mükerrerlik. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-01,03; kapı: G2.

## WBS-05 — Mali, vergisel ve miktarsal hesap
Girdi: Rapor, fatura, ödeme ve alan verileri
Çıktı ve kabul: Kaynak/formül, dönem/birim, işlem statüsü ve çifte sayım testi. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-01,04; kapı: G2.

## WBS-06 — Teknik delil ve illiyet
Girdi: Teknik işlem ve kayıtlar
Çıktı ve kabul: İki kaynaklı eşleşme, başarısız eşleşme, belirsizlik ve bilirkişi soruları. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-01,04,05; kapı: G2.

## WBS-07 — Hukuki norm ve içtihat
Girdi: Olay tarihleri ve gerçek metinler
Çıktı ve kabul: Norm sürümü, karar tam metni ve hukuki mesele matrisi. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-02..06; kapı: G3.

## WBS-08 — Karşı tez ve zayıf nokta
Girdi: Aleyhe kaynaklar ve savunmalar
Çıktı ve kabul: Güçlü karşı tez, alternatif yorum ve riskler. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-03,07; kapı: G3.

## WBS-08.R — Yargılama gideri ve vekâlet ücreti
Girdi: Resmî tarife ve usul belgeleri
Çıktı ve kabul: Maktu/nispi, adli yardım, ıslah/feragat ve hak kaybı senaryoları. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: Acil hat; kapı: G3.

## WBS-09 — Dava bazlı kapsamlı analiz raporu
Girdi: Doğrulanmış WBS-01..08
Çıktı ve kabul: Her vaka için kaynaklı nihai rapor, karşı savunma ve açıklar. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-02..08; kapı: G4.

## WBS-10 — Ortak strateji ve vaka etkisi
Girdi: Dava raporları
Çıktı ve kabul: Ortak ve farklı istemler, seçenekler, takvim, etkiler. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-09; kapı: G4.

## WBS-10.D — Dilekçe ve delil sunum planı
Girdi: Onaylı istem ve delil
Çıktı ve kabul: Sunulmuş/sunulmamış delil, celp, bilirkişi, süre ve kullanıcı kararı. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-09; kapı: G4.

## WBS-11 — Bağımsız kalite denetimi
Girdi: WBS çıktıları ve özgün kaynaklar
Çıktı ve kabul: Üretmeyen tarafın kritik veri, hesap, sürüm ve karşıt sonuç kontrolü. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-09,10; kapı: G4.

## WBS-12 — Arşiv, teslim, yeni evrak
Girdi: Onaylı sürümler
Çıktı ve kabul: Teslim manifestosu, erişim kontrolü ve delta etki kaydı. Somut kaynak/çıktı ve bağımsız kontrol kaydı gerekir.
Bağımlılık: WBS-11; kapı: G4.

# ORTAK
O-00: Grup başlangıcı ve dava haritası
O-01: Öncül dava ve usul zinciri
O-02: Ortak başvuru/işlem/cevap/ödeme zinciri
O-03: İddia kapsamı ve kesişimleri
O-04: Ortak delil/kimlik/dönem/illiyet
O-05: Mali uzlaştırma ve çift sayım
O-06: Ortak norm, karşı tez ve süre
O-07: Ortak strateji ve dava etkileri
O-08: Bağımsız çapraz denetim ve ortak rapor

Ortak bulgu → etkilenen vaka → vaka çıktısı ve ters bağlantı zorunlu. Ortak katman bağımsız dava WBS'lerinin yerine geçmez.

## Somut paket kabul ayrıntıları
- WBS-02: karar, gönderim, UETS teslimi, hukuken tebliğ, öğrenme ve ödeme tarihlerini ayrı tut; kesin tebliğ kanıtı yoksa süreyi kesin hesaplanmış gösterme.
- WBS-03: her esaslı taraf iddiası, mahkeme istemi, cevap ve sunulmuş/sunulmamış delil matriste; cevaplanmayanı açıkla, tarihsiz son sürüm varsayma.
- WBS-04: kurum tarafından doğrulanmış devir/kimlik bağlantısını aksine delil olmadan yok sayma; unvan, kimlik ve dönem farklarını açık tut.
- WBS-06: tek tarafın kendi tabloları arasındaki tutarlılık bağımsız delil değildir; kritik eşleşmede kaynak bağı ve başarısız eşleşmeler gösterilir.
- WBS-08: belirsizlik, desteklenmiş aleyhe olgu ve alternatif hukuk yorumu ayrı kodlanır.
- WBS-09: her önemli tespit kesin kaynak konumuyla izlenir; karşı savunma ve sınırlar dahil. G3 ana analiz kabulü ve G4 teslim kabulü ayrı; kesin kazanım vaadi yok.
- WBS-11/12: denetimin gerçek kapsamı, üretici/denetçi rolleri, kritik açıklar, düzeltme ve tekrar test; doğru vaka klasöründe erişilebilir çıktı ve sürüm/kaynak izi.
- Alt görevde kaynak, somut çıktı, bitiş ölçütü, sorumlu, durum, kontrol sonucu/tarih ve yeniden açma koşulu bulunur. Sınırlı çıktı, WBS kabulü, G/OG ve mahkeme kararı ayrıdır. Dış belge yokluğu olguyu veya hakkı ispatlamaz; mevcut kaynaklarla bağımsız iş sürer. Somut kullanıcı sorusu aynı ID ile bir kez sorulur ve var/yok yanıtı işlenir. RACI rolü atanmadıysa ATANMADI; rapor hukuki temsil yetkisi değildir.
Eski G1 tam genel korpus ve fiziksel kopyalama hükümleri yerine bağlayıcı v2.1'deki G1 ara kabul, G3 tam kapsam ve özgün kaynak bağlantısı geçerlidir.
