import streamlit as st
import pandas as pd

# ==========================
# LOAD DATASET
# ==========================
df = pd.read_csv("DATASET AYAM.csv", sep=";")

# Konversi tanggal
df["tanggal"] = pd.to_datetime(df["tanggal"])

# Tambah kolom minggu
df["minggu"] = df["tanggal"].dt.isocalendar().week

# ==========================
# HEADER
# ==========================
st.title("💰 Analisis Penjualan Ayam")

st.markdown(
    "Analisis penjualan berdasarkan periode Harian, Mingguan, Bulanan, dan Tahunan."
)

# ==========================
# PILIH PERIODE
# ==========================
periode = st.selectbox(
    "📅 Pilih Periode",
    [
        "Harian",
        "Mingguan",
        "Bulanan",
        "Tahunan"
    ]
)

# =====================================================
# HARIAN
# =====================================================
if periode == "Harian":

    tanggal = st.date_input(
        "Pilih Tanggal",
        value=df["tanggal"].iloc[0]
    )

    hasil = df[df["tanggal"].dt.date == tanggal]

    if not hasil.empty:

        row = hasil.iloc[0]

        st.subheader("📊 Ringkasan Penjualan Harian")

        col1, col2 = st.columns(2)

        col1.metric(
            "🐔 Total Ayam",
            f"{row['total ayam / hari']:,}"
        )

        col2.metric(
            "💰 Penghasilan",
            f"Rp {row['total penghasilan (rp)']:,.0f}"
        )

        st.subheader("🐔 Detail Penjualan")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Ayam Besar",
            f"{row['ayam besar']:,}"
        )

        c2.metric(
            "Ayam Sedang",
            f"{row['ayam sedang']:,}"
        )

        c3.metric(
            "Ayam Kecil",
            f"{row['ayam kecil']:,}"
        )

    else:
        st.warning("Data tidak ditemukan.")

# =====================================================
# MINGGUAN
# =====================================================
elif periode == "Mingguan":

    minggu = st.selectbox(
        "Pilih Minggu",
        sorted(df["minggu"].unique())
    )

    hasil = df[df["minggu"] == minggu]

    total_penghasilan = hasil["total penghasilan (rp)"].sum()
    total_ayam = hasil["total ayam / hari"].sum()

    total_besar = hasil["ayam besar"].sum()
    total_sedang = hasil["ayam sedang"].sum()
    total_kecil = hasil["ayam kecil"].sum()

    st.subheader("📊 Ringkasan Penjualan Mingguan")

    col1, col2 = st.columns(2)

    col1.metric(
        "🐔 Total Ayam",
        f"{total_ayam:,}"
    )

    col2.metric(
        "💰 Total Penghasilan",
        f"Rp {total_penghasilan:,.0f}"
    )

    st.subheader("🐔 Detail Penjualan Mingguan")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Ayam Besar",
        f"{total_besar:,}"
    )

    c2.metric(
        "Ayam Sedang",
        f"{total_sedang:,}"
    )

    c3.metric(
        "Ayam Kecil",
        f"{total_kecil:,}"
    )

# =====================================================
# BULANAN
# =====================================================
elif periode == "Bulanan":

    bulan = st.selectbox(
        "Pilih Bulan",
        sorted(df["bulan"].unique())
    )

    hasil = df[df["bulan"] == bulan]

    total_penghasilan = hasil["total penghasilan (rp)"].sum()
    total_ayam = hasil["total ayam / hari"].sum()

    total_besar = hasil["ayam besar"].sum()
    total_sedang = hasil["ayam sedang"].sum()
    total_kecil = hasil["ayam kecil"].sum()

    st.subheader("📊 Ringkasan Penjualan Bulanan")

    col1, col2 = st.columns(2)

    col1.metric(
        "🐔 Total Ayam",
        f"{total_ayam:,}"
    )

    col2.metric(
        "💰 Total Penghasilan",
        f"Rp {total_penghasilan:,.0f}"
    )

    st.subheader("🐔 Detail Penjualan Bulanan")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Ayam Besar",
        f"{total_besar:,}"
    )

    c2.metric(
        "Ayam Sedang",
        f"{total_sedang:,}"
    )

    c3.metric(
        "Ayam Kecil",
        f"{total_kecil:,}"
    )

# =====================================================
# TAHUNAN
# =====================================================
else:

    tahun = st.selectbox(
        "Pilih Tahun",
        sorted(df["tahun"].unique())
    )

    hasil = df[df["tahun"] == tahun]

    total_penghasilan = hasil["total penghasilan (rp)"].sum()
    total_ayam = hasil["total ayam / hari"].sum()

    total_besar = hasil["ayam besar"].sum()
    total_sedang = hasil["ayam sedang"].sum()
    total_kecil = hasil["ayam kecil"].sum()

    st.subheader("📊 Ringkasan Penjualan Tahunan")

    col1, col2 = st.columns(2)

    col1.metric(
        "🐔 Total Ayam",
        f"{total_ayam:,}"
    )

    col2.metric(
        "💰 Total Penghasilan",
        f"Rp {total_penghasilan:,.0f}"
    )

    st.subheader("🐔 Detail Penjualan Tahunan")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Ayam Besar",
        f"{total_besar:,}"
    )

    c2.metric(
        "Ayam Sedang",
        f"{total_sedang:,}"
    )

    c3.metric(
        "Ayam Kecil",
        f"{total_kecil:,}"
    )