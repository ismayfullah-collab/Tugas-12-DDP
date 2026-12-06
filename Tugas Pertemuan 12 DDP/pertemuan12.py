import streamlit as st
import pandas as pd

st.title("Data Skor Futsal Kelas")
file = st.sidebar.file_uploader("Unggah CSV", type="csv")

if file is not None:
    df = pd.read_csv(file)
    df.columns = df.columns.str.strip() 

    tim_pilihan = st.sidebar.selectbox("Pilih Tim", df["Tim"].unique())
    data_tim = df[df["Tim"] == tim_pilihan]

    kol1, kol2 = st.columns(2)
    kol1.metric("Total Gol Masuk", int(data_tim["Gol_Masuk"].sum()))
    kol2.metric("Total Gol Kebobolan", int(data_tim["Gol_Kebobolan"].sum()))

    tab1, tab2 = st.tabs(["Tabel", "Grafik"])
    tab1.dataframe(data_tim)
    tab2.bar_chart(data_tim, x="Pekan", y="Gol_Masuk")
else:
    st.info("Unggah CSV dengan kolom: Tanggal/Hari, Pekan, Tim, Lawan, Gol_Masuk, Gol_Kebobolan, Hasil")