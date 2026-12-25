# Dashboard Analisis Saham — UAS Data Raya dan Pemrograman (DRP)

Aplikasi web interaktif berbasis **Streamlit** untuk eksplorasi, pembersihan, dan analisis data saham dalam rangka Ujian Akhir Semester (UAS) mata kuliah **Data Raya dan Pemrograman (DRP)**.

| Tautan | Keterangan |
| :--- | :--- |
| **Live Dashboard** | https://dashboard-kii.streamlit.app/ |
| **Repositori GitHub** | https://github.com/rizki101006/Tugas-DRP |
| **Branch & Entrypoint** | `main` → `app.py` |

## Identitas Penyusun

| Atribut | Detail |
| :--- | :--- |
| **Nama** | Rizki Ramadhan Suparto |
| **Institusi** | Universitas Negeri Jakarta (UNJ) |
| **Mata Kuliah** | Data Raya dan Pemrograman (DRP) |
| **Platform Deployment** | Streamlit Community Cloud |

## Ringkasan Fitur Dashboard

- **Filter Interaktif (Sidebar):** Penyaringan data emiten/saham secara *real-time* sesuai kolom yang tersedia pada dataset.
- **Metrik Utama (KPI):** Ringkasan indikator utama untuk membaca kondisi data secara cepat.
- **Visualisasi & Analisis:** *Heatmap* / tabel pivot, peringkat Top 10 emiten, dan tabel data hasil pembersihan.
- **Portabilitas Path:** Menggunakan *path* relatif agar kompatibel saat dijalankan di lokal maupun di *cloud*.

## Alur Kerja Data & Pipeline

| Tahap | Fokus Proses | Artefak / Skrip Terkait |
| :--- | :--- | :--- |
| **1. Akuisisi Data** | Pengumpulan data mentah saham | `DaftarSaham.csv`, `Data Mentah/`, `Input dan Pembacaan Data.py` |
| **2. Validasi Awal** | Pemeriksaan struktur, tipe data, dan anomali | `cekdata.py` |
| **3. Pembersihan & Standardisasi** | Penanganan duplikasi, format teks, dan normalisasi | `Pembersihan Data.py`, `Hasil Perbaikan/`, `DaftarSaham_clean.csv` |
| **4. Analisis & Tabulasi** | Statistik deskriptif, agregasi, dan tabel analitik | `analisis.py`, `Hasil Analisis/`, `Tabel_Analisis/` |
| **5. Visualisasi Publik** | Dashboard interaktif berbasis web | `app.py` → Streamlit Community Cloud |

## Struktur Repositori

| Path | Fungsi |
| :--- | :--- |
| `app.py` | Aplikasi utama Streamlit (titik masuk *deployment*) |
| `requirements.txt` | Daftar dependensi Python untuk lingkungan lokal & *cloud* |
| `DaftarSaham_clean.csv` | Dataset bersih utama yang dikonsumsi dashboard |
| `DaftarSaham.csv` | Dataset acuan di direktori *root* |
| `analisis.py` | Skrip analisis lanjutan |
| `cekdata.py` | Skrip pengecekan kualitas data |
| `Input dan Pembacaan Data.py` | Utilitas pembacaan data awal |
| `Pembersihan Data.py` | Skrip pembersihan data |
| `Data Mentah/` | Penyimpanan data mentah |
| `Hasil Perbaikan/` | Output data setelah perbaikan |
| `Hasil Analisis/` | Output ringkasan/grafik hasil analisis |
| `Tabel_Analisis/` | Kumpulan tabel hasil pengolahan |
| `catatan/` | Dokumentasi pendukung / draf laporan (mis. `.docx`) |

## Menjalankan Secara Lokal

1. *Clone* repositori:
   ```bash
   git clone [https://github.com/rizki101006/Tugas-DRP.git](https://github.com/rizki101006/Tugas-DRP.git)
   cd Tugas-DRP