import pandas as pd

# 1. Membaca hasil dari tahap sebelumnya (01_hasil_hapus_duplikat.csv)
df = pd.read_csv("Hasil Perbaikan/01_hasil_hapus_duplikat.csv")

# 2. Menghapus spasi berlebih di awal dan akhir teks pada seluruh kolom teks
kolom_teks = ["Code", "Name", "ListingBoard", "Sector"]
for col in kolom_teks:
    df[col] = df[col].str.strip()

# 3. Menyeragamkan format huruf menjadi Title Case (Huruf Kapital di Tiap Awal Kata)
# Catatan: Kolom 'Code' dibiarkan huruf besar semua (uppercase) karena merupakan kode ticker saham (contoh: AALI)
df["Name"] = df["Name"].str.title()
df["ListingBoard"] = df["ListingBoard"].str.title()
df["Sector"] = df["Sector"].str.title()

# 4. Menyimpan hasil standarisasi ke CSV baru tanpa index
df.to_csv("Hasil Perbaikan/02_hasil_standarisasi_teks.csv", index=False)
print("Standarisasi teks selesai. Tersimpan di: Hasil Perbaikan/02_hasil_standarisasi_teks.csv")
print(df[["Code", "Name", "ListingBoard", "Sector"]].head())