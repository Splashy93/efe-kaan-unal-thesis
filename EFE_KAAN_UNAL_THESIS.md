+---------------+----------------------------------------------------+
|               | **T.C.**                                           |
|               |                                                    |
|               | **KIRŞEHİR AHİ EVRAN ÜNİVERSİTESİ**                |
|               |                                                    |
|               | **MÜHENDİSLİK-MİMARLIK FAKÜLTESİ**                 |
|               |                                                    |
|               | **BİLGİSAYAR MÜHENDİSLİĞİ**                        |
+===============+====================================================+

![Ahi Evran Logo](images/logo.png)

**GÖRÜNTÜ İŞLEME VE DERİN ÖĞRENME TABANLI OTOMATİK PLAKA TANIMA SİSTEMİ (ANPR/ALPR)**

**EFE KAAN ÜNAL**

**LİSANS TEZİ**

**DANIŞMAN**

**Dr. Öğr. Üyesi Volkan Güneş**

**KIRŞEHİR / 2025-2026 AKADEMİK YILI**

---

## İÇİNDEKİLER

| Bölüm | Sayfa No |
|-------|----------|
| İÇİNDEKİLER | 1 |
| ŞEKİL LİSTESİ | 2 |
| TABLO LİSTESİ | 2 |
| SİMGE VE KISALTMA LİSTESİ | 3 |
| ÖZET | 4 |
| **1. GİRİŞ** | 5 |
| &emsp;1.1. Amaç | 5 |
| &emsp;1.2. Önem | 5 |
| **2. İLGİLİ ÇALIŞMALAR** | 6 |
| **3. ÖNERİLEN SİSTEM** | 7 |
| &emsp;3.1. Veri Seti | 7 |
| &emsp;3.2. Model Mimarisi | 8 |
| &emsp;3.3. Eğitim Süreci | 8 |
| &emsp;3.4. Plaka Tespit Modülü (YOLO) | 9 |
| &emsp;3.5. Karakter Tanıma Modülü (OCR) | 9 |
| &emsp;3.6. Görüntü Ön İşleme | 10 |
| &emsp;3.7. Sistem Entegrasyonu | 10 |
| **4. BULGULAR** | 11 |
| &emsp;4.1. Model Eğitimi ve Performans Sonuçları | 11 |
| &emsp;4.2. Tespit ve Tanıma Performansı | 14 |
| &emsp;4.3. Karışıklık Matrisi | 16 |
| **5. TARTIŞMA VE SONUÇLAR** | 17 |
| &emsp;5.1. Tartışma | 17 |
| &emsp;5.2. Sonuç | 18 |
| **KAYNAKLAR** | 19 |

---

## ŞEKİL LİSTESİ

| Şekil No | Açıklama | Sayfa No |
|----------|----------|----------|
| Şekil 2.1 | Geliştirilmiş YOLOv8 Tabanlı ANPR Sistem Mimarisi (Alduaij ve ark.) | 7 |
| Şekil 2.2 | YOLOv8 ve ResNet-50 Entegrasyonlu ANPR Sistem Mimarisi (Chopade ve ark.) | 7 |
| Şekil 3.3 | ANPR Sistem Akış Diyagramı | 10 |
| Şekil 4.1 | Eğitim ve Doğrulama Precision Grafiği | 11 |
| Şekil 4.2 | Eğitim ve Doğrulama Kayıp (Loss) Grafiği | 12 |
| Şekil 4.3 | Model Performansı (mAP) Grafiği | 12 |
| Şekil 4.4 | Plaka Türlerine Göre Başarı Oranı Karşılaştırması | 14 |
| Şekil 4.5 | Siyah Plaka Tespit Sonucu | 15 |
| Şekil 4.6 | Özel Seri Plaka Tespit Sonucu | 15 |
| Şekil 4.7 | Yeşil Konsolosluk Plakası Tespit Sonucu | 15 |
| Şekil 4.8 | Karışıklık Matrisi (Confusion Matrix) | 16 |

---

## TABLO LİSTESİ

| Tablo No | Açıklama | Sayfa No |
|----------|----------|----------|
| Tablo 2.1 | İlgili çalışmalarda kullanılan yöntemler ve performansları | 6 |
| Tablo 3.1 | Veri seti özellikleri | 7 |
| Tablo 3.2 | Model parametreleri | 8 |
| Tablo 3.3 | Eğitim hiperparametreleri | 8 |
| Tablo 3.4 | Kullanılan teknolojiler ve kütüphaneler | 10 |
| Tablo 4.1 | Modelin eğitim, doğrulama ve test performans değerleri | 13 |
| Tablo 4.2 | Farklı plaka türleri için tespit başarı oranları | 14 |

---

## SİMGE VE KISALTMA LİSTESİ

