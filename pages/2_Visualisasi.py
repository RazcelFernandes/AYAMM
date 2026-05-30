import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("DATASET AYAM.csv", sep=";")

st.title("📈 Visualisasi Data")

st.subheader("Distribusi Penghasilan")

fig, ax = plt.subplots()

sns.histplot(
    df["total penghasilan (rp)"],
    kde=True,
    ax=ax
)

st.pyplot(fig)

st.subheader("Heatmap Korelasi")

fig2, ax2 = plt.subplots(figsize=(8,6))

sns.heatmap(
    df.select_dtypes(include='number').corr(),
    annot=True,
    cmap="Blues",
    ax=ax2
)

st.pyplot(fig2)