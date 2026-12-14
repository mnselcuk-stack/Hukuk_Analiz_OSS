# KURULUM — Google Drive bağlantısı ile çalışan yapay zekâ
Bu, mevcut sistemin asıl kurulum yöntemidir. GitHub dağıtım kaynağı; kullanıcının özel Google Drive alanı çalışma ortamı; yetkili yapay zekâ yürütücüdür. Apps Script, kod çalıştırma veya özel API anahtarı zorunlu değildir.

## Kullanıcının vereceği tek başlangıç komutu
```
KURULUM
Açık kaynak standart: https://github.com/mnselcuk-stack/Hukuk_Analiz_OSS
Proje kısa adı: [PROJE]
İzinli dava klasörü bağlantısı veya bağlantıları: [ÖZEL DRIVE BAĞLANTILARI]
```
Kullanıcı kısa ad ve bağlantıları kendi özel sohbetinde belirtir. Kaynaklar ve çalışma kayıtları Public GitHub'a aktarılmaz. GPT/Claude veya eşdeğer yürütücü, gerçek Drive, Docs ve Sheets okuma/yazma araçlarına sahip olmalıdır. Sadece okuma yetkisi varsa kuruldu iddiasında bulunma; eksik yetkiyi bildir. Bağlantısı olan yürütücü kurulum işini kullanıcıya yüklemez.

## Yürütücünün bağlayıcı işlem sırası
1. GitHub'dan ANA-PROJE-PLANI-v2.1, WBS-GATES, KOMUTLAR, KURULUM ve bütün ilgili şablonları gerçekten oku. Genel standardı eksiksiz uygula; kişisel olgu/istem/tez doğrulanmadan yazılmaz. Dava kimliğini, izinli kökleri ve mevcut erişimi doğrula. Kaynakları özel tut.
2. Kullanıcının Dava Analiz alanında aynı dava ve önceki proje kayıtlarını ara. Varsa onu denetle ve uyarlayarak eksiklerini tamamla; mevcut dosyaları, onayları, okuma ve hesapları koru. Mükerrer proje, aktif günlük veya takip tablosu oluşturma. Uyuşmayan eski kayıtları silme/taşıma; gerekçeli ARŞİV yönlendirmesi ve RAID kaydı oluştur. İlgili kökü bulamazsan güvenli biçimde bildir, tahmin etme.
3. Yeni projede Dava Analiz/gpt-N (tek dava) ya da Dava Analiz/gpt-N-M (bağlı davalar) yapısını gerçek Drive klasörleriyle kur. Proje kısa adını kullanıcıyla belirle; tek davada vaka ağacı doğrudan proje kökünde, çoklu davada DAVALAR/gpt-N, DAVALAR/gpt-M altında. Ortak mevzuat/içtihat Dava Analiz/_ORTAK/MEVZUAT ve ICTIHAT alanlarında bir kez tutulur.
4. Aşağıdaki zorunlu kayıtları gerçek Google Docs ve Google Sheets olarak oluştur; yalnız Markdown çıktısı, dosya listesi veya klasör oluşturmak yeterli değildir. Her adımda önce aynı ad ve türdeki mevcut dosyayı ara; mevcut kayda yazmadan önce oku. Dosya kimliği, gerçek üst klasör, tür ve içerik başlıklarını geri okuyarak doğrula.
5. İzinli kaynak ailelerini ve kök bağlantılarını Kaynak sekmesine ve kaynak haritasına yaz. UYAP/OCR/GİB/CİMER/UETS ve ilgili diğer izinli kaynaklar; yeni kaynağı mevcut sisteme ekle. Mevcut özgün konumlarından oku; rutin fiziksel kopyalama yok. Kapsamı kullanıcıya bildir; verilen BAŞLAT metniyle başlatması bildirilen başlangıç kapsamının kabulüdür. Kaynak erişimi engelliyse kaynak kaydını açık tut.
6. WBS 00–12, ayrı G0–G4, M-1–M-8 görevlerini; çoklu davada O-00–O-08 ve OG0–OG4 ile M-3/O…M-7/O alt adımlarını kaydet. Gerçekleşmemiş işleri tamamlandı yazma. Acil süreleri belirle; kaynakla henüz doğrulanamayanları açık görev olarak kaydet.
7. Kendi oturumunun okuma/yazma yetkilerini fiilen test et; oluşturulan kayıtları geri oku. Yetkiyi diğer platform adına doğrulama. Mükerrer veya çelişkili kayıt varsa durumu açıkça raporla; önceki işi silme. G0 bağımsız denetim ve kullanıcı kabulü gerçekleşene kadar açık kalır.
8. Kullanıcıya gerçek bağlantıları, kapsamı, erişim/yazma ve geri okuma sonucunu, açıkları, iki proje yönlendirme belgesini, kalıcı talimatı, hazır BAŞLAT metnini ve başka yetkili yapay zekâya yapıştırılacak bağımsız KURULUM denetim komutunu ver. Başka yapay zekâyı otomatik çalıştırma zorunluluğu yoktur. Denetim komutu üretildi diye bağımsız denetim yapılmış sayılmaz. Kullanıcı denetim sonucunu yürütücüye iletir; yürütücü eksikleri giderir.

