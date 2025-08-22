import streamlit as st
import io
from fpdf import FPDF
import base64

# PDF oluşturma fonksiyonu
def create_pdf(cihaz_bilgileri, servis_secenegi):
    class PDF(FPDF):
        # Türkçe karakter sorununu aşmak için override
        def footer(self):
            pass
    
    pdf = PDF()
    pdf.add_page()
    
    # PDF başlığı ve stil ayarları
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Excel Veri Yonetim Uygulamasi", ln=True, align="C")
    pdf.ln(5)
    
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, f"Servis Islemi: {servis_secenegi}", ln=True)
    pdf.ln(5)
    
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 10, "Asagida bilgileri bulunan cihaza/cihazlara servis verilmistir.", ln=True)
    pdf.ln(10)

# Saha şartları için PDF oluşturma fonksiyonu
def create_pdf_saha_sartlari(saha_sartlari, servis_secenegi):
    class PDF(FPDF):
        # Türkçe karakter sorununu aşmak için override
        def footer(self):
            pass
    
    pdf = PDF()
    pdf.add_page()
    
    # PDF başlığı ve stil ayarları
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Excel Veri Yonetim Uygulamasi", ln=True, align="C")
    pdf.ln(5)
    
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, f"Servis Islemi: {servis_secenegi}", ln=True)
    pdf.ln(5)
    
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 10, "Saha Sartlari Raporu", ln=True)
    pdf.ln(10)
    
    # Saha şartları listesi
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 10, "Secilen Saha Sartlari:", ln=True)
    pdf.ln(5)
    
    pdf.set_font("Arial", "", 12)
    for idx, sart in enumerate(saha_sartlari):
        # Türkçe karakterleri ASCII'ye dönüştür
        sart_ascii = sart
        sart_ascii = sart_ascii.replace("ş", "s").replace("ç", "c").replace("ğ", "g")
        sart_ascii = sart_ascii.replace("ü", "u").replace("ö", "o").replace("ı", "i")
        sart_ascii = sart_ascii.replace("İ", "I").replace("Ş", "S").replace("Ç", "C")
        sart_ascii = sart_ascii.replace("Ğ", "G").replace("Ü", "U").replace("Ö", "O")
        
        pdf.cell(10, 8, f"{idx+1}.", 0)
        pdf.multi_cell(0, 8, sart_ascii)
        pdf.ln(2)
    
    # PDF'i byte olarak döndür
    return pdf.output(dest="S").encode("latin-1")
    
    # Cihaz bilgileri
    for idx, cihaz in enumerate(cihaz_bilgileri):
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, f"Cihaz {idx+1}:", ln=True)
        pdf.ln(2)
        
        pdf.set_font("Arial", "", 12)
        pdf.cell(60, 8, "DRV kodu:", 0)
        pdf.cell(0, 8, cihaz.get("drv_kod", ""), ln=True)
        
        pdf.cell(60, 8, "Cihaz MLFB:", 0)
        pdf.cell(0, 8, cihaz.get("mlfb", ""), ln=True)
        
        pdf.cell(60, 8, "Seri No:", 0)
        pdf.cell(0, 8, cihaz.get("seri_no", ""), ln=True)
        
        pdf.cell(60, 8, "Uygulama:", 0)
        pdf.cell(0, 8, cihaz.get("uygulama", ""), ln=True)
        
        pdf.cell(60, 8, "Hata Kodu/Mesaji:", 0)
        pdf.cell(0, 8, cihaz.get("hata_kodu", ""), ln=True)
        
        pdf.ln(5)
    
    # PDF'i byte olarak döndür
    return pdf.output(dest="S").encode("latin-1")

# PDF indirme butonu için bir fonksiyon
def get_pdf_download_link(pdf_bytes, filename="servis_raporu.pdf"):
    b64 = base64.b64encode(pdf_bytes).decode()
    href = f'<a href="data:application/pdf;base64,{b64}" download="{filename}">PDF Raporunu İndir</a>'
    return href

