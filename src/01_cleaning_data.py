import pandas as pd

# 1. Load dataset mentah
raw_path = "data/raw_players.csv"
df = pd.read_csv(raw_path)
print(f"Jumlah data awal: {len(df)} baris")
print("Jumlah missing value per kolom sebelum cleaning:")
print(df.isnull().sum())

# 2. Hapus baris yang memiliki missing value dan data duplikat
df_clean = df.dropna().drop_duplicates().reset_index(drop=True)

# 3. Validasi rentang nilai fitur agar sesuai logika permainan
df_clean = df_clean[
    (df_clean["headshot_ratio"].between(0.0, 1.0)) &
    (df_clean["accuracy"].between(0.0, 1.0)) &
    (df_clean["win_rate"].between(0.0, 1.0)) &
    (df_clean["kd_ratio"] >= 0)
].reset_index(drop=True)

# Pastikan kolom target bertipe integer (0 = Normal, 1 = Cheater)
df_clean["is_cheater"] = df_clean["is_cheater"].astype(int)

# 4. Simpan hasil dataset bersih
clean_path = "data/cleaned_data.csv"
df_clean.to_csv(clean_path, index=False)

print(f"\nJumlah data setelah cleaning: {len(df_clean)} baris")
print(f"Dataset bersih berhasil disimpan ke: {clean_path}")