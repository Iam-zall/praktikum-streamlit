
import streamlit as st
import pandas as pd
from pathlib import Path

# Judul aplikasi
st.title("Perbandingan Penjualan Antarwilayah")

# Membaca data
df = pd.read_csv("data/penjualan.csv")

# Menghitung omzet
df["omzet"] = df["jumlah"] * df["harga_satuan"]

# Mengubah tanggal menjadi datetime
df["tanggal"] = pd.to_datetime(df["tanggal"])

# Membuat kolom bulan
df["bulan"] = df["tanggal"].dt.month

# Memilih wilayah
daftar_wilayah = df["wilayah"].unique()

col1, col2 = st.columns(2)

with col1:
    wilayah1 = st.selectbox(
        "Pilih Wilayah Pertama",
        daftar_wilayah,
        index=0
    )

with col2:
    wilayah2 = st.selectbox(
        "Pilih Wilayah Kedua",
        daftar_wilayah,
        index=1
    )

# Mengambil data wilayah
data1 = df[df["wilayah"] == wilayah1]
data2 = df[df["wilayah"] == wilayah2]

# Menghitung omzet
omzet1 = data1["omzet"].sum()
omzet2 = data2["omzet"].sum()
selisih = omzet1 - omzet2

# Menampilkan KPI
col1, col2, col3 = st.columns(3)

col1.metric(
    f"Omzet {wilayah1}",
    f"Rp {omzet1:,.0f}"
)

col2.metric(
    f"Omzet {wilayah2}",
    f"Rp {omzet2:,.0f}"
)

col3.metric(
    "Selisih Omzet",
    f"Rp {selisih:,.0f}"
)

# Menggabungkan data kedua wilayah
data_grafik = df[
    df["wilayah"].isin([wilayah1, wilayah2])
]

# Menghitung omzet per bulan
omzet_bulanan = (
    data_grafik.groupby(["bulan", "wilayah"])["omzet"]
    .sum()
    .reset_index()
)

# Mengubah data menjadi format grafik
pivot = omzet_bulanan.pivot(
    index="bulan",
    columns="wilayah",
    values="omzet"
)

# Nama bulan
nama_bulan = {
    1: "Januari",
    2: "Februari",
    3: "Maret",
    4: "April",
    5: "Mei",
    6: "Juni",
    7: "Juli",
    8: "Agustus",
    9: "September",
    10: "Oktober",
    11: "November",
    12: "Desember"
}

pivot.index = pivot.index.map(nama_bulan)

# Grafik perbandingan
st.subheader("Perbandingan Omzet Bulanan")

st.line_chart(pivot)

# Tabel data
st.subheader("Data Penjualan")

st.dataframe(data_grafik)