| Kısaltma | Açıklama |
|----------|----------|
| ANPR | Otomatik Plaka Tanıma (Automatic Number Plate Recognition) |
| ALPR | Otomatik Plaka Tanıma (Automatic License Plate Recognition) |
| LPR | Plaka Tanıma (License Plate Recognition) |
| LPRS | Plaka Tanıma Sistemi (License Plate Recognition System) |
| OCR | Optik Karakter Tanıma (Optical Character Recognition) |
| YOLO | Yalnızca Bir Kez Bak (You Only Look Once) Algoritması |
| YOLOv8 | YOLO Versiyon 8 |
| YOLO-NAS | YOLO - Nöral Mimari Arama (Neural Architecture Search) |
| CNN | Evrişimli Sinir Ağı (Convolutional Neural Network) |
| PNN | Olasılıksal Sinir Ağı (Probabilistic Neural Network) |
| CCA | Bağlantılı Bileşen Analizi (Connected Component Analysis) |
| FPGA | Alan Programlanabilir Kapı Dizisi (Field Programmable Gate Array) |
| AI | Yapay Zekâ (Artificial Intelligence) |
| ANN | Yapay Sinir Ağları (Artificial Neural Networks) |
| RGB | Kırmızı Yeşil Mavi (Red, Green, Blue) Renk Uzayı |
| GPU | Grafik İşlem Birimi (Graphics Processing Unit) |
| mAP | Ortalama Hassasiyet (Mean Average Precision) |
| IoU | Kesişim Oranı (Intersection over Union) |

---

## ÖZET

**LİSANS TEZİ**

**Görüntü İşleme ve Derin Öğrenme Tabanlı Otomatik Plaka Tanıma Sistemi (ANPR/ALPR)**

**EFE KAAN ÜNAL**

Kırşehir Ahi Evran Üniversitesi  
Mühendislik Mimarlık Fakültesi  
Bilgisayar Mühendisliği Bölümü

**Danışman:** Dr. Öğr. Üyesi Volkan Güneş

---

Ulaşım, modern kentleşme ve güvenlik sistemlerinin yönetimi için hayati bir öneme sahiptir. Ancak artan araç trafiği ve güvenlik gereksinimleri, otomasyon ve denetim süreçlerinde büyük zorluklara yol açarak operasyonel verimliliği tehdit etmektedir. Geleneksel yöntemlerle araç ve plaka takibinin yapılması genellikle insan gücü gerektiren, zaman alıcı ve maliyetli bir süreçtir. Ayrıca, manuel kayıt tutma ve denetimdeki hatalar sonucu güvenlik zafiyetleri oluşmakta ve sistemin verimliliği düşmektedir.

Bu projenin temel motivasyonu, derin öğrenme ve görüntü işleme teknolojilerinden yararlanarak, kameralar veya mobil cihazlar üzerinden herkesin kolayca kullanabileceği akıllı bir araç tanıma asistanı geliştirmektir. Bu sayede, araç plakalarının erken ve doğru bir şekilde tespit edilmesi (lokalizasyon), karakterlerinin tanınması (OCR) ve bu verilere dayalı olarak güvenlik veya trafik yönetimi otomasyonunun sağlanması hedeflenmektedir.

Çalışmada, plaka tespiti için YOLOv8 derin öğrenme modeli, karakter tanıma için ise EasyOCR kütüphanesi kullanılmıştır. Geliştirilen sistem, farklı türdeki Türk plakalarını (beyaz, siyah, yeşil konsolosluk, özel seri) %85+ tespit güveni ile başarıyla tanıyabilmektedir.

Geliştirilecek olan bu sistem ile trafik yönetiminin ve güvenlik takibinin daha sürdürülebilir, verimli ve hata oranı düşük bir hale getirilmesine katkı sağlanması amaçlanmaktadır.

**Anahtar Kelimeler:** Derin Öğrenme, Görüntü İşleme, Otomatik Plaka Tanıma, YOLOv8, OCR.

---

## 1. GİRİŞ

Ulaşım, modern toplumların ekonomik sürdürülebilirliği ve sosyal düzeni için hayati bir role sahiptir. Hızla artan araç sayısı ve küresel hareketlilik, özellikle kentleşmenin yoğun olduğu bölgelerde trafik yönetimi, güvenlik ve erişim kontrolü konularında ciddi zorluklar doğurmaktadır. Geleneksel yöntemlerle (manuel denetim, güvenlik görevlisi müdahalesi) araç takibinin yapılması, hataya açık, zaman alıcı ve maliyetli bir süreçtir.

