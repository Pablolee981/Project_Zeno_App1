import streamlit as st
import pandas as pd

st.title("Prosta aplikacja do wgrywania Excela")

uploaded_file = st.file_uploader("Wgraj plik Excel", type=["xls", "xlsx"])

if uploaded_file is not None:
    # wczytanie danych z pierwszego arkusza
    df = pd.read_excel(uploaded_file, engine="openpyxl")
    st.write("Zawartość pliku:")
    st.dataframe(df)
else:
    st.write("Wgraj plik, aby zobaczyć dane.")
