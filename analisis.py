import pandas as pd
from pathlib import Path

file_bersih = Path("Hasil Perbaikan") / "02_hasil_standarisasi_teks.csv"
folder_output = Path("Tabel_Analisis")
folder_output.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(file_bersih, sep=",")
df["ListingDate"] = pd.to_datetime(df["ListingDate"], errors="coerce")
for col in ["Shares", "LastPrice", "MarketCap"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

tgl = df["ListingDate"]
df["tahun"] = tgl.dt.year
df["bulan"] = tgl.dt.to_period("M").dt.to_timestamp()
df["kuartal"] = tgl.dt.quarter

jumlah_emiten = df["Code"].nunique()
total_market_cap = df["MarketCap"].sum()
total_saham = df["Shares"].sum()
rata2_market_cap = df["MarketCap"].mean()
rata2_harga = df["LastPrice"].mean()

pd.DataFrame({
    "Indikator_KPI": [
        "Jumlah Emiten Unik",
        "Total Kapitalisasi Pasar (MarketCap)",
        "Total Saham Beredar (Shares)",
        "Rata-rata MarketCap per Emiten",
        "Rata-rata Harga Saham (LastPrice)"
    ],
    "Nilai": [jumlah_emiten, total_market_cap, total_saham, rata2_market_cap, rata2_harga]
}).to_csv(folder_output / "01_ringkasan_kpi.csv", index=False)

df_sektor = (
    df.groupby("Sector", as_index=False)
    .agg(
        jumlah_emiten=("Code", "count"),
        total_market_cap=("MarketCap", "sum"),
        rata2_market_cap=("MarketCap", "mean"),
        total_saham=("Shares", "sum"),
        rata2_harga=("LastPrice", "mean")
    )
    .sort_values("total_market_cap", ascending=False)
)
df_sektor["porsi_market_cap_persen"] = (df_sektor["total_market_cap"] / total_market_cap) * 100
df_sektor.to_csv(folder_output / "02_grouping_sektor.csv", index=False)

df_papan = (
    df.groupby("ListingBoard", as_index=False)
    .agg(
        jumlah_emiten=("Code", "count"),
        total_market_cap=("MarketCap", "sum"),
        rata2_market_cap=("MarketCap", "mean"),
        rata2_harga=("LastPrice", "mean")
    )
    .sort_values("total_market_cap", ascending=False)
)
df_papan["porsi_emiten_persen"] = (df_papan["jumlah_emiten"] / jumlah_emiten) * 100
df_papan.to_csv(folder_output / "03_grouping_papan_pencatatan.csv", index=False)

df_tren_bulan = (
    df.dropna(subset=["bulan"])
    .groupby("bulan", as_index=False)
    .agg(jumlah_emiten_baru=("Code", "count"), total_market_cap=("MarketCap", "sum"))
    .sort_values("bulan")
)
df_tren_bulan.to_csv(folder_output / "04_tren_bulanan.csv", index=False)

df_pertumbuhan_tahun = (
    df.dropna(subset=["tahun"])
    .assign(tahun=lambda x: x["tahun"].astype(int))
    .groupby("tahun", as_index=False)
    .agg(jumlah_emiten_baru=("Code", "count"), total_market_cap=("MarketCap", "sum"))
    .sort_values("tahun")
)
df_pertumbuhan_tahun["pertumbuhan_emiten_persen"] = df_pertumbuhan_tahun["jumlah_emiten_baru"].pct_change() * 100
df_pertumbuhan_tahun["pertumbuhan_market_cap_persen"] = df_pertumbuhan_tahun["total_market_cap"].pct_change() * 100
df_pertumbuhan_tahun.to_csv(folder_output / "05_pertumbuhan_tahunan.csv", index=False)

df_top10 = df.nlargest(10, "MarketCap")[["Code", "Name", "Sector", "ListingBoard", "LastPrice", "MarketCap"]].copy()
df_top10["porsi_market_cap_persen"] = (df_top10["MarketCap"] / total_market_cap) * 100
df_top10.to_csv(folder_output / "06_top10_emiten_marketcap.csv", index=False)

df_tren_bulan.sort_values("jumlah_emiten_baru", ascending=False).head(1).to_csv(
    folder_output / "07_periode_bulan_tertinggi.csv", index=False
)

print("BERHASIL! Folder Tabel_Analisis dan 7 file CSV sudah dibuat.")