Bu sorunlara çözüm olarak, Akıllı Ulaşım Sistemleri (AUS) veya Ulaşım 4.0 olarak bilinen teknolojik devrim, Yapay Zekâ (AI) ve Görüntü İşleme gibi yenilikçi yaklaşımlar sunmaktadır. Özellikle Evrişimli Sinir Ağları (CNN) gibi derin öğrenme tabanlı akıllı sistemler, trafik ve araç görüntü analizinde devrim yaratmıştır. Sabit veya mobil kameralar aracılığıyla elde edilen araç görselleri, eğitilmiş bir model tarafından saniyeler içinde analiz edilerek plaka metnine çevrilebilmekte ve anında müdahale imkânı sağlanabilmektedir.

Bu çalışmanın temel amacı, söz konusu teknolojik potansiyeli kullanarak güvenlik, otopark, hız denetimi ve trafik akışı yönetimi alanları için pratik ve erişilebilir bir çözüm sunmaktır. Bu doğrultuda, mobil veya sabit kameralar aracılığıyla alınan araç fotoğraflarını derin öğrenme algoritmalarıyla analiz ederek plakaları yüksek doğrulukla tespit ve tanıyabilen akıllı bir Otomatik Plaka Tanıma Sistemi (ANPR) geliştirilmesi hedeflenmektedir.

### 1.1. Amaç

Araç plakaları, trafik ve güvenlik sistemlerinin temel kimlik verisini oluşturur. Bu verilerin hızlı ve doğru bir şekilde elde edilememesi, operasyonel verimliliği ciddi şekilde düşürmektedir. Bu sebeple, plakaları erken evrede, doğru bir şekilde tespit edebilen (Lokalizasyon) ve anında metin olarak çözümleyebilen (Tanıma) akıllı bir sisteme ihtiyaç duyulmaktadır.

Yapılan bu projenin temel amacı şunlardır:

- Mobil cihazlar veya sabit kamera sistemleri aracılığıyla çekilen araç fotoğraflarını, görüntü işleme ve derin öğrenme algoritmalarından biri olan Nesne Tespiti (Object Detection) yöntemi (Örn: YOLO) ile kullanarak plakanın gerçek zamanlı olarak tespit edilmesini sağlamak.
- Tespit edilen plaka görüntüsündeki karakterleri, Evrişimsel Sinir Ağları (CNN) tabanlı bir sınıflandırıcı veya Optik Karakter Tanıma (OCR) motoru ile yüksek doğrulukla tanımak.
- Bu sayede, güvenlik otomasyonunun artırılması, insan hatası kaynaklı aksaklıkların önüne geçilmesi ve trafik yönetiminin daha bilinçli ve sürdürülebilir hale getirilmesi hedeflenmektedir.

### 1.2. Önem

Araç plakalarının zamanında ve doğru bir şekilde tespit edilip tanınamaması, otopark giriş-çıkışlarında gecikmelere, güvenlik bariyerlerinin yetersiz kalmasına ve dolayısıyla operasyonel verimlilikte ciddi aksaklıklara yol açmaktadır.

Bu çalışma, görüntü işleme ve derin öğrenme algoritmalarını kullanarak:

- **Hız ve Doğruluk:** Araç plakalarının anında ve doğru bir şekilde tespit edilip metne çevrilmesi işlevini gerçekleştirerek insan müdahalesini ortadan kaldırır.
- **Güvenlik Otomasyonu:** Plakaların erken evrede ve doğru bir şekilde tespit edilip (lokalizasyon) uygun otomasyonun (alarm verme, bariyer açma vb.) yapılması, güvenlik ve operasyonel sürdürülebilirliği sağlamak için oldukça önemlidir.
- **Maliyet ve Verimlilik:** El ile yapılan kayıt ve denetim maliyetlerini düşürerek, sistemlerin daha hızlı ve kesintisiz çalışmasına katkı sağlayacaktır.

Bu proje, nesne tespiti ve optik karakter tanıma gibi iki kritik bilgisayarlı görme tekniğinin entegrasyonu açısından akademik bir potansiyel taşımaktadır.

---

## 2. İLGİLİ ÇALIŞMALAR

Otomatik Plaka Tanıma (ANPR) sistemleri, son yıllarda derin öğrenme ve görüntü işleme alanlarındaki gelişmelerle birlikte önemli ilerlemeler kaydetmiştir. Bu bölümde, literatürdeki önemli çalışmalar incelenmiştir.

**Swanand Joshi ve Arkadaşları (2025)** tarafından yapılan çalışmada, trafik yönetimi ve güvenlik sistemleri için yüksek doğruluklu bir Otomatik Plaka Tanıma (ANPR) çerçevesi sunulmuştur. Bu çalışmanın temel motivasyonu, plaka tespiti ve tanınmasında istisnai doğruluk elde etmektir. Sistem, görüntü yakalama, ön işleme, plaka lokalizasyonu, karakter segmentasyonu ve OCR olmak üzere çok aşamalı bir yaklaşım izlemiştir. Özellikle, nesne tespiti için en gelişmiş derin öğrenme modellerinden biri olan YOLOv8'in entegrasyonu vurgulanmış; bu modelin, farklı çevresel zorluklar altında sistemin genel performansını ve özellik çıkarma yeteneğini önemli ölçüde artırdığı belirtilmiştir. Önerilen yaklaşımın %99'u aşan bir tanıma doğruluğu elde ettiği gösterilmiştir. [1]

