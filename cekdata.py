from pathlib import Path
import pandas as pd

# 1. Input & Pembacaan Data
csv_path = Path(__file__).resolve().parent / "DaftarSaham.csv"
df = pd.read_csv(csv_path, sep=",")

print("Shape:", df.shape)
print(df.head())

# 2. Pembersihan Data (Data Cleansing)
# Cek kesehatan data
print("\nKolom:", df.columns.tolist())
df.info()
print("\nMissing values:")
print(df.isna().sum())

# Rapikan spasi berlebih pada semua kolom teks
for col in df.select_dtypes(include=["object", "string"]).columns:
    df[col] = df[col].str.strip()

# Cek & hapus data duplicate
print("\nJumlah data duplicate sebelum dibersihkan:", df.duplicated().sum())
df = df.drop_duplicates()
print("Jumlah data duplicate setelah dibersihkan:", df.duplicated().sum())
print("Shape setelah drop_duplicates:", df.shape)

# Cek konsistensi penulisan pada kolom teks pertama (jika ada)
teks_cols = df.select_dtypes(include=["object", "string"]).columns.tolist()
if teks_cols:
    print(f"\nValue counts kolom '{teks_cols[0]}':")
    print(df[teks_cols[0]].value_counts().head(10))

# Cek kolom numerik (int/float) jika ada
num_cols = df.select_dtypes(include=["number"]).columns.tolist()
if num_cols:
    print("\nStatistik kolom numerik:")
    print(df[num_cols].describe())
else:
    print("\nRingkasan seluruh kolom (tidak ada kolom numerik):")
    print(df.describe(include="all"))