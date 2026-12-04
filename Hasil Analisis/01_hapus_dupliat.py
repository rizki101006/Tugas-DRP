import pandas as pd

# 1. Membaca dataset mentah dari folder Data Mentah
df = pd.read_csv("Data Mentah/DaftarSaham.csv", sep=",")
print(f"Jumlah baris awal: {len(df)}")

# 2. Menghapus baris duplikat agar setiap emiten saham hanya muncul satu kali
df = df.drop_duplicates()
print(f"Jumlah baris setelah hapus duplikat: {len(df)}")

# 3. Menyimpan hasil tahap 1 ke CSV baru tanpa kolom index bawaan Python
df.to_csv("Hasil Perbaikan/01_hasil_hapus_duplikat.csv", index=False)
print("Berhasil disimpan ke: Hasil Perbaikan/01_hasil_hapus_duplikat.csv")