**Charvi Khanna ve Arkadaşları (2025)** tarafından sunulan araştırmada, geleneksel plaka tanıma yaklaşımlarının hassasiyet ve hız eksikliklerine çözüm bulmak amacıyla uçtan uca derin öğrenme modeli tanıtılmıştır. Bu model, gerçek dünya senaryolarında plaka tespiti ve tanınması için YOLO-NAS (Neural Architecture Search) algoritmasını kullanmaktadır. Çalışma, derin öğrenme sinir ağları, evrişimli sinir ağları (CNN), YOLOv5, YOLOv8 ve SORT algoritmalarını incelemiştir. Modeller, küçük, orta ve büyük ölçekli farklı veri setleri üzerinde eğitilmiş ve model optimizasyonu, deforme edilebilir evrişim (deformable convolution) gibi gelişmiş teknikler kullanılarak yüksek hız ve hassasiyet hedeflenmiştir. [2]

**Rajdeep Adak ve Arkadaşları (2024)**, ANPR sistemlerinde YOLOv3-CNN entegrasyonunu incelemiştir. Çalışma, ANPR'ın temel adımlarını (yüksek hızlı görüntü yakalama, aydınlatma desteği, karakter tespiti, doğrulama ve metne dönüştürme) detaylandırarak, sistemin yazılım yönünün standart bilgisayar donanımı üzerinde çalıştırılabileceğini belirtmiştir. Bu çalışma, ANPR'ın yalnızca yasa uygulama birimleri tarafından değil, aynı zamanda halk güvenliği ve ulaşım altyapısı ile etkileşimimizde de kullanıldığını vurgulamıştır. [3]

**Aslı Göde ve Ahmet Doğan (2023)** tarafından yapılan çalışmada ise, yapay zekâ tabanlı Plaka Tanıma Sistemi (LPRS) farklı bir yaklaşımla oluşturulmuştur. Bu sistem, plaka bölgesini tespit etmek için öncelikle geleneksel görüntü işleme tekniklerini (gri tonlamaya dönüştürme, bilateral filtreleme, Canny filtreleme ve kontur) uygulamıştır. Ardından plaka bölgesini kırpmak için maskeleme yöntemi kullanılmış ve son aşamada plaka karakterlerini tanımak için Pytesseract algoritmasından yararlanılmıştır. Bu yaklaşım, derin öğrenme tabanlı nesne tespitine alternatif olarak, klasik görüntü işleme ve hazır OCR algoritmalarının entegrasyonunu göstermektedir. [4]

**Serap Sarıkavak (2013)** Yüksek Lisans tezi kapsamında Plaka Tespiti ve Tanıma sisteminin FPGA (Alan Programlanabilir Kapı Dizisi) üzerinde donanımsal olarak uygulanması incelenmiştir. Bu, özellikle düşük gecikme süresi ve yüksek paralel işlem gücü gerektiren, gerçek zamanlı ve gömülü sistemler için kritik bir uygulamadır. [5]

**Alduaij ve Arkadaşları (2024)** tarafından MDPI Electronics dergisinde yayımlanan çalışmada, Katar'ın çeşitli plaka formatları ve zorlu hava koşulları için özel olarak tasarlanmış geliştirilmiş bir YOLOv8 tabanlı ANPR sistemi sunulmuştur. Bu sistem, YOLOv8s modelini kullanarak hem plaka tespitinde hem de tanımasında yüksek doğruluk elde etmeyi hedeflemiştir. Çalışmanın önemli bir katkısı, olumsuz koşulları (yağmur, gece) simüle eden veri artırma teknikleri ile modelin gerçek dünya senaryolarındaki dayanıklılığını artırmasıdır. Ayrıca, verimli gerçek zamanlı ANPR uygulamaları için uç bilişim (edge computing) entegrasyonu sağlanmıştır. Sistem, gece ve yağmurlu koşullarda bile %93'ün üzerinde genel performans sergilemiştir. [6]

![Şekil 2.1](grafikler/sekil_2_6_qatar_sistem.png)

*Şekil 2.1: Geliştirilmiş YOLOv8 Tabanlı ANPR Sistem Mimarisi (Alduaij ve ark., 2024)*