# Genel rapor PDF oluşturma fonksiyonu
def create_genel_rapor_pdf():
    class PDF(FPDF):
        # Türkçe karakter sorununu aşmak için override
        def footer(self):
            pass
    
    pdf = PDF()
    pdf.add_page()
    
    # PDF başlığı ve stil ayarları
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Excel Veri Yonetim Uygulamasi - Genel Rapor", ln=True, align="C")
    pdf.ln(10)
    
    # Seçilen işlem türünü ekle
    pdf.set_font("Arial", "B", 14)
    secim_ascii = st.session_state.get("secim", "SERVIS").replace("İ", "I").replace("Ş", "S")
    pdf.cell(0, 10, f"Islem Turu: {secim_ascii}", ln=True)
    pdf.ln(10)
    
    # Mevcut Durum verilerini ekle
    if "cihazlar" in st.session_state and st.session_state.cihazlar:
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, "Mevcut Durum / Cihaz Bilgileri:", ln=True)
        pdf.ln(5)
        
        for idx, cihaz in enumerate(st.session_state.cihazlar):
            pdf.set_font("Arial", "B", 12)
            pdf.cell(0, 10, f"Cihaz {idx+1}:", ln=True)
            
            pdf.set_font("Arial", "", 12)
            for key, value in cihaz.items():
                # Türkçe karakterleri ASCII'ye dönüştür
                key_ascii = key.replace("ş", "s").replace("ç", "c").replace("ğ", "g")
                key_ascii = key_ascii.replace("ü", "u").replace("ö", "o").replace("ı", "i")
                key_ascii = key_ascii.replace("İ", "I").replace("Ş", "S").replace("Ç", "C")
                key_ascii = key_ascii.replace("Ğ", "G").replace("Ü", "U").replace("Ö", "O")
                
                value_ascii = value.replace("ş", "s").replace("ç", "c").replace("ğ", "g")
                value_ascii = value_ascii.replace("ü", "u").replace("ö", "o").replace("ı", "i")
                value_ascii = value_ascii.replace("İ", "I").replace("Ş", "S").replace("Ç", "C")
                value_ascii = value_ascii.replace("Ğ", "G").replace("Ü", "U").replace("Ö", "O")
                
                pdf.cell(60, 8, f"{key_ascii}:", 0)
                pdf.cell(0, 8, value_ascii, ln=True)
            
            pdf.ln(5)
    
    # Saha Şartları verilerini ekle
    if "secili_saha_sartlari" in st.session_state and st.session_state.secili_saha_sartlari:
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, "Saha Sartlari:", ln=True)
        pdf.ln(5)
        
        pdf.set_font("Arial", "", 12)
        for idx, sart in enumerate(st.session_state.secili_saha_sartlari):
            # Türkçe karakterleri ASCII'ye dönüştür
            sart_ascii = sart.replace("ş", "s").replace("ç", "c").replace("ğ", "g")
            sart_ascii = sart_ascii.replace("ü", "u").replace("ö", "o").replace("ı", "i")
            sart_ascii = sart_ascii.replace("İ", "I").replace("Ş", "S").replace("Ç", "C")
            sart_ascii = sart_ascii.replace("Ğ", "G").replace("Ü", "U").replace("Ö", "O")
            
            pdf.cell(10, 8, f"{idx+1}.", 0)
            pdf.multi_cell(0, 8, sart_ascii)
        
        # Eğer diğer seçeneği doldurulduysa ekle
        if "diger_saha_sarti" in st.session_state and st.session_state.diger_saha_sarti:
            diger_ascii = st.session_state.diger_saha_sarti.replace("ş", "s").replace("ç", "c").replace("ğ", "g")
            diger_ascii = diger_ascii.replace("ü", "u").replace("ö", "o").replace("ı", "i")
            diger_ascii = diger_ascii.replace("İ", "I").replace("Ş", "S").replace("Ç", "C")
            diger_ascii = diger_ascii.replace("Ğ", "G").replace("Ü", "U").replace("Ö", "O")
            
            pdf.cell(10, 8, f"{len(st.session_state.secili_saha_sartlari)+1}.", 0)
            pdf.multi_cell(0, 8, f"Diger: {diger_ascii}")
        
        pdf.ln(5)
        
    # Yapılan İşlemler bölümünü ekle
    if ("secili_blok" in st.session_state and st.session_state.secili_blok) or \
       ("yapilan_islemler" in st.session_state and st.session_state.yapilan_islemler):
        
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, "Yapilan Islemler:", ln=True)
        pdf.ln(5)
        
        # Seçilen bloğu ekle
        if "secili_blok" in st.session_state and st.session_state.secili_blok:
            pdf.set_font("Arial", "B", 12)
            blok_ascii = st.session_state.secili_blok.replace("ğ", "g").replace("ü", "u")
            pdf.cell(0, 8, f"Secilen Blok: {blok_ascii}", ln=True)
            pdf.ln(3)
            
            # Seçilen komponentleri ekle
            if "secili_komponentler" in st.session_state and st.session_state.secili_komponentler:
                pdf.set_font("Arial", "B", 12)
                pdf.cell(0, 8, "Secilen Komponentler:", ln=True)
                
                pdf.set_font("Arial", "", 12)
                for idx, komponent in enumerate(st.session_state.secili_komponentler):
                    komponent_ascii = komponent.replace("ö", "o").replace("ü", "u")
                    pdf.cell(10, 8, f"{idx+1}.", 0)
                    pdf.cell(0, 8, komponent_ascii, ln=True)
                
                pdf.ln(5)
        
        # Ek açıklamaları ekle
        if "yapilan_islemler" in st.session_state and st.session_state.yapilan_islemler:
            pdf.set_font("Arial", "B", 12)
            pdf.cell(0, 8, "Ek Aciklamalar:", ln=True)
            
            pdf.set_font("Arial", "", 12)
            islemler_ascii = st.session_state.yapilan_islemler.replace("ş", "s").replace("ç", "c").replace("ğ", "g")
            islemler_ascii = islemler_ascii.replace("ü", "u").replace("ö", "o").replace("ı", "i")
            islemler_ascii = islemler_ascii.replace("İ", "I").replace("Ş", "S").replace("Ç", "C")
            islemler_ascii = islemler_ascii.replace("Ğ", "G").replace("Ü", "U").replace("Ö", "O")
            
            pdf.multi_cell(0, 8, islemler_ascii)
            pdf.ln(5)
    
    # Sonuç bölümünü ekle
    if "sonuc" in st.session_state and st.session_state.sonuc:
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, "Sonuc:", ln=True)
        pdf.ln(5)
        
        pdf.set_font("Arial", "", 12)
        sonuc_ascii = st.session_state.sonuc.replace("ş", "s").replace("ç", "c").replace("ğ", "g")
        sonuc_ascii = sonuc_ascii.replace("ü", "u").replace("ö", "o").replace("ı", "i")
        sonuc_ascii = sonuc_ascii.replace("İ", "I").replace("Ş", "S").replace("Ç", "C")
        sonuc_ascii = sonuc_ascii.replace("Ğ", "G").replace("Ü", "U").replace("Ö", "O")
        
        pdf.multi_cell(0, 8, sonuc_ascii)
        pdf.ln(5)
    
    # PDF'i byte olarak döndür
    return pdf.output(dest="S").encode("latin-1")

