import streamlit as st
import base64

st.set_page_config(
    page_title="Prediksi Penghasilan Ayam",
    page_icon="🐔",
    layout="wide"
)

st.set_page_config(
    page_title="Prediksi Penghasilan Ayam",
    page_icon="🐔",
    layout="wide"
)

def get_base64(file):
    with open(file, "rb") as f:
        return base64.b64encode(f.read()).decode()

img = get_base64("assets/ayam.jpg")

st.markdown(
    f"""
    <style>

    .stApp {{
        background-image: url("data:image/jpg;base64,{img}");
        background-size: contain;
        background-position: center top;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <h1 style='text-align:center; color:white;'>
    🐔 Sistem Prediksi Penghasilan Penjualan Ayam
    </h1>
    """,
    unsafe_allow_html=True
)
st.title("🐔 Sistem Prediksi Penghasilan Penjualan Ayam")

st.markdown("""
Selamat datang pada aplikasi prediksi penghasilan penjualan ayam
menggunakan algoritma Random Forest.

Gunakan menu di sidebar untuk mengakses fitur aplikasi.
""")