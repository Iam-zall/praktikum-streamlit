import streamlit as st
import pandas as pd

# Judul aplikasi
st.title("Analisis Nilai Mahasiswa")

# Membaca data
df = pd.read_csv("data/nilai.csv")

# Menghitung nilai akhir
df["nilai_akhir"] = (0.4 * df["nilai_uts"]) + (0.6 * df["nilai_uas"])

# Filter program studi
daftar_prodi = df["prodi"].unique()

prodi_pilih = st.multiselect(
    "Pilih Program Studi",
    daftar_prodi,
    default=list(daftar_prodi)
)

# Filter data
df_filter = df[df["prodi"].isin(prodi_pilih)]

# Menghentikan aplikasi jika data kosong
if df_filter.empty:
    st.warning("Tidak ada data yang dipilih.")
    st.stop()

# Menghitung KPI
rata_rata = df_filter["nilai_akhir"].mean()
nilai_tertinggi = df_filter["nilai_akhir"].max()
persentase_lulus = (df_filter["nilai_akhir"] >= 60).mean() * 100

# Menampilkan KPI
col1, col2, col3 = st.columns(3)

col1.metric("Rata-rata Nilai", f"{rata_rata:.2f}")
col2.metric("Nilai Tertinggi", f"{nilai_tertinggi:.2f}")
col3.metric("Nilai >= 60", f"{persentase_lulus:.2f}%")

# Menampilkan tabel
st.subheader("Data Nilai Mahasiswa")
st.dataframe(df_filter)

# Grafik rata-rata per program studi
st.subheader("Rata-rata Nilai per Program Studi")

rata_prodi = (
    df_filter.groupby("prodi")["nilai_akhir"]
    .mean()
    .reset_index()
)

st.bar_chart(rata_prodi, x="prodi", y="nilai_akhir")

# Histogram nilai akhir
st.subheader("Distribusi Nilai Akhir")

histogram = pd.cut(
    df_filter["nilai_akhir"],
    bins=10
).value_counts().sort_index()

histogram_df = histogram.reset_index()
histogram_df.columns = ["Rentang Nilai", "Jumlah Mahasiswa"]
histogram_df["Rentang Nilai"] = histogram_df["Rentang Nilai"].astype(str)
st.bar_chart(
    histogram_df,
    x="Rentang Nilai",
    y="Jumlah Mahasiswa"
)