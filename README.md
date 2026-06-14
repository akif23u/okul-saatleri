# 🏫 İBMTAL Ders Çizelgesi ve Zil Sistemi (Ağ Tabanlı)

Bu proje, okul içindeki iki farklı bilgisayarın (Müdür Yardımcısı PC'si ve Ekran Kiosk PC'si) tek bir merkezden eşzamanlı olarak ders çizelgesini yönetmesini ve görüntülemesini sağlar.

Müdür yardımcısının yaptığı tüm değişiklikler **anında (otomatik olarak 5 saniye içinde)** Özge hocanın ekrana bağladığı bilgisayara yansır.

---

## 📁 Proje Klasör Yapısı

Sistem, tek bir karmaşık dosya yerine modern ve temiz bir web projesi mimarisine dönüştürülmüştür:

```text
ibmtal-ders-cizelgesi/
│
├── app.py                  # Flask Web Sunucu (Backend)
├── program.json            # Ders saatlerinin saklandığı veri dosyası
├── baslat.bat              # Tek tıkla sistemi başlatan Windows dosyası
│
├── templates/
│   └── index.html          # Ana ekran tasarımı (Arayüz)
│
└── static/
    ├── css/
    │   └── style.css       # Görsel tema ve animasyonlar
    ├── js/
    │   └── script.js       # Saat, geri sayım ve otomatik güncelleme kodları
    ├── images/
    │   └── school_logo.png # Okul logosu resimleri
    └── audio/
        ├── zil.mp3         # Orijinal Teneffüs/Zil sesi
        ├── zilOgrenci.mp3  # Derse Giriş (Öğrenci) Zili
        └── zilOgretmen.mp3 # Öğretmen Zili
```

---

## 🚀 Kurulum ve Çalıştırma Adımları

Sistemi başlatmak için iki farklı seçeneğiniz vardır:

### 🌟 YÖNTEM A: Masaüstü Uygulaması Olarak Çalıştırma (En Pratik ve Premium Yöntem)
Proje klasörü içindeki **`IBMTAL_Ders_Cizelgesi.exe`** dosyasına çift tıklayarak sistemi başlatabilirsiniz.
- **Tarayıcı Bağımsızdır:** Google Chrome veya diğer tarayıcılardan bağımsız, kendine ait özel bir pencerede açılır.
- **Özel Pencere Motoru:** Windows'un yerleşik ve yüksek performanslı modern **Microsoft Edge WebView2** (Chromium tabanlı) motorunu kullanır.
- **Görev Çubuğu Simgesi:** Uygulamanın görev çubuğundaki simgesi otomatik olarak okulunuzun şık logosunu kullanır.
- Arka planda Flask sunucusunu otomatik olarak başlatır, böylece Özge hocanın ekranı da aynı ağdan bu bilgisayara bağlanabilir!

### 💻 YÖNTEM B: Konsol / Web Sunucu Olarak Çalıştırma (Geliştirici/Fallback Yöntem)
1. Projenin bulunduğu **`ibmtal-ders-cizelgesi`** klasörünü müdür yardımcısının bilgisayarına kopyalayın.
2. Klasör içindeki **`baslat.bat`** dosyasına çift tıklayın.
   - Bu dosya, bilgisayarda `Flask` kütüphanesi yüklü değilse otomatik olarak yükleyecek ve sunucuyu başlatacaktır.
3. Siyah komut penceresinde şuna benzer bir ekran göreceksiniz:
   ```text
   =======================================================
    İBMTAL DERS ÇİZELGESİ VE ZİL SİSTEMİ BAŞLATILDI
   =======================================================
    * Müdür Yardımcısı PC'si (Yönetim): http://localhost:5000
    * Okul Ekranı PC'si (Bağlantı Adresi): http://192.168.1.100:5000
   =======================================================
   ```

---

## ⚙️ Çizelgeyi Güncelleme (Yönetim)