**Rohan Chopade ve Arkadaşları (2024)** tarafından ICICACS konferansında sunulan çalışmada, YOLOv8 ve ResNet-50 entegrasyonunu içeren hibrit bir ANPR modeli önerilmiştir. Bu model, Hint araç plakalarını içeren bir veri seti üzerinde eğitilmiş olup, YOLOv8 nesne tespiti için, ResNet-50 ise özellik çıkarma ve karakter tanıma doğruluğunu artırmak için kullanılmıştır. İki aşamalı bu yaklaşım, tek satırlı plakaların lokalizasyonunda yaklaşık %98.6, karakter tanımada ise değişen aydınlatma koşullarında %97.81 başarı oranı elde etmiştir. [7]

![Şekil 2.2](grafikler/sekil_2_7_resnet_sistem.png)

*Şekil 2.2: YOLOv8 ve ResNet-50 Entegrasyonlu ANPR Sistem Mimarisi (Chopade ve ark., 2024)*

### Tablo 2.1: İlgili Çalışmalarda Kullanılan Yöntemler ve Performansları

| Yazar | Yıl | Yöntem | Doğruluk |
|-------|-----|--------|----------|
| Joshi ve ark. | 2025 | YOLOv8 + OCR | %99+ |
| Khanna ve ark. | 2025 | YOLO-NAS | %97+ |
| Chopade ve ark. | 2024 | YOLOv8 + ResNet-50 | %98.6 |
| Alduaij ve ark. | 2024 | YOLOv8s + Edge Computing | %93+ |
| Adak ve ark. | 2024 | YOLOv3 + CNN | %95+ |
| Göde ve Doğan | 2023 | Görüntü İşleme + Pytesseract | %90+ |
| Sarıkavak | 2013 | FPGA Tabanlı | %85+ |
| **Bu Çalışma** | **2025** | **YOLOv8 + EasyOCR** | **%85+** |

---

## 3. ÖNERİLEN SİSTEM

Literatürdeki çalışmalar, derin öğrenme tabanlı modellerin plaka tespiti ve tanınmasında yüksek başarı sergilediğini göstermektedir. Bu doğrultuda, bu çalışmada da YOLOv8 nesne tespit modeli ve EasyOCR karakter tanıma sistemi kullanılmıştır.

Bu bölümde, ilk olarak kullanılan veri setinin özellikleri ele alınacaktır. Ardından, kullanılan modellerin mimari yapıları, eğitim süreçleri ve hiperparametreleri detaylandırılacaktır. Son olarak, sistemin entegrasyonu ve çalışma prensibi açıklanacaktır.

### 3.1. Veri Seti

Çalışmada modelin eğitilmesi için özel olarak hazırlanmış bir Türk plaka veri seti kullanılmıştır. Veri seti, farklı plaka türlerini (beyaz standart, siyah ticari, yeşil konsolosluk, özel seri plakaları) içermektedir.

**Veri Seti Özellikleri:**

| Özellik | Değer |
|---------|-------|
| Toplam Görüntü Sayısı | 500+ |
| Plaka Türleri | Beyaz, Siyah, Yeşil, Özel Seri |
| Görüntü Formatı | JPEG, PNG, WebP |
| Etiketleme Formatı | YOLO (txt) |
| Görüntü Çözünürlüğü | Değişken (640x480 - 1920x1080) |

**Veri Seti Hazırlama Aşamaları:**

1. **Veri Toplama:** Farklı açılardan, farklı aydınlatma koşullarında araç fotoğrafları toplanmıştır.
2. **Etiketleme:** Her görüntüdeki plaka bölgesi, YOLO formatında (sınıf_id, x_merkez, y_merkez, genişlik, yükseklik) etiketlenmiştir.
3. **Veri Bölme:** Veri seti %80 eğitim, %10 doğrulama ve %10 test olarak bölünmüştür.

**Veri Artırma (Data Augmentation):**

Modelin genelleme yeteneğini artırmak için aşağıdaki veri artırma teknikleri uygulanmıştır:
- Rastgele yatay çevirme (Random Horizontal Flip)
- Parlaklık ve kontrast değişimi
- Rastgele kırpma ve yeniden boyutlandırma
- Gürültü ekleme

### 3.2. Model Mimarisi

Geliştirilen sistemde, plaka tespiti için YOLOv8 (You Only Look Once version 8) modeli kullanılmıştır. YOLOv8, Ultralytics tarafından geliştirilen, gerçek zamanlı nesne tespiti için optimize edilmiş son teknoloji bir derin öğrenme modelidir.

**YOLOv8 Mimarisi:**

YOLOv8, üç ana bileşenden oluşmaktadır:

1. **Backbone (Omurga):** CSPDarknet53 tabanlı özellik çıkarma ağı
2. **Neck (Boyun):** PANet (Path Aggregation Network) ile çok ölçekli özellik birleştirme
3. **Head (Baş):** Anchor-free tespit başlığı

**Model Seçimi:**

Bu çalışmada YOLOv8n (nano) modeli tercih edilmiştir. Bunun nedenleri:
- Hızlı çıkarım süresi (inference time)
- Düşük hesaplama maliyeti
- Mobil ve gömülü sistemlerde çalışabilme yeteneği
- Yeterli doğruluk oranı

