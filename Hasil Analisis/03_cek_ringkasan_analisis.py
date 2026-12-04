import pandas as pd

# 1. Membaca dataset final yang sudah bersih dari tahap 2
df = pd.read_csv("Hasil Perbaikan/02_hasil_standarisasi_teks.csv")

# 2. Menghitung jumlah sel kosong (missing values) per kolom
print("=== JUMLAH DATA KOSONG ===")
print(df.isna().sum())

# 3. Membuat ringkasan statistik kolom numerik (Shares, LastPrice, MarketCap)
ringkasan = df.describe()
print("\n=== RINGKASAN STATISTIK NUMERIK ===")
print(ringkasan)

# 4. Menyimpan hasil ringkasan statistik ke folder Hasil Analisis
# Khusus describe(), index=True dipertahankan agar label 'count', 'mean', 'min', 'max' ikut tersimpan
ringkasan.to_csv("Hasil Analisis/ringkasan_statistik_saham.csv", index=True)
print("\nLaporan statistik tersimpan di: Hasil Analisis/ringkasan_statistik_saham.csv")