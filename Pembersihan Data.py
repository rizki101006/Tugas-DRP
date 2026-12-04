import pandas as pd

# Baca ulang dataset (karena beda file Python, data harus dimuat dulu)
df = pd.read_csv("Data Mentah/DaftarSaham.csv", sep=",")

print("=== 1. CEK DATA KOSONG (MISSING VALUES) ===")
print(df.isna().sum())

# 2. Hapus spasi berlebih di awal/akhir teks (sesuaikan nama kolom: "Name" & "Code")
df["Code"] = df["Code"].str.strip()
df["Name"] = df["Name"].str.strip()

# 3. Hapus baris duplikat (setelah spasi dibersihkan)
df = df.drop_duplicates()

print("\n=== 2. UKURAN DATA SETELAH HAPUS DUPLIKAT ===")
print(df.shape)

print("\n=== 3. RINGKASAN STATISTIK KOLOM NUMERIK ===")
print(df.describe())