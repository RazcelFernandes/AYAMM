import streamlit as st

st.title("ℹ️ Tentang Sistem")

st.write("""
Aplikasi ini dibuat untuk memprediksi
penghasilan penjualan ayam menggunakan
algoritma Random Forest Regressor.
""")

st.subheader("Evaluasi Model")

st.write("R² Score : 0.9245")
st.write("MAE      : 3.069.891")
st.write("RMSE     : 3.872.507")