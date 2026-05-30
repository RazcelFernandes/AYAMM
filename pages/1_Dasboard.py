import streamlit as st
import pandas as pd
import plotly.express as px

# =========================
# CONFIG
# =========================

st.set_page_config(
    page_title="Dashboard Penjualan Ayam",
    page_icon="🐔",
    layout="wide"
)

# =========================
# LOAD DATA
# =========================

df = pd.read_csv("DATASET AYAM.csv", sep=";")

df["tanggal"] = pd.to_datetime(df["tanggal"])

# =========================
# HEADER
# =========================

st.title("🐔 Dashboard Penjualan Ayam")

st.markdown("---")

# =========================
# KPI
# =========================

total_penghasilan = df["total penghasilan (rp)"].sum()

rata_penghasilan = df["total penghasilan (rp)"].mean()

penghasilan_max = df["total penghasilan (rp)"].max()

penghasilan_min = df["total penghasilan (rp)"].min()

total_ayam = df["total ayam / hari"].sum()

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "📋 Jumlah Data",
        f"{len(df):,}"
    )

with col2:
    st.metric(
        "🐔 Total Ayam",
        f"{total_ayam:,}"
    )

with col3:
    st.metric(
        "💰 Total Penghasilan",
        f"Rp {total_penghasilan:,.0f}"
    )

with col4:
    st.metric(
        "📈 Rata-rata",
        f"Rp {rata_penghasilan:,.0f}"
    )

with col5:
    st.metric(
        "🏆 Maksimum",
        f"Rp {penghasilan_max:,.0f}"
    )

st.markdown("---")

# =========================
# GRAFIK PENGHASILAN
# =========================

st.subheader("📈 Tren Penghasilan Harian")

fig = px.line(
    df,
    x="tanggal",
    y="total penghasilan (rp)",
    markers=True
)

fig.update_layout(
    height=500,
    xaxis_title="Tanggal",
    yaxis_title="Penghasilan (Rp)"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =========================
# 2 KOLOM
# =========================

left, right = st.columns(2)

# =========================
# PIE CHART
# =========================

with left:

    st.subheader("🥧 Komposisi Penjualan Ayam")

    pie_df = pd.DataFrame(
        {
            "Jenis": [
                "Ayam Besar",
                "Ayam Sedang",
                "Ayam Kecil"
            ],
            "Jumlah": [
                df["ayam besar"].sum(),
                df["ayam sedang"].sum(),
                df["ayam kecil"].sum()
            ]
        }
    )

    fig_pie = px.pie(
        pie_df,
        values="Jumlah",
        names="Jenis",
        hole=0.4
    )

    fig_pie.update_layout(height=450)

    st.plotly_chart(
        fig_pie,
        use_container_width=True
    )

# =========================
# BAR CHART
# =========================

with right:

    st.subheader("📊 Total Penjualan per Jenis")

    bar_df = pd.DataFrame(
        {
            "Jenis": [
                "Ayam Besar",
                "Ayam Sedang",
                "Ayam Kecil"
            ],
            "Jumlah": [
                df["ayam besar"].sum(),
                df["ayam sedang"].sum(),
                df["ayam kecil"].sum()
            ]
        }
    )

    fig_bar = px.bar(
        bar_df,
        x="Jenis",
        y="Jumlah",
        text_auto=True
    )

    fig_bar.update_layout(height=450)

    st.plotly_chart(
        fig_bar,
        use_container_width=True
    )

st.markdown("---")

# =========================
# TOP 10
# =========================

st.subheader("🏅 Top 10 Penghasilan Tertinggi")

top10 = df.nlargest(
    10,
    "total penghasilan (rp)"
)

st.dataframe(
    top10[
        [
            "tanggal",
            "total penghasilan (rp)",
            "ayam besar",
            "ayam sedang",
            "ayam kecil"
        ]
    ],
    use_container_width=True
)

# =========================
# DATASET
# =========================

with st.expander("📄 Lihat Dataset Lengkap"):

    st.dataframe(
        df,
        use_container_width=True
    )