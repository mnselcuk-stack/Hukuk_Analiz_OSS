# KURULUM — Google Drive

1. İzinli kaynak arşivlerini kendi Google Drive hesabında oluştur. OCR/UYAP altında yalnız seçili davalar; GİB/UETS/CİMER ve diğer kaynaklar yalnız kullanıcının izin verdiği köklerden. Özgün belgeler özel kalır.
2. Google Apps Script (script.google.com) üzerinde yeni bir proje aç. apps-script/Code.gs içeriğinin tamamını yapıştır. Dosyanın başındaki CONFIG alanını kendi proje kodun, özel hedef Drive klasör ID'n, her davanın kodu ve kaynak klasör ID'si, izinli ortak kökler ile doldur. Örnekler gerçek veri değildir. CONFIG içinde kaynak ve çalışma kökleri farklı olmalıdır.
3. Önce validateConfiguration fonksiyonunu çalıştır. Ardından KURULUM fonksiyonunu çalıştır ve Google'ın izin ekranını incele. Kod yalnız kendi hesabındaki Drive, Docs ve Sheets nesneleriyle çalışır; dış ağa veri gönderen kod yoktur. Kurulum günlüğündeki proje kökü URL'sini kaydet.
4. Oluşan kökte 00 ana plan, önce oku, 20 standart takip sekmesi + Karar ve Sunulmuş Beyan Kütüğü, A:Z okuma kütüğü, kanıt tablosu/dosyası, teknik ve aktif günlük, kaynak haritası, her dava için 00–10/ocr ve ayrı plan/takip; çoklu davada ortak analiz klasörleri. Kurulum yeniden çalıştırılırsa mevcut kayıtlar korunur; mevcut uyumsuz başlık veya aynı adlı birden fazla dosya varsa hata verir.
5. Her yetkili AI platformunda proje oluştur. Oluşturulan iki proje belgesini ve kalıcı talimatı kullan; özel Drive bağlantılarına sadece yetkili hesaplar erişsin. Her sistem kendi okuma/yazma erişimini fiilen test etsin. Bir yürütücü KURULUM'u yapar, üretmeyen sistem bağımsız denetler. G0 varsayılan AÇIK, elle/AI doğrulaması gerekir.
6. BAŞLAT, DEVAM, DURUM, TARA, KONTROL komutlarını kullan. Kaynak okuma, hukuki değerlendirme ve denetim AI tarafından yetkili araçlarla yapılır; Apps Script sadece kurulum ve yapısal kontrolü sağlar. Kurulum çalışmış olsa bile analiz tamamlandı demek değildir.
7. Mevcut projeyi uyarlarken önce aynı isim/kimliği bul; geçmişi silme. Farklı eski yerleşim varsa önce envanter/konum eşleme ve bağımsız denetim; otomatik birleştirme yapılmaz. Kopya/manifesto sekmesi geçmiş ve istisna izidir; güncel yöntem kaynakları özgün konumunda okur, rutin fiziksel kopyalama yapmaz.
8. Kaynak dosya adı, kimlik, erişim URL ve gerçek içerik GitHub'a yazılmaz. Public sorun bildirimlerinde sadece sentetik veri kullanılır.

Bu kurulum aracı mevcut Drive standardından türetilmiş yeni bir yardımcıdır; önce sentetik bir özel Drive alanında gerçek Google izinleri ve yeniden çalıştırma denenmelidir. Otomatik arka plan/kota-reset ajanı, OCR servisi veya hukuk doğruluğu garantisi değildir.


Her vakada 7 başlangıç kaydını ve gerçek konumlarını bağımsız denetle. Ayrı berat, G0–G4/risk/istisna ve yerleşim manifestosu eksikse G0 açık kalır. A–M veri sözlüğünü mevcut kayıtlarda uygula.