## Zorunlu merkezi kayıt seti
| Konum | Ad | Tür / içerik |
|---|---|---|
| Kök | 00-ANA-PROJE-PLANI-v2.1__PROJE__BUTUNLESIK-DAVA-YONETIMI | Google Doc; genel standart, doğrulanmamış vaka alanları |
| Kök | 00-ONCE-BUNU-OKU__DAVALAR__DEVIR-VE-CALISMA-PROTOKOLU | Google Doc; kayıt bağlantıları ve çalışma sırası |
| Kök | 00-PROJE__BAGIMSIZ-ORTAK-TAKIP-v1.4 | Google Sheet; SCHEMAS.json tracking sekmeleri, vaka etkisi sütunları yeni vaka kodlarına göre |
| Kök | PROJE-OKUMA-KUTUGU-v1 | Google Sheet, Untitled, A:Z; tek okuma ve değerlendirme kaydı |
| Kök | PROJE-TEZ-KANIT-TABLOSU-v1 | Google Sheet; genel kanıt alanları, özel hesaplar ancak onaylı hipotezle |
| Kök | PROJE-ORTAK-KANIT-DOSYASI-v1 | Google Doc |
| Günlük/ | PROJE-AKTIF-ISLEM-GUNLUGU-v1 | Google Doc; GÜNCEL NOKTA, GK-n, yürütücü ve geri okuma çapası |
| Günlük/ | PROJE Teknik İşlem Günlüğü | Google Sheet; Açık ve Hatalı, Kayıtlar; 15 teknik alan, açık/hatalı komutların görünümü |
| Kök | 00-OCR-TEK-KAYNAK__PROJE__KAYNAK-HARITASI-VE-OKUMA-DURUMU | Google Doc |
| Kök | ocr/UYAP, GİB, UETS, CİMER | Klasörler; özgün kaynak bağlantıları kullanılır, boş kalabilir |
| Kök (çoklu dava) | ORTAK-STRATEJI-VE-CAPRAZ-ANALIZ | SCHEMAS.json commonDirectories; ayrı ortak esaslı analiz |
Şema kaynağı templates/SCHEMAS.json ve eş CSV'lerdir. 20 temel takip sekmesi ve sonradan benimsenen Karar ve Sunulmuş Beyan Kütüğü; özel analiz sekmeleri onaysız eklenmez. Başlangıç satırlarında gerçek kaynak, görev, durum ve kapı kayıtları olmalıdır. Gerçek dava hakkında içerik bulunmadığında DOĞRULANMADI.

## Her vaka için bağımsız kayıt seti
SCHEMAS.json caseDirectories içindeki 00–10 ve ocr ağacı. Her vakada yedi başlangıç kaydı:
(1) 00-DAVAYA-OZEL-ANA-PROJE-PLANI klasöründe doldurulmuş kişisel olmayan vaka planı şablonu; ayrıca 00,01,02,03,04,08,09 yürürlükteki yöntem belgelerinin somut kopyaları.
(2) 00-ONCE-BUNU-OKU/GUNCEL-DURUM: berat, geçerli sürüm, son imleç ve açık işler.
(3) 01-PROJE-YONETIMI/WBS-00-12 BASLANGIC-YERLESIM-KAYDI.
(4) 02-KAYNAK-KUTUGU/TEK-OCR-KAPSAM-VE-ACIK-ISTISNALAR.
(5) 08-KALITE-RISK-KABUL/G0-G4-RISK-ISTISNA-KABUL.
(6) 10-KAYNAK-REFERANSLARI/KAYNAK-HEDEF-YERLESIM-MANIFESTOSU.
(7) Plan klasöründe ayrı vaka takip Google Sheet'i.
Analiz yapılmadan 03–07 ve 09'a sahte rapor koyma. Her somut çıktı gerçek vaka klasörüne; ortak çıktı ortak alana. Şablon içeriklerini aynen kullan, özel alanları kaynakla doldur.