1. Müdür yardımcısı kendi bilgisayarından uygulamayı (`IBMTAL_Ders_Cizelgesi.exe`) açar veya tarayıcıdan `http://localhost:5000` adresine girer.
2. Sağ üst köşedeki **⚙ SİSTEM YÖNETİMİ** veya **🧪 TEST MODU** butonlarından birine tıklar. (Üst üste binme sorunları tamamen çözülmüştür, şık bir yan yana panel buton barı oluşturulmuştur!)
3. Derslerin isimlerini, giriş ve çıkış saatlerini düzenleyip **SİSTEMİ GÜNCELLE** butonuna basar.
4. Bu değişiklik anında `program.json` dosyasına yazılır ve ekrandaki bilgisayar **sayfa yenilenmeye gerek kalmadan 5 saniye içinde** kendini günceller.

---

## 🧪 Sistem Test Paneli ve Zaman Manipülasyonu

Sağ üst köşedeki **🧪 TEST MODU** butonuna tıklayarak açılan şık panel üzerinden sistemi anlık olarak test edebilirsiniz:
1. **Zil Sesleri Testi:** Fare ile ekrana en az bir kez tıkladıktan sonra *ÖĞRENCİ ZİLİ*, *ÖĞRETMEN ZİLİ* ve *TENEFFÜS ZİLİ* butonlarına tıklayarak okul zil seslerini tarayıcı üzerinden manuel çaldırıp test edebilirsiniz.
2. **Zaman Manipülasyonu (Zaman Yolculuğu):** "Test Modunu Aktif Et" seçeneğini işaretlediğinizde, gerçek sistem saati durdurulur ve ekran rengi test yeşiline bürünür.
   - **Saat Girme:** Simüle edilen saate istediğiniz değeri girebilirsiniz.
   - **İleri/Geri Sarma:** `-5 Dk`, `-1 Dk`, `+1 Dk` ve `+5 Dk` butonlarına basarak zamanı kaydırabilirsiniz.
   - Zamanı bir ders veya teneffüsün başlangıç/bitiş saniyesine (Örn: Ders 08:30'da başlıyorsa 08:29:58'e) getirerek **zillerin otomatik çalma mantığını ve ders kartlarının geçiş animasyonlarını** canlı olarak deneyimleyebilirsiniz!

---

## 🔔 Otomatik Ses/Zil Çalma Mantığı
- **Derse Giriş Zili (Öğrenci)**: Ders başlangıç saatinden tam 2 dakika (120 saniye) önce çalar.
- **Öğretmen Zili**: Ders başlangıç saatinde çalar.
- **Teneffüs Zili**: Ders bitiş saatinde çalar.

> ⚠️ **UYARI**: Tarayıcı güvenlik kuralları gereği, seslerin otomatik çalabilmesi için sayfaya en az bir kere fare ile tıklanmış olması (kullanıcı etkileşimi) gerekmektedir. Ekrandaki tarayıcıyı açtıktan sonra ekrana bir kez tıklamayı unutmayın!

---

## 🔒 Olası Bağlantı Sorunları ve Çözümleri

### Diğer Bilgisayardan Sayfa Açılmıyor mu?
Eğer Özge hocanın bilgisayarından `http://192.168.x.x:5000` sayfasına erişemiyorsanız, iki olası sebebi vardır:

1. **Aynı Ağda Olmamak**: Her iki bilgisayarın da aynı okul modemi veya ağına bağlı olduğundan emin olun.
2. **Windows Güvenlik Duvarı Engeli**: Müdür yardımcısının bilgisayarındaki güvenlik duvarı Flask'ın dışarıya yayın yapmasını engelliyor olabilir.
   - **Çözüm**: Müdür yardımcısının PC'sinde *Denetim Masası > Güvenlik Duvarı > Bir uygulamanın geçişine izin ver* diyerek Python veya Flask portuna (5000) izin verin ya da geçici olarak okul ağında güvenlik duvarını kapatın.