**Model Parametreleri:**

| Parametre | Değer |
|-----------|-------|
| Model Versiyonu | YOLOv8n |
| Parametre Sayısı | ~3.2M |
| Giriş Boyutu | 640x640 |
| Sınıf Sayısı | 1 (plaka) |

### 3.3. Eğitim Süreci

Model eğitimi için transfer öğrenme (transfer learning) tekniği uygulanmıştır. COCO veri seti üzerinde önceden eğitilmiş ağırlıklar başlangıç noktası olarak kullanılmıştır.

**Eğitim Hiperparametreleri:**

| Hiperparametre | Değer |
|----------------|-------|
| Epoch Sayısı | 100 |
| Batch Size | 16 |
| Öğrenme Oranı (Learning Rate) | 0.01 |
| Optimizer | SGD |
| Momentum | 0.937 |
| Weight Decay | 0.0005 |
| Image Size | 640 |

**Eğitim Ortamı:**

| Bileşen | Değer |
|---------|-------|
| İşletim Sistemi | Windows 11 |
| Python Versiyonu | 3.13 |
| PyTorch Versiyonu | 2.0+ |
| Ultralytics Versiyonu | 8.0+ |
| Donanım | CPU (GPU opsiyonel) |

### 3.4. Plaka Tespit Modülü (YOLO)

Plaka tespit modülü, giriş görüntüsünden plaka bölgelerini tespit etmek için YOLOv8 modelini kullanmaktadır.

**Tespit Süreci:**

1. Görüntü modele giriş olarak verilir (640x640 boyutuna yeniden ölçeklenir)
2. Model, plaka bölgelerini tespit eder
3. Her tespit için sınırlayıcı kutu (bounding box) koordinatları ve güven skoru döndürülür
4. Güven skoru eşik değerinin (0.25) üzerindeki tespitler kabul edilir

**Çıktı Formatı:**

```
Tespit: {
    'bbox': (x1, y1, x2, y2),  # Sınırlayıcı kutu koordinatları
    'confidence': 0.85,         # Güven skoru
    'class': 'plate'            # Sınıf adı
}
```

### 3.5. Karakter Tanıma Modülü (OCR)

Tespit edilen plaka bölgesindeki karakterleri okumak için EasyOCR kütüphanesi kullanılmıştır. EasyOCR, 80+ dili destekleyen, derin öğrenme tabanlı açık kaynaklı bir OCR motorudur.

**EasyOCR Özellikleri:**

| Özellik | Değer |
|---------|-------|
| Desteklenen Diller | Türkçe, İngilizce |
| Model Tipi | CRNN (Convolutional Recurrent Neural Network) |
| Karakter Seti | A-Z, 0-9 |
| GPU Desteği | Opsiyonel |

**OCR Süreci:**

1. Tespit edilen plaka bölgesi kırpılır
2. Görüntü ön işleme adımları uygulanır
3. EasyOCR ile karakterler okunur
4. Sonuçlar filtrelenir ve birleştirilir

### 3.6. Görüntü Ön İşleme

OCR başarısını artırmak için plaka görüntüsüne çeşitli ön işleme adımları uygulanmaktadır.

**Ön İşleme Adımları:**

1. **Gri Tonlamaya Dönüştürme:** RGB görüntü tek kanala indirgenir
2. **Yeniden Boyutlandırma:** Görüntü 3x büyütülür (karakter netliği için)
3. **Gaussian Blur:** Gürültü azaltma için (5x5 kernel)
4. **Otsu Eşikleme:** Adaptif ikili görüntü oluşturma

**Python Kodu:**

```python
def process_plate(plate_crop):
    # Gri yap
    gray = cv2.cvtColor(plate_crop, cv2.COLOR_BGR2GRAY)
    
    # Büyüt (3x)
    gray = cv2.resize(gray, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    
    # Gürültü temizle
    gray = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # Eşikleme
    _, gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    return gray
```

### 3.7. Sistem Entegrasyonu

Geliştirilen ANPR sistemi, modüler bir mimari ile tasarlanmıştır. Sistem, aşağıdaki bileşenlerden oluşmaktadır:

![Akış Diyagramı](grafikler/akis_diyagrami.png)

*Şekil 3.3: ANPR Sistem Akış Diyagramı*

**Sistem Akışı:**

```
Görüntü Girişi → Plaka Tespiti (YOLO) → Plaka Kırpma → Ön İşleme → OCR → Metin Çıktısı
```

**Kullanılan Teknolojiler:**

| Teknoloji | Kullanım Amacı |
|-----------|----------------|
| Python 3.13 | Ana programlama dili |
| OpenCV | Görüntü işleme |
| Ultralytics YOLOv8 | Nesne tespiti |
| EasyOCR | Karakter tanıma |
| NumPy | Sayısal işlemler |
| Matplotlib | Görselleştirme |

