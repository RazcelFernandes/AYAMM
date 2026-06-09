import streamlit as st
import pandas as pd

st.title("➕ Input Data Penjualan Ayam")

file_csv = "DATASET AYAM.csv"

# Load dataset
df = pd.read_csv(file_csv, sep=";")

tanggal = st.date_input("Tanggal")

ayam_besar = st.number_input(
    "Jumlah Ayam Besar",
    min_value=0
)

ayam_sedang = st.number_input(
    "Jumlah Ayam Sedang",
    min_value=0
)

ayam_kecil = st.number_input(
    "Jumlah Ayam Kecil",
    min_value=0
)

if st.button("💾 Simpan Data"):

    total_ayam = (
        ayam_besar +
        ayam_sedang +
        ayam_kecil
    )

    # Sesuaikan rumus penghasilan
    penghasilan = (
        ayam_besar * 70000 +
        ayam_sedang * 50000 +
        ayam_kecil * 30000
    )

    data_baru = pd.DataFrame({
        "tanggal": [tanggal],
        "total penghasilan (rp)": [penghasilan],
        "ayam besar": [ayam_besar],
        "ayam sedang": [ayam_sedang],
        "ayam kecil": [ayam_kecil],
        "total ayam / hari": [total_ayam],
        "bulan": [tanggal.month],
        "tahun": [tanggal.year]
    })

    df = pd.concat(
        [df, data_baru],
        ignore_index=True
    )

    df.to_csv(
        file_csv,
        sep=";",
        index=False
    )

    st.success("Data berhasil disimpan!")