

# endeks formülü = kilo(kg) / boy^2(m^2)
# zayıf = 18,5 altı
# normal(sağlıklı) = 18,5 - 24,9
# fazla kilolu = 25,0 - 29,9
# obez(1.derece) = 30,0 - 34,9
# aşırı obez(2.derece/3.derece) = 35,0
# ideal kilo --> 18.5.boy^2 < k < 24.9.boy^2


import streamlit as st 

st.set_page_config(page_title="boy-kilo endeksi (VKİ)",page_icon="⚖️",layout="centered")
st.title("Boy-Kilo endeksi")

boy_cm = st.number_input("Boyunuz (cm): ",min_value=0.0)
kilo = st.number_input("Kilonuz (kg): ",min_value=0.0)

boy = boy_cm / 100

if st.button("Hesapla"):

    if boy == 0 or boy == 0.0:
        st.error("Lütfen boyunuzu 0 dan farklı değer giriniz.")

    else :
        endeks = kilo / (boy*boy)
        ideal_kilo_düşük = boy*boy*18.5 
        ideal_kilo_büyük = boy*boy*24.9 


        if endeks < 18.5:
            st.error(f"Zayıfsınız sağlığınız için kilo alınız - endeks: {endeks:.2f}")


        elif  endeks < 25:
            st.success(f"Olması gereken kilodasınız - endeks: {endeks:.2f}")


        elif endeks < 30:
            st.error(f"Olması gerekenden fazla kilodasınız - endeks: {endeks:.2f}")


        elif endeks < 35:
            st.error(f"1.derece de obezsiniz - endeks: {endeks:.2f}")


        else:
            st.error(f"Ağır obezite hastasısınız - endeks: {endeks:.2f}")

        st.info(f"ideal kilo aralığınız: {ideal_kilo_düşük:.2f} - {ideal_kilo_büyük:.2f}")

