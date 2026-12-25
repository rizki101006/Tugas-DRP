# Dashboard Analisis Daftar Saham (UAS DRP)

Dashboard interaktif berbasis **Streamlit** untuk menganalisis kapitalisasi pasar, distribusi sektor, tren listing, dan kualitas data emiten Bursa Efek Indonesia menggunakan dataset `DaftarSaham` (1977–2022).

## Struktur Proyek
- `app.py` — Aplikasi dashboard Streamlit (menggunakan parameter `width="stretch"`).
- `requirements.txt` — Daftar dependensi Python.
- `catatan/1305625001_Rizki Ramadhan Suparto.docx` — Laporan UAS dan 3 studi kasus (MarketCap Heatmap, Top 10 Emiten, dan Historical Listing Trends).

## Cara Menjalankan
```bash
pip install -r requirements.txt
streamlit run app.py
```