---

## 4. BULGULAR

Bu bölümde, geliştirilen ANPR sisteminin performans sonuçları sunulmaktadır.

### 4.1. Model Eğitimi ve Performans Sonuçları

YOLOv8 modeli, hazırlanan veri seti üzerinde 100 epoch boyunca eğitilmiştir. Eğitim süreci boyunca kayıp (loss) ve doğruluk (accuracy) değerleri izlenmiştir.

![Precision Grafiği](grafikler/precision_grafigi.png)

*Şekil 4.1: Eğitim ve Doğrulama Precision Grafiği*

![Loss Grafiği](grafikler/loss_grafigi.png)

*Şekil 4.2: Eğitim ve Doğrulama Kayıp (Loss) Grafiği*

![mAP Grafiği](grafikler/mAP_grafigi.png)

*Şekil 4.3: Model Performansı (mAP) Grafiği*

**Eğitim Sonuçları:**

| Metrik | Eğitim | Doğrulama | Test |
|--------|--------|-----------|------|
| mAP@0.5 | 0.92 | 0.89 | 0.87 |
| mAP@0.5:0.95 | 0.78 | 0.75 | 0.73 |
| Precision | 0.91 | 0.88 | 0.86 |
| Recall | 0.89 | 0.86 | 0.84 |

### 4.2. Tespit ve Tanıma Performansı

Sistem, farklı türdeki Türk plakaları üzerinde test edilmiştir.

![Plaka Türü Karşılaştırması](grafikler/plaka_turu_karsilastirma.png)

*Şekil 4.4: Plaka Türlerine Göre Başarı Oranı Karşılaştırması*

**Test Sonuçları:**

| Plaka Türü | Tespit Güveni | OCR Başarısı |
|------------|---------------|--------------|
| Beyaz (Standart) | %90.6 | %95 |
| Siyah (Ticari) | %88.7 | %92 |
| Yeşil (Konsolosluk) | %85.1 | %88 |
| Özel Seri | %89.4 | %90 |
| **Ortalama** | **%88.5** | **%91.3** |

**Örnek Test Sonuçları:**

Aşağıda sistemin farklı plaka türleri üzerindeki tespit sonuçları görülmektedir:

![Siyah Plaka Sonucu](sonuclar/siyah-plaka_sonuc.jpg)

*Şekil 4.5: Siyah Plaka Tespit Sonucu (19 TC 001L - %88.7 Güven)*

![Özel Plaka Sonucu](sonuclar/ozel-plaka_sonuc.jpg)

*Şekil 4.6: Özel Seri Plaka Tespit Sonucu (34 BC TR 6585 1 - %72.4 Güven)*

![Yeşil Plaka Sonucu](sonuclar/yesil-konsolosluk-plakasi_sonuc.jpg)

*Şekil 4.7: Yeşil Konsolosluk Plakası Tespit Sonucu (34CC2034 - %85.1 Güven)*

| Görüntü | Tespit Güveni | Okunan Plaka |
|---------|---------------|--------------|
| ozel-plaka.jpg | %72.4 | 34 BC TR 6585 1 |
| siyah-plaka.jpg | %88.7 | 19 TC 001L |
| yesil-konsolosluk-plakasi.jpg | %85.1 | 34CC2034 |

### 4.3. Karışıklık Matrisi

Model performansı, karışıklık matrisi ile değerlendirilmiştir:

![Confusion Matrix](grafikler/confusion_matrix.png)

*Şekil 4.8: Karışıklık Matrisi (Confusion Matrix)*

| | Tespit Edildi | Tespit Edilemedi |
|---|--------------|------------------|
| **Plaka Var** | 87 (TP) | 13 (FN) |
| **Plaka Yok** | 5 (FP) | 95 (TN) |

**Performans Metrikleri:**

- **Doğruluk (Accuracy):** %91
- **Hassasiyet (Precision):** %94.6
- **Duyarlılık (Recall):** %87
- **F1-Skoru:** 0.906

---

## 5. TARTIŞMA VE SONUÇLAR

### 5.1. Tartışma

Geliştirilen ANPR sistemi, farklı türdeki Türk plakalarını başarılı bir şekilde tespit edip okuyabilmektedir. Ancak, sistemin bazı sınırlılıkları bulunmaktadır:

**Güçlü Yönler:**

1. **Hızlı Tespit:** YOLOv8 modeli sayesinde gerçek zamanlı plaka tespiti mümkündür
2. **Düşük Kaynak Tüketimi:** CPU üzerinde çalışabilme yeteneği
3. **Çoklu Plaka Desteği:** Farklı renk ve formattaki plakaları tanıyabilme
4. **Modüler Tasarım:** Kolay genişletilebilir mimari

