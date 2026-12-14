# Davaya özel ana plan — zorunlu şablon (v2.1 uyarlaması)
Bu şablon her vaka için kendi plan klasöründe gerçek Google Doc olarak kişiselleştirilir. Kaynağı olmayan vaka verisi DOĞRULANMADI; başlangıçta boş alanlar, gerçek kimlik ve kaynak URL ile açık bırakılır. Merkezî şablon değiştirilmez. Bağlayıcı v2.1, Proje Anayasası ve M-2 okuma/özet/kayıt kalitesi hükümleri aynen uygulanır. G0'da aktarım ve kullanılabilir kütük alanları, M-2'de fiilî tam okuma ve kalite ayrı doğrulanır.

## A. Dava kimliği ve kaynak
- Dava ID: [DAVA_ID]; grup proje ID: [GRUP_ID / UYGULANMAZ]; proje kısa adı: [PROJE].
- Seçili kaynak dava klasörünün tam adı, Drive ID ve URL: [DOĞRULA]. Mahkeme, esas yılı ve tam esas numarası: [KAYNAK KLASÖRÜ + BELGEDEN DOĞRULA].
- Dava konusu, taraflar, talep, hukuki sorun, dava aşaması ve süre: DOĞRULANMADI. Hipotez ve geçerli sürümü: DOĞRULANMADI; kullanıcı kabulü: BEKLİYOR.
- İzinli tek kaynak kökü ve ilgili aileler, seçili UYAP ile ilişkili/öncül dosyanın izinli kapsamı: [BAĞLANTILAR]. Kapsam içi/dışı, bilinmeyenler, son tarama: [DOĞRULANMIŞ KAYIT].
- Yürürlükteki yönetim standardı: v2.1; kaynak yöntem dokümanı sürümü ve vaka kopyasının kaynak/hedef ID'leri: [KAYIT].
- Davaya özel plan, vaka kökü, vaka/ocr, vaka takip tablosu ve ilgili merkezi kayıtların gerçek URL ve ID'leri: [KAYIT DİZİNİ].
- Proje sahibi ve karar/sunum/kabul yetkisi: [ROL/KISI]; yürütücü, denetçi ve erişim/yazma testi: [DOĞRULA]. G0: AÇIK. Oluşturma/son güncelleme: [TARİH]; son okuma imleci ve açık iş: [DURUM]. Paydalar bilinmiyor.

## B. Vaka yerleşimi ve ortak katman
Tek vaka Dava Analiz/gpt-N/; bağlantılı vakada Dava Analiz/gpt-N-M/DAVALAR/gpt-N/. Her vaka ayrı plan, WBS 00–12, G0–G4 ve bağımsız rapor. Grup ORTAK alanı esaslı delil, usul, olay, mali/illiyet, çifte sayım, hukuk, risk ve strateji; bağımsız vakaları ikame etmez.
- 00-DAVAYA-OZEL-ANA-PROJE-PLANI: bu plan, 00/01/02/03/04/08/09 yürürlükteki yöntem belgeleri ve ayrı gerçek takip tablosu.
- 00-ONCE-BUNU-OKU: berat, sürüm, durum, son imleç ve açık işler; 01-PROJE-YONETIMI: WBS, kapılar, bağımlılık, rol, karar ve değişiklik; 02-KAYNAK-KUTUGU: izinli kaynak haritası, tam okuma ve ilgililik/istisna.
- 03-USUL-VE-KRONOLOJI: usul, süre, tebligat; 04-IDDIA-SAVUNMA-DELIL: iddia, savunma, olgu-delil; 05-TEKNIK-VE-MALI: kimlik, dönem, rapor, tutar, statü, işlem ve illiyet.
- 06-HUKUKI-ANALIZ: norm, içtihat, lehe/aleyhe ve karşı tez; 07-RAPORLAR-VE-STRATEJI: bağımsız vaka raporu ve taslak; 08-KALITE-RISK-KABUL: RAID, kalite, G0–G4, istisna; 09-NIHAI-TESLIMLER: yalnız kabul edilmiş vaka çıktısı; 10-KAYNAK-REFERANSLARI: kaynak-hedef manifestosu, sürüm, kapsam.
- ocr/UYAP, GİB, UETS, CİMER: özgün kaynaklar değişmez, rutin fiziksel kopyalama yoktur; gerekirse klasörler boş. Kaynak bağlantıları gerçek vaka kayıtlarına işlenir.

