# Dashboard Analisis Saham — Tugas UAS Data Raya dan Pemrograman (DRP)

Aplikasi web interaktif berbasis **Streamlit** untuk eksplorasi dan analisis data saham (UAS mata kuliah **Data Raya dan Pemrograman**).

## Identitas Penyusun
- **Nama:** Rizki Ramadhan Suparto
- **Institusi:** Universitas Negeri Jakarta (UNJ)
- **Mata Kuliah:** Data Raya dan Pemrograman (DRP)
- **Repositori:** https://github.com/rizki101006/Tugas-DRP
- **Live Dashboard:** https://dashboard-kii.streamlit.app/

## Ringkasan Fitur
- **Filter Interaktif (Sidebar):** Penyaringan data berdasarkan kriteria yang tersedia pada dataset.
- **Metrik Utama (KPI):** Ringkasan angka kunci emiten/saham secara dinamis.
- **Visualisasi & Analisis:** *Heatmap* / tabel pivot, peringkat Top 10 emiten, dan tabel data bersih.
- **Portabilitas Path:** Menggunakan *path* relatif agar dapat dijalankan baik secara lokal maupun di *cloud*.

## Struktur Repositori (Ringkas)
- `app.py` — Aplikasi utama Streamlit.
- `requirements.txt` — Daftar dependensi Python untuk *build* lokal & *cloud*.
- `DaftarSaham_clean.csv` — Dataset bersih yang dibaca oleh aplikasi (sesuaikan jika nama file di repo berbeda).
- `catatan/` — Dokumen pendukung / laporan (jika ada).
- `README.md` — Dokumentasi proyek.

## Menjalankan Secara Lokal
1. *Clone* repositori:
   ```bash
   git clone [https://github.com/rizki101006/Tugas-DRP.git](https://github.com/rizki101006/Tugas-DRP.git)
   cd Tugas-DRP