# 🎯 Sistem Deteksi Cheater / Aimbot Game FPS Berbasis Machine Learning

Proyek UAS Mata Kuliah Kecerdasan Buatan — **Kelompok 9** (Penerapan AI dalam Industri Game).
Mengadaptasi konsep sistem *anti-cheat* pada game kompetitif (*Optical Flow / Player Telemetry*) untuk mendeteksi perilaku tidak wajar (*aimbot* / *wallhack*) berdasarkan statistik pertandingan pemain.

## 👥 Anggota Kelompok & Kontribusi
- **Alvaro Tristan Gibran** (`21108052610011`) — Arsitektur Repo, Model Training (`RandomForest`), & Aplikasi Demo (`app.py`)
- **Anissa Kusuma N.** (`21108052610014`) — Data Preparation & Cleaning (`data/cleaned_data.csv`)
- **Athifa Dinnah H.** (`21108052610018`) — Exploratory Data Analysis & Visualisasi (`assets/`)
- **Callysta Adira** (`21108052610028`) — Dokumentasi Proyek & Laporan (`README.md`)

## 📊 Fitur Dataset
Dataset berisi 1.000 catatan telemetri statistik pemain FPS dengan 6 fitur utama:
- `headshot_ratio`: Rasio *kill* yang mengenai kepala (`0.0` - `1.0`)
- `kd_ratio`: Perbandingan jumlah *Kill* terhadap *Death*
- `accuracy`: Persentase akurasi tembakan (`0.0` - `1.0`)
- `avg_kill_distance`: Rata-rata jarak tembakan mematikan (meter)
- `kills_per_match`: Rata-rata jumlah *kill* per pertandingan
- `win_rate`: Persentase kemenangan pertandingan (`0.0` - `1.0`)
- **Target (`is_cheater`)**: `0` = Pemain Normal, `1` = Terindikasi Cheater

## 📈 Hasil Eksplorasi Data (EDA)
![Perbandingan Headshot Ratio](assets/eda_headshot_ratio.png)
![Sebaran KD Ratio vs Akurasi](assets/eda_kd_vs_accuracy.png)

## ⚙️ Cara Menjalankan Model (Demo Interaktif)
1. Clone atau unduh repositori ini:
   ```bash
   git clone <URL_REPOSITORI_KALIAN>
   cd <NAMA_FOLDER_REPO>