## Devir ve bağımsız kontrol
Yürütücü iki Markdown yönlendirme dosyasını (00-PROJE-BUTUNLESIK-DAVA-YONETIMI-GPT-CLAUDE-ORTAK-CALISMA-SISTEMI.md ve 01-DEVIR-KAYDI-GUNCEL.md) templates/ai örneklerinden gerçek özel kayıt bağlantılarıyla üretip kullanıcıya sunar. Platform proje alanına yalnız bu iki belge ve kalıcı talimat konur. BAŞLAT ve KONTROL metinleri de kullanıma hazır üretilir. Bağımsız denetçi aynı Drive kayıtlarını açar, yeni kurulum yapmaz ve yürütücünün kayıtlarını değiştirmez; UYGUN/ŞARTLI UYGUN/UYGUN DEĞİL, kaynak dayanağı, önem ve düzeltme bildirir. Şablonlar: docs/KULLANICI-KOMUTLARI.md.

## İsteğe bağlı Apps Script
apps-script/Code.gs ayrı yardımcı alternatiftir. Doğrudan AI–Drive yöntemi için gerekmez. Yardımcıyı kullanmayı seçen kişi kendi özel CONFIG değerlerini girer ve Google izinlerini kendi ortamında onaylar; gerçek Apps Script testi ayrı statüdedir. Script'in eksikleri ana yöntem için kabul engeli değildir. Script ile kurulumda da aynı standart, gerçek kayıt doğrulaması, devir ve denetim komutu gereklidir.

### Teknik günlük görünümü
SCHEMAS.json technicalOpenView alanını uygula: Kayıtlar sekmesi 1. satırda 15 sütunlu kayıt başlıkları; Açık ve Hatalı sekmesi A1 açıklama, A2:O2 aynı başlıklar, A3 asıl filtre formülü. Bu sekme ayrı manuel kayıt sistemi değildir. Formülü kendi Sheets ortamında çalıştırarak açık/hatalı ve kapanmış komut örneklerini doğrula; formül sonucunu okuyamıyorsan kabulü açık tut. Mevcut formül ve geçmiş kayıtları koru.

Teknik görünüm boş Kayıtlar durumunda hata vermemelidir. Güncel SCHEMAS.json formülündeki boş-kayıt korumasını kullan. Kontrollü testte önce boş görünüm, sonra açık/hatalı/sonradan kapanan/devredilen/kısmi kayıtlar, son olarak tüm kayıtlar kapanınca boş görünüm doğrulanır. Gerçek projede mevcut formülü otomatik değiştirme; önce fark ve etki kaydı.

Vaka planı için templates/DAVAYA-OZEL-PLAN.md içindeki A–F alanlarının tamamını kullan; yalnız kısa plan başlığı yeterli değildir. Genel kaynak sınırı, vaka etiketi, kaynak/hedef sürüm izi ve çıktı metadata kurallarını ana plandan uygula. G0 kaynak/hedef kimliği ve yedi başlangıç kaydı dışında plan alanlarının aktarımını da doğrular.

### Mevcut proje uyarlaması — zorunlu gereklilik denetimi
Her gerekliliği UYGUN / KISMEN UYGUN / EKSİK / DOĞRULANAMADI olarak sınıflandır. Mevcut plan, komut, klasör, kaynak, tablo, günlük, okuma, analiz ve rapor envanterini güncel standartla karşılaştır; dayanaklı farkları, korunan işi, giderileni, kalan açık/engel ve doğrulama sonucunu mevcut RAID/görev kayıtlarında izle. Eski kabulleri kanıtla doğrula; eksik okuma/analiz/kaynak/teyidi açık görev yap. Acil süre, mevcut işlem ve kullanıcı kararlarını koru; yeni proje açmak veya yeni paralel kayıt oluşturmak zorunlu değildir. Önceki çalışma ve dosya adı/konumu korunur. Yeni bağlayıcı belge/günlük ancak kullanıcının açık onayı ile; eski belge aynı turda ARŞİV ve yerine geçen kayıtla işaretlenir. Diğer sistemin denetimi ikinci uyarlama değildir. Yürütücü sonuçta mevcut durum, uyumluluk, korunan ilerleme, giderilen/kalan işler, geçerli plan/günlük bağlantıları, kalıcı talimatlar ve BAŞLAT metinlerini verir. Her platform kendi erişim ve yazma yetkisini fiilen doğrular.

