import streamlit as st
import requests
import time

# Senin Firebase linkin
FIREBASE_URL = "https://safehomepro-dc2d5-default-rtdb.firebaseio.com/durum.json"

st.set_page_config(page_title="SafeHome Global", page_icon="🛡️")
st.title("🛡️ SafeHome Pro: Global İzleme Paneli")

# İnternet üzerinden veriyi çekme fonksiyonu
def veri_getir():
    try:
        r = requests.get(FIREBASE_URL)
        return r.json()
    except:
        return None

placeholder = st.empty()

while True:
    veri = veri_getir()
    with placeholder.container():
        if veri:
            col1, col2 = st.columns(2)
            col1.metric("Mesafe", f"{veri['mesafe']} cm")
            col2.metric("Hareket", "Var" if veri['hareket'] == 1 else "Yok")
            
            if veri['mesafe'] < 18:
                st.error("🚨 KRİTİK: DÜŞME ALGILANDI!")
            else:
                st.success("✅ Durum: Güvenli")
            st.info(f"Son Güncelleme: {veri['saat']}")
        else:
            st.warning("📡 Bulut bağlantısı bekleniyor... (Arduino takılı değil)")
    
    time.sleep(2)