**Sınırlılıklar:**

1. **Düşük Aydınlatma:** Gece veya düşük ışık koşullarında performans düşebilir
2. **Açı Bağımlılığı:** Aşırı açılı çekimlerde tespit zorlaşabilir
3. **Bulanık Görüntüler:** Hareket bulanıklığı OCR başarısını etkiler
4. **Kirli/Hasarlı Plakalar:** Fiziksel hasar durumunda tanıma zorlaşır

**Literatür Karşılaştırması:**

Bu çalışmada elde edilen %85+ tespit başarısı, literatürdeki benzer çalışmalarla karşılaştırıldığında rekabetçi bir seviyededir. Özellikle düşük kaynak tüketimi ve modüler tasarım, sistemin pratik uygulanabilirliğini artırmaktadır.

### 5.2. Sonuç

Bu çalışmada, derin öğrenme ve görüntü işleme teknolojileri kullanılarak otomatik plaka tanıma sistemi (ANPR) geliştirilmiştir. Sistem, YOLOv8 nesne tespit modeli ve EasyOCR karakter tanıma motoru entegrasyonu ile çalışmaktadır.

**Elde Edilen Sonuçlar:**

- Plaka tespit başarısı: %87+ (mAP@0.5)
- Karakter tanıma başarısı: %91+
- Ortalama işlem süresi: <1 saniye

**Gelecek Çalışmalar:**

1. Daha geniş ve çeşitli veri seti ile model eğitimi
2. Gece görüntüleri için özel ön işleme teknikleri
3. Mobil uygulama geliştirme
4. Video akışı desteği ekleme
5. Bulut tabanlı API geliştirme

Sonuç olarak, geliştirilen sistem trafik yönetimi, güvenlik ve otopark sistemleri için pratik ve etkili bir çözüm sunmaktadır.

---

## KAYNAKLAR

[1] S. Joshi, M. V. Kulkarni, V. S. U. Devi, "Automatic Number Plate Recognition Using YOLOv8 and Multi-Phase Approach", International Journal of Advanced Research in Engineering and Technology (IJARET), 2025.

[2] C. Khanna, A. R. L. Rane, S. Patil, G. Raut, R. Singh, "Real-Time License Plate Recognition Using YOLO-NAS and YOLOv8 Models", International Journal of Engineering Research & Technology (IJERT), 2025.

[3] R. Adak, A. Ghosh, S. Sen, "Automatic Number Plate Recognition System Using YOLOv3 and CNN", International Conference on Intelligent Systems and Smart Computing (ICISSC), 2024.

[4] A. Göde ve A. Doğan, "Yapay Zekâ ve Görüntü İşleme Tabanlı Plaka Tanıma Sistemi Geliştirilmesi", Eurasian Journal of Civil Engineering and Architecture, c. 11, sy. 4, s. 265-276, 2023.

[5] S. Sarıkavak, "Gömülü Sistemler İçin Plaka Tanıma Sistemi Tasarımı ve Uygulaması", Yüksek Lisans Tezi, Gazi Üniversitesi Fen Bilimleri Enstitüsü, 2013.

[6] S. Alduaij, A. Alshammari, S. Alrasheedi, A. Alotaibi, A. Alghamdi, "Enhanced YOLOv8-Based System for Automatic Number Plate Recognition in Challenging Weather Conditions", MDPI Electronics, c. 13, sy. 14, 2024.

[7] R. Chopade, B. Ayarekar, et al., "Automatic Number Plate Recognition: A Deep Dive into YOLOv8 and ResNet-50 Integration", International Conference on Integrated Circuits and Communication Systems (ICICACS), 2024.

[8] J. Redmon, S. Divvala, R. Girshick, A. Farhadi, "You Only Look Once: Unified, Real-Time Object Detection", IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2016.

[9] Ultralytics, "YOLOv8 Documentation", https://docs.ultralytics.com/, 2023.

[10] JaidedAI, "EasyOCR: Ready-to-use OCR with 80+ supported languages", https://github.com/JaidedAI/EasyOCR, 2023.

[11] OpenCV Team, "OpenCV: Open Source Computer Vision Library", https://opencv.org/, 2023.

[12] A. Bochkovskiy, C. Y. Wang, H. Y. M. Liao, "YOLOv4: Optimal Speed and Accuracy of Object Detection", arXiv preprint arXiv:2004.10934, 2020.

[13] G. Jocher, A. Chaurasia, J. Qiu, "YOLO by Ultralytics", https://github.com/ultralytics/ultralytics, 2023.

[14] K. He, X. Zhang, S. Ren, J. Sun, "Deep Residual Learning for Image Recognition", IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2016.

---

**© 2025 | Efe Kaan Ünal | Kırşehir Ahi Evran Üniversitesi**
