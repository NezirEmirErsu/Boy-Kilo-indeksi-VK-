# ⚖️ Vücut Kitle Endeksi (VKİ) Hesaplayıcı

Boy ve kilo bilgilerinizi girerek saniyeler içinde **Vücut Kitle Endeksinizi (BMI)** ve **ideal kilo aralığınızı** hesaplayan sade, hızlı bir web uygulaması.

> **Canlı Demo:** [https://boy-kilo-endeksi.streamlit.app/]

---

## ✨ Neler Yapıyor?

- **Otomatik Birim Dönüşümü:** Boyunuzu alışık olduğunuz gibi santimetre (`cm`) cinsinden girersiniz, arka planda metreye çevirip hesaplar.
- **Ondalıklı Giriş Desteği:** Boy ve kilonuzu `min_value=0.0` sayesinde küsuratlı (`58.5` kg gibi) girebilirsiniz.
- **İdeal Kilo Aralığı:** Boyunuza göre olmanız gereken sağlıklı kilo aralığını otomatik hesaplayıp bilgi kutusunda (`st.info`) gösterir.
- **Akıllı Hata Kontrolü:** Negatif değerleri ve sıfıra bölünme hatalarını engeller.
- **Net ve Anlaşılır Sonuç:** Endeks değerinizi virgülden sonra 2 basamakla (`.2f`) yuvarlar ve renkli durum mesajlarıyla (Yeşil / Kırmızı) hangi aralıkta olduğunuzu söyler.

---

## 🧮 Nasıl Hesaplanıyor?

Uygulama standart VKİ ve ideal kilo formüllerini kullanır:

$$\text{VKİ} = \frac{\text{Kilo (kg)}}{\text{Boy (m)}^2}$$

$$\text{İdeal Kilo Aralığı} = 18.5 \times \text{Boy (m)}^2 \quad \text{ile} \quad 24.9 \times \text{Boy (m)}^2$$

| Endeks Aralığı | Durum |
| :--- | :--- |
| `< 18.5` | Zayıf |
| `18.5 - 24.9` | Normal (Sağlıklı) |
| `25.0 - 29.9` | Fazla Kilolu |
| `30.0 - 34.9` | 1. Derece Obezite |
| `35.0+` | Ağır Obezite |

---

## 🛠️ Kullanılan Teknolojiler

- **Python 3**
- **Streamlit** (Web arayüzü ve hızlı deployment)

---

## 🚀 Bilgisayarında Çalıştır

```bash
# Repoyu klonla
git clone [https://github.com/NezirEmirErsu/](https://github.com/NezirEmirErsu/)<repo-adin>.git

# Klasöre gir
cd <repo-adin>

# Gerekli kütüphaneyi kur
pip install -r requirements.txt

# Uygulamayı başlat
streamlit run app.py
