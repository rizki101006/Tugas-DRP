# Dashboard Analisis Daftar Saham (UAS DRP)

Dashboard interaktif berbasis **Streamlit** untuk mengeksplorasi kapitalisasi pasar, distribusi sektor, tren listing, dan kualitas data emiten Bursa Efek Indonesia menggunakan dataset `DaftarSaham` (1977–2022).

## Fitur Utama Dashboard
- **Filter Interaktif (Sidebar):** Menyaring data berdasarkan `Sector`, `ListingBoard`, dan rentang tahun listing (`1977–2022`).
- **Ringkasan KPI:** Menampilkan jumlah emiten unik, total `MarketCap`, total `Shares`, dan rata-rata `LastPrice`.
- **Studi Kasus 1 (Pivot & Heatmap):** Perbandingan `MarketCap` antar `Sector` dan `ListingBoard` beserta tabel pivot.
- **Studi Kasus 2 (Top 10 Emiten):** Grafik batang horizontal emiten dengan kapitalisasi pasar terbesar.
- **Studi Kasus 3 (Tren & Tabel Bersih):** Tren jumlah emiten listing per tahun serta tabel verifikasi data terfilter.

## Alur Data & Skrip
| Tahap | Skrip / File | Output / Fungsi |
| :--- | :--- | :--- |
| Input & Cek | `Input dan Pembacaan Data.py`, `cekdata.py` | Membaca & memeriksa kualitas `Data Mentah/DaftarSaham.csv` |
| Pembersihan | `Pembersihan Data.py` | Menghasilkan dataset bersih `DaftarSaham_clean.csv` & folder perbaikan |
| Analisis | `analisis.py` | Menghasilkan ringkasan statistik & tabel analisis |
| Visualisasi | `app.py` | Dashboard Streamlit (parameter tata letak `width="stretch"`) |
| Dokumentasi | `catatan/1305625001_Rizki Ramadhan Suparto.docx` | Laporan UAS lengkap & pembahasan 3 studi kasus |

## Struktur Folder
```text
DRP PERBAIKAN/
├── app.py                                           # Aplikasi dashboard Streamlit
├── analisis.py                                      # Skrip analisis data
├── cekdata.py                                       # Pemeriksaan kualitas data
├── Pembersihan Data.py                              # Skrip pembersihan data
├── requirements.txt                                 # Daftar dependensi Python
├── README.md                                        # Dokumentasi repositori
├── DaftarSaham_clean.csv                            # Dataset bersih utama
├── Data Mentah/
│   └── DaftarSaham.csv                              # Dataset awal
└── catatan/
    └── 1305625001_Rizki Ramadhan Suparto.docx       # Laporan UAS & 3 studi kasus