### Mevcut tablo şemalarının uyumluluğu
Yeni kurulumda temel 21 takip sekmesi kullanılır. Mevcut projede tarih veya dava kodu içeren eşdeğer başlıklar, ilave doğrulanmış sütunlar ve özel çalışma sekmeleri silinmez. Farkları alan bazında eşleştir; yanlış başlık, eksik zorunlu alan veya gerçek çelişkiyi ayrı kaydet. SCHEMAS.json compatibility.trackingExtensions, mevcut bir tek dava uygulamasında doğrulanan Okuma Kapsamı 18 ek alanını tanımlar (14 temel + 18 = 32 sütun). Bu alanlar varsa koru; yeni projede yalnız somut ihtiyaç ve kullanıcı kararıyla ekle. Tek A:Z okuma kütüğü ve tek merkezi takip sistemi korunur. Tarih, dava kodu, GK/EK eski yönetim atıfları ve dinamik öncül/vaka sütunları için gerçek kimlik eşlemesi yap; otomatik silme veya baştan kurma yoktur.
### M-2 birleşik kalite eşiğinin bağlayıcı uygulanması
Ayrıntılı künye, kapsam, nicel delil ve ilişkilerin kaydı ile alt belge/sayfa/madde ayrımı, bütün maddi tablo satırları ve hedefli görsel onarım birlikte asgari kalite eşiğidir. Ölçüt model adı veya özet karakter sayısı değildir. Kütükte doğrudan asıl kaynak ve mevcut hazır METİN bağlantısı bulunur. KISMİ okuma yalnız eksik aralıktan tamamlanır; yetersiz özet sağlam TAM okuma kapsamını kendiliğinden iptal etmez. Önceki ve yeni bütün özetler yeterlilik bakımından ardışık partilerde kontrol edilir. Alt belgelerin ana belgeyle ilişkisi, ek listesi ve bulunmayan ekler ayrı kaydedilir. Gerekli maddi ifadeler özgün kaynağa sadık kısa alıntı ve kesin konumla, tablo satırlarının değerleri mevcut kütük veya kanıt tablosunda yeniden bulunabilir şekilde korunur. Özet ve tam satır kaydı arasında bağlantı zorunludur. Erişim engeli, kaynak kalitesi, OCR hatası, gerçek boş alan ve kaynakta bulunmayan ek ayrı sınıflandırılır; çözülmemiş maddi alan TAM kabul edilmez. Son durum ile eski onarım notu çelişirse kaynak ve gerekçeyle uzlaştır. G0'da bu kuralların ana plan, vaka planı, okuma kütüğü, kalıcı yürütücü talimatı ve BAŞLAT/DEVAM komutlarına aktarımını; M-2'de fiilî uygulamayı denetle. Ayrı kalite kütüğü açma.


### Eski yönetimsel kayıt kodları
Yalnız yönetimsel EK-n öneklerini GK-n'ye dönüştür; sayı, geçmiş atıf bağı ve kaynak belge adlarını koru. Gerçek dilekçe eki EK-n ve ilgili kaynak atıfları kesinlikle değiştirilmez. İlave araştırma/içtihat notu İLAVE; dosya adı ILAVE. Mevcut aktif günlük, devir, takip/kütük yönetim referansları ve geri okuma çapalarını aynı kayıt sisteminde denetle. Belirsiz EK atfını otomatik değiştirme; önce türünü doğrula. G0 bu ayrımı da denetler. 

Bağlantı doğrulaması: teslimdeki her gerçek plan, tablo, günlük ve kaynak bağlantısını ilgili nesnenin doğrulanmış kimliğiyle eşleştir. Yazılmış URL tek başına erişim kanıtı değildir. Özellikle vaka takip tablosunun kendi plan klasöründeki gerçek ID'si ile plan/devir bağlantısı eşleşmelidir. Hatalı yönetim bağlantısı aynı kayıt içinde düzeltilir, kaynak belge adı ve geçmiş atıf korunur. Kalıcı talimat ve BAŞLAT metinleri kullanılan her yetkili platformda ayrı ayrı kullanılabilir şekilde teslim edilir; aynı merkezi kayıtları işaret eder.

İsteğe bağlı yardımcı, hedef olarak mevcut Dava Analiz klasörünün kimliğini alır; gpt-vaka kökünü ana standartla aynı adlandırır. Eski yardımcıdan kalan farklı isimli proje kökü saptanırsa durur; AI mevcut kayıtları inceleyip uyarlama kararı verir, otomatik taşıma veya ikinci kurulum yapılmaz. Yardımcı yalnız kurulum iskeleti ve bağlantı çıktısı sağlar; vaka kimliği, gerçek kaynak kapsamı, kişiselleştirilmiş plan, devir/denetim komutlarının kullanıcıya teslimi ve G0 kabulü yetkili AI ile doğrulanır. Teknik günlük formülünün yazım/geri okuması yerel taklit testinde, hesaplanan sonuç ise ayrı gerçek Sheets testinde değerlendirilir. Apps Script gerçek çalışma ortamı henüz doğrulanmadı.