## C. Vaka WBS uygulama ve bağımlılık
Her satır için [DURUM / GİRDİ / ÇIKTI_URL / BAĞIMLILIK / KONTROL / KABUL / AÇIK].
| Paket | Vaka uygulaması |
|---|---|
| WBS-00 | Berat, plan, yerleşim, erişim |
| WBS-01 | Kanonik envanter, tam okuma ve kaynak kayıtları |
| WBS-02 | Usul ve tebligat/süre |
| WBS-03 | İddia, savunma ve ara karar |
| WBS-04 | Taraf, kimlik, şirket, devir ve rapor |
| WBS-05 | Mali/vergisel ve miktarsal hesap |
| WBS-06 | Teknik delil ve illiyet |
| WBS-07 | Uygulanabilir mevzuat/içtihat |
| WBS-08 / 08.R | Aleyhe delil, karşı tez, gider/ücret riski |
| WBS-09 | Bu vakaya ait nihai rapor |
| WBS-10 / 10.D | Ortak strateji ve dilekçe/delil sunum planı |
| WBS-11 | Bağımsız kalite denetimi |
| WBS-12 | Teslim, değişiklik ve yeni evrak |
Başlangıç M-1–M-8: BAŞLAMADI; vaka WBS durumu BAŞLAMADI. Gerçekleşme kendi takip tablosuna ve doğru vaka klasörüne yazılır. Başka davanın sonucu ayrı kaynakla teyit edilmeden gerçek kabul edilmez.

## D. Vaka kabul kapıları
G0 [AÇIK]: gerçek vaka kimliği ve kişiselleştirilmiş plan, berat, yedi başlangıç kaydı, yerleşim ve yöntem kopyalarının kaynak/hedef izleri, gerçek kaynak/çıktı bağlantıları, erişim/yazma testleri, bağımsız kontrol ve kullanıcı kabulü.
G1 [AÇIK]: dava dosyası evrakının ve sonuca etkili raporların tamamı sayfa/birim bazında TAM; izinli vaka kaynakları ve usul ara kabulü; ilgili/ilgisiz, okunamayan ve kalan kapsam ayrı. G1 bütün korpusun tamamlandığı anlamına gelmez; nihai tam kapsam G3'te.
G2 [AÇIK]: bütün esaslı maddi iddia/savunma, kimlik, rapor, teknik/mali hesap ve illiyetin belgeye dayalı doğrulaması; belirsizlikler açık.
G3 [AÇIK]: bilinen benzersiz kaynakların %100 tam okuma ve değerlendirmesi; yeniden üretilebilir hesap, tek sayım, resmî norm/içtihat tam metni, güçlü lehe/aleyhe tez, süre/usul/masraf riski, bağımsız kontrol ve proje sahibi onayı. Kritik açık varken kapanmaz.
G4 [AÇIK]: vaka nihai raporu, bağımsız denetim, istisna, sürüm/teslim manifestosu, proje sahibi kabulü. G/OG ve diğer vaka kabulleri birbirine otomatik yansımaz.

## E. Şablon ve sürüm kontrolü
Şablonun yalnız bağlantısını vermek veya başlığını değiştirmek yetmez. Gerçek vaka kopyasını kaynak standart sürümü, kaynak/ hedef ID, oluşturma durumu ve davaya özel uygulama notuyla doldur; kaynak standardı değiştirme. Yeni standart eski vaka planını kendiliğinden güncel yapmaz; uyarlama/etki ve onay gerektiren hususları kaydet. Önceki doğrulanmış iş yerinde korunur; silme ve gereksiz tekrar yok.

## F. Devam ve çıktı kontrolü
İlk ve her yeni oturumda vaka planı, son durum, gerçek yerleşim, son kaynak/sayfa/satır, açık/engelli iş, karar, değişiklik ve güncel kaynak farkı okunur. Ortak kaynak bir kez teknik olarak okunabilir; her vaka için ilgililik, kanıt ve bağlantı ayrı. İzinli kaynak dışına ve seçilmemiş diğer üst seviye dava klasörlerine girilmez. Mahkeme işlemi, e-imza veya sunum ancak açık yetki ve gerçekleşme belgesiyle ifade edilir. Kullanıcı kararı ve kabulü saklıdır. 
