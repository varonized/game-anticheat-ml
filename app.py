import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="FPS Anti-Cheat Detector", page_icon="🎯")
st.title("🎯 Sistem Deteksi Cheater / Aimbot FPS")
st.write("Masukkan statistik pertandingan pemain untuk mendeteksi indikasi penggunaan cheat.")

# Load model
model = joblib.load("models/anticheat_rf.joblib")

col1, col2 = st.columns(2)
with col1:
    headshot_ratio = st.slider("Headshot Ratio", 0.0, 1.0, 0.25, 0.01)
    kd_ratio = st.number_input("Kill/Death (K/D) Ratio", 0.0, 20.0, 1.4, 0.1)
    accuracy = st.slider("Akurasi Tembakan", 0.0, 1.0, 0.30, 0.01)

with col2:
    avg_kill_distance = st.number_input("Rata-rata Jarak Kill (meter)", 1.0, 500.0, 45.0, 1.0)
    kills_per_match = st.number_input("Rata-rata Kill per Match", 0.0, 40.0, 3.0, 0.5)
    win_rate = st.slider("Win Rate", 0.0, 1.0, 0.12, 0.01)

if st.button("Analisis Pemain", type="primary"):
    input_data = pd.DataFrame([{
        "headshot_ratio": headshot_ratio,
        "kd_ratio": kd_ratio,
        "accuracy": accuracy,
        "avg_kill_distance": avg_kill_distance,
        "kills_per_match": kills_per_match,
        "win_rate": win_rate,
    }])

    pred = model.predict(input_data)[0]
    prob = model.predict_proba(input_data)[0][1]

    st.divider()
    if pred == 1:
        st.error(f"🚨 **TERINDIKASI CHEATER** (Probabilitas Cheat: {prob:.1%})")
    else:
        st.success(f"✅ **PEMAIN NORMAL** (Probabilitas Cheat: {prob:.1%})")
