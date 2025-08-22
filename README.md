# Excel Veri Yönetimi Uygulaması

Bu uygulama, servis ve devreye alma işlemleri için veri yönetimi ve raporlama sağlar.

## Özellikler

- **SERVİS** ve **DEVREYE ALMA** işlemleri için veri girişi
- **Mevcut Durum / Actual Status**: Cihaz bilgileri girişi
- **Saha Şartları / Site Conditions**: Saha şartları seçimi ve özelleştirme
- **Yapılan İşlemler / Work Carried Out**: 
  - Rectifier Bloğu ve Motor Modül Bloğu seçimi
  - U/V/W IGBT, U/V/W Thyristör, U/V/W Diyot komponent seçimi
  - Detaylı açıklamalar
- **Sonuç / Conclusion**: İşlem sonucu bilgisi
- **Genel PDF Raporu**: Tüm girilen verileri tek bir PDF'te toplama

## Kurulum

1. Repoyu klonlayın:
```bash
git clone https://github.com/arharovkaragin/SExcel.git
cd SExcel
```

2. Sanal ortam oluşturun ve bağımlılıkları yükleyin:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows için
source .venv/bin/activate  # Linux/Mac için
pip install -r requirements.txt
```

3. Uygulamayı çalıştırın:
```bash
streamlit run app_basit.py
```

## Kullanım

1. Ana ekrandan SERVİS veya DEVREYE ALMA işlemi seçin
2. Alt başlıkları tıklayarak ilgili formlara ulaşın
3. Her sayfada verileri doldurduktan sonra "Bilgileri Kaydet" butonuna basın
4. Tüm verileri girdikten sonra, ana başlık yanındaki "Raporu PDF olarak İndir" butonuna tıklayarak genel rapor oluşturun