# Sayfanın temel yapılandırması
st.set_page_config(
    page_title="Excel Veri Yönetimi",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"  # Kenar çubuğunu gizle
)

# Ana başlık ve PDF raporu oluştur butonu yan yana
col1, col2 = st.columns([3, 1])
with col1:
    st.title("Excel Veri Yönetimi Uygulaması")
with col2:
    if st.button("📄 Raporu PDF olarak İndir", key="genel_pdf_button"):
        try:
            # Genel rapor oluştur
            pdf_bytes = create_genel_rapor_pdf()
            st.success("Genel rapor başarıyla oluşturuldu!")
            
            # PDF'i indirme bağlantısı
            st.markdown(get_pdf_download_link(pdf_bytes, "genel_rapor.pdf"), unsafe_allow_html=True)
        except Exception as e:
            st.error(f"PDF oluşturulurken hata oluştu: {str(e)}")

# İşlev seçimi - SERVİS veya DEVREYE ALMA (ana ekranda, dropdown olarak)
secim = st.selectbox(
    "Yapmak istediğiniz işlemi seçin:",
    ["SERVİS", "DEVREYE ALMA"],
    index=0  # Varsayılan olarak SERVİS seçili
)

# Seçime göre sayfa içeriğini değiştir
if secim == "SERVİS":
    st.header("SERVİS İşlemleri")
    
    # Servis alt seçenekleri
    servis_secenegi = st.selectbox(
        "Lütfen bir başlık seçin:",
        ["Mevcut Durum / Actual Status", 
         "Saha Şartları / Site Conditions", 
         "Yapılan İşlemler / Work Carried Out", 
         "Sonuç / Conclusion"],
        index=0
    )
    
    # Seçilen alt başlığa göre içerik göster
    if servis_secenegi == "Mevcut Durum / Actual Status":
        st.subheader("Mevcut Durum / Actual Status")
        
        # Başlık metni
        st.markdown("### Aşağıda bilgileri bulunan cihaza/cihazlara servis verilmiştir.")
        
        # Session state kontrolü
        if "cihaz_sayisi" not in st.session_state:
            st.session_state.cihaz_sayisi = 1
            
        if "cihazlar" not in st.session_state:
            st.session_state.cihazlar = []
            
        if "secim" not in st.session_state:
            st.session_state.secim = secim
        else:
            st.session_state.secim = secim
        
        # Her bir cihaz için form
        for i in range(st.session_state.cihaz_sayisi):
            with st.container():
                st.markdown(f"#### Cihaz {i+1}")
                col1, col2 = st.columns(2)
                
                with col1:
                    st.text_input("DRV kodu:", key=f"drv_kod_{i}")
                    st.text_input("Cihaz MLFB:", key=f"mlfb_{i}")
                    st.text_input("Seri No:", key=f"seri_no_{i}")
                
                with col2:
                    st.text_input("Uygulama:", key=f"uygulama_{i}")
                    st.text_input("Hata Kodu/Mesajı:", key=f"hata_kodu_{i}")
                
                st.markdown("---")
        
        # Butonları yan yana düzenleme
        col1, col2 = st.columns([1, 1])
        
        # Cihaz ekle butonu
        with col1:
            if st.button("➕ Cihaz Ekle"):
                st.session_state.cihaz_sayisi += 1
                st.rerun()  # Sayfayı yeniden yükle
        
        # Kaydet butonu
        with col2:
            if st.button("� Bilgileri Kaydet"):
                # Cihaz bilgilerini topla
                cihaz_bilgileri = []
                for i in range(st.session_state.cihaz_sayisi):
                    cihaz = {
                        "drv_kod": st.session_state.get(f"drv_kod_{i}", ""),
                        "mlfb": st.session_state.get(f"mlfb_{i}", ""),
                        "seri_no": st.session_state.get(f"seri_no_{i}", ""),
                        "uygulama": st.session_state.get(f"uygulama_{i}", ""),
                        "hata_kodu": st.session_state.get(f"hata_kodu_{i}", "")
                    }
                    cihaz_bilgileri.append(cihaz)
                
                # Session state'e kaydet
                st.session_state.cihazlar = cihaz_bilgileri
                st.success("Cihaz bilgileri başarıyla kaydedildi!")
        
    elif servis_secenegi == "Saha Şartları / Site Conditions":
        st.subheader("Saha Şartları / Site Conditions")
        
        # Session state kontrolü
        if "secili_saha_sartlari" not in st.session_state:
            st.session_state.secili_saha_sartlari = []
        
        if "diger_saha_sarti" not in st.session_state:
            st.session_state.diger_saha_sarti = ""
        
        st.write("Lütfen uygun saha şartlarını seçiniz:")
        
        # Saha şartları seçenekleri
        saha_sartlari_secenekleri = [
            "Saha şartları isg açısından çalışmaya uygundur.",
            "Saha şartları isg açısından çalışmaya uygun değildir.",
            "KKD ve EKED uygulanarak çalışmalar başlamıştır.",
            "Sürücünün çalışma ortamı sürücü çalışma şartları kurallarına uymamaktadır."
        ]
        
        # Her seçenek için checkbox
        for secenek in saha_sartlari_secenekleri:
            if st.checkbox(secenek, key=f"saha_{secenek}", value=secenek in st.session_state.secili_saha_sartlari):
                if secenek not in st.session_state.secili_saha_sartlari:
                    st.session_state.secili_saha_sartlari.append(secenek)
            else:
                if secenek in st.session_state.secili_saha_sartlari:
                    st.session_state.secili_saha_sartlari.remove(secenek)
        
        # Diğer seçeneği
        if st.checkbox("Diğer (elle giriş)", key="saha_diger_checkbox"):
            diger_saha_sarti = st.text_area(
                "Lütfen diğer saha şartını belirtiniz:",
                value=st.session_state.diger_saha_sarti,
                key="saha_diger_text"
            )
            st.session_state.diger_saha_sarti = diger_saha_sarti
        else:
            st.session_state.diger_saha_sarti = ""
        
        # Bilgileri kaydet butonu
        if st.button("� Bilgileri Kaydet", key="saha_kaydet_button"):
            secili_sartlar = st.session_state.secili_saha_sartlari.copy()
            
            # Eğer diğer seçeneği doldurulduysa ekle
            if st.session_state.diger_saha_sarti:
                if f"Diğer: {st.session_state.diger_saha_sarti}" not in secili_sartlar:
                    secili_sartlar.append(f"Diğer: {st.session_state.diger_saha_sarti}")
            
            if not secili_sartlar:
                st.warning("Kaydetmek için en az bir saha şartı seçmelisiniz!")
            else:
                # Session state'e kaydet
                st.session_state.secili_saha_sartlari = secili_sartlar
                st.success("Saha şartları bilgileri başarıyla kaydedildi!")
        
    elif servis_secenegi == "Yapılan İşlemler / Work Carried Out":
        st.subheader("Yapılan İşlemler / Work Carried Out")
        
        # Session state kontrolü
        if "yapilan_islemler" not in st.session_state:
            st.session_state.yapilan_islemler = ""
            
        if "secili_blok" not in st.session_state:
            st.session_state.secili_blok = ""
            
        if "secili_komponentler" not in st.session_state:
            st.session_state.secili_komponentler = []
        
        # Blok seçimi
        secili_blok = st.selectbox(
            "Lütfen blok seçiniz:",
            ["", "Rectifier Bloğu", "Motor Modül Bloğu"],
            index=0,
            key="blok_secim"
        )
        
        # Seçilen bloğu session state'e kaydet
        if secili_blok != st.session_state.secili_blok:
            st.session_state.secili_blok = secili_blok
            st.session_state.secili_komponentler = []  # Blok değiştiğinde komponent seçimlerini sıfırla
            
        # Blok seçildiyse komponent seçimi göster
        if secili_blok:
            st.subheader(f"Seçilen Blok: {secili_blok}")
            
            # Komponent seçenekleri
            komponent_secenekleri = [
                "U/V/W IGBT",
                "U/V/W Thyristör",
                "U/V/W Diyot"
            ]
            
            st.write("Lütfen yapılan işlemle ilgili komponent seçiniz:")
            
            # Her seçenek için checkbox
            for komponent in komponent_secenekleri:
                if st.checkbox(komponent, key=f"komponent_{komponent}", 
                              value=komponent in st.session_state.secili_komponentler):
                    if komponent not in st.session_state.secili_komponentler:
                        st.session_state.secili_komponentler.append(komponent)
                else:
                    if komponent in st.session_state.secili_komponentler:
                        st.session_state.secili_komponentler.remove(komponent)
        
        # Yapılan işlemleri giriş alanı
        st.write("Ek açıklamalar:")
        yapilan_islemler = st.text_area(
            "Lütfen yapılan işlemlerle ilgili ek açıklamaları giriniz:",
            value=st.session_state.yapilan_islemler,
            height=150,
            key="yapilan_islemler_text"
        )
        
        # Kaydet butonu
        if st.button("💾 Bilgileri Kaydet", key="islemler_kaydet_button"):
            if not secili_blok:
                st.warning("Lütfen bir blok seçiniz!")
            elif not st.session_state.secili_komponentler:
                st.warning("Lütfen en az bir komponent seçiniz!")
            else:
                # Tüm bilgileri session state'e kaydet
                st.session_state.yapilan_islemler = yapilan_islemler
                st.success("Yapılan işlemler bilgileri başarıyla kaydedildi!")
        
    elif servis_secenegi == "Sonuç / Conclusion":
        st.subheader("Sonuç / Conclusion")
        
        # Session state kontrolü
        if "sonuc" not in st.session_state:
            st.session_state.sonuc = ""
            
        # Sonuç giriş alanı
        sonuc = st.text_area(
            "Lütfen servis işlemi sonucunu giriniz:",
            value=st.session_state.sonuc,
            height=150,
            key="sonuc_text"
        )
        
        # Kaydet butonu
        if st.button("💾 Bilgileri Kaydet", key="sonuc_kaydet_button"):
            if not sonuc.strip():
                st.warning("Kaydetmek için sonuç bilgisi girmelisiniz!")
            else:
                st.session_state.sonuc = sonuc
                st.success("Sonuç bilgileri başarıyla kaydedildi!")
    
elif secim == "DEVREYE ALMA":
    st.header("DEVREYE ALMA İşlemleri")
    st.subheader("Bu bölümde devreye alma işlemlerini gerçekleştirebilirsiniz.")
    
    # Devreye alma için içerik
    st.write("Devreye alma formu burada yer alacak.")
