from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Dashboard Daftar Saham (UAS)", page_icon="📈", layout="wide")


@st.cache_data
def load_data() -> pd.DataFrame:
    candidates = [
        Path("Hasil Perbaikan") / "02_hasil_standarisasi_teks.csv",
        Path("DaftarSaham_clean.csv"),
        Path("Data Mentah") / "DaftarSaham.csv",
        Path("DaftarSaham.csv"),
    ]
    path = next((p for p in candidates if p.exists()), None)
    if path is None:
        raise FileNotFoundError("Dataset DaftarSaham tidak ditemukan.")

    df = pd.read_csv(path)
    df["ListingDate"] = pd.to_datetime(df["ListingDate"], errors="coerce")
    for col in ["Shares", "LastPrice", "MarketCap"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    df["Tahun"] = df["ListingDate"].dt.year
    return df


df = load_data()

st.title("📈 Dashboard Analisis Daftar Saham")
st.caption("Dataset bersih DaftarSaham — filter di sidebar memperbarui KPI, pivot table, dan grafik.")

# 1. Filter Interaktif
st.sidebar.header("Filter Interaktif")
sectors = sorted(df["Sector"].dropna().unique().tolist())
boards = sorted(df["ListingBoard"].dropna().unique().tolist())

selected_sectors = st.sidebar.multiselect("Sektor (Sector)", sectors, default=sectors)
selected_boards = st.sidebar.multiselect("Papan Pencatatan (ListingBoard)", boards, default=boards)

valid_years = df["Tahun"].dropna()
if not valid_years.empty:
    min_yr, max_yr = int(valid_years.min()), int(valid_years.max())
    year_range = st.sidebar.slider("Rentang Tahun Listing", min_yr, max_yr, (min_yr, max_yr))
else:
    year_range = None

filtered = df[
    df["Sector"].isin(selected_sectors) & df["ListingBoard"].isin(selected_boards)
].copy()

if year_range is not None:
    filtered = filtered[
        filtered["Tahun"].isna()
        | ((filtered["Tahun"] >= year_range[0]) & (filtered["Tahun"] <= year_range[1]))
    ]

# 2. 4 KPI Utama
c1, c2, c3, c4 = st.columns(4)
c1.metric("Emiten Unik", f"{filtered['Code'].nunique():,}")
c2.metric("Total MarketCap", f"{filtered['MarketCap'].sum():,.0f}")
c3.metric("Total Shares", f"{filtered['Shares'].sum():,.0f}")
c4.metric("Rata-rata LastPrice", f"{filtered['LastPrice'].mean():,.2f}")

st.divider()

# 3. Visualisasi 1: Pivot Table + Heatmap
st.subheader("1. Sektor mana yang mendominasi MarketCap di tiap papan pencatatan?")
pivot_mcap = filtered.pivot_table(
    index="Sector",
    columns="ListingBoard",
    values="MarketCap",
    aggfunc="sum",
    fill_value=0,
)
if not pivot_mcap.empty:
    st.plotly_chart(
        px.imshow(pivot_mcap, text_auto=".2s", aspect="auto", title="Pivot MarketCap: Sector vs ListingBoard"),
        use_container_width=True,
    )
    st.dataframe(pivot_mcap, use_container_width=True)

# 4. Visualisasi 2: Top 10 Emiten
st.subheader("2. Emiten mana dengan porsi kapitalisasi pasar terbesar?")
top10 = filtered.nlargest(10, "MarketCap")[["Code", "Name", "Sector", "ListingBoard", "MarketCap"]]
if not top10.empty:
    fig_top10 = px.bar(
        top10,
        x="MarketCap",
        y="Code",
        color="Sector",
        orientation="h",
        title="Top 10 Emiten Berdasarkan MarketCap",
    )
    fig_top10.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig_top10, use_container_width=True)

# 5. Visualisasi 3: Tren Tahunan
st.subheader("3. Bagaimana tren jumlah emiten listing per tahun?")
trend_yr = (
    filtered.dropna(subset=["Tahun"])
    .groupby("Tahun", as_index=False)
    .agg(Jumlah_Emiten=("Code", "nunique"), Total_MarketCap=("MarketCap", "sum"))
    .sort_values("Tahun")
)
if not trend_yr.empty:
    st.plotly_chart(
        px.line(trend_yr, x="Tahun", y="Jumlah_Emiten", markers=True, title="Tren Emiten Listing per Tahun"),
        use_container_width=True,
    )

# 6. Dataset Bersih
st.subheader("Dataset Bersih (Terfilter)")
st.dataframe(filtered, use_container_width=True, height=320)