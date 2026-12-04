
# cari_lanjut.py - Praktikum 9: Pencarian Lanjutan
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Praktikum 9 - Pencarian Lanjutan", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


df = muat_data()

st.title("Pencarian Data Penjualan Lanjutan")

# Input multi-kata kunci
kata = st.text_input(
    "Kata kunci (pisahkan dengan koma)",
    placeholder="mis. buku, jakarta, mouse"
)

# Pilihan kolom pencarian
pilihan = ["Semua kolom teks", "produk", "kategori", "wilayah"]
kolom = st.selectbox("Cari pada kolom", pilihan)

# Pilihan pencarian persis
persis = st.checkbox(
    "Cocok persis (huruf besar/kecil tidak dibedakan)"
)

# Filter rentang harga
st.subheader("Filter Harga")

harga_min = int(df["harga_satuan"].min())
harga_max = int(df["harga_satuan"].max())

rentang = st.slider(
    "Pilih rentang harga satuan",
    min_value=harga_min,
    max_value=harga_max,
    value=(harga_min, harga_max)
)

# Filter berdasarkan harga
hasil = df[
    df["harga_satuan"].between(
        rentang[0],
        rentang[1]
    )
].copy()

# Filter berdasarkan multi-kata kunci
kolom_teks = ["produk", "kategori", "wilayah"]

if kata:
    daftar_kata = [
        k.strip()
        for k in kata.split(",")
        if k.strip()
    ]

    daftar = kolom_teks if kolom == "Semua kolom teks" else [kolom]

    mask = pd.Series(False, index=hasil.index)

    for kunci in daftar_kata:
        if persis:
            cocok = hasil[daftar].apply(
                lambda s: s.str.lower() == kunci.lower()
            )
        else:
            cocok = hasil[daftar].apply(
                lambda s: s.str.contains(
                    kunci,
                    case=False,
                    na=False,
                    regex=False
                )
            )

        mask |= cocok.any(axis=1)

    hasil = hasil[mask]

# Menampilkan jumlah hasil
st.write(f"Ditemukan **{len(hasil)}** baris data.")

# Menampilkan hasil
if hasil.empty:
    st.warning("Tidak ada data yang cocok. Coba kata kunci atau rentang harga lain.")

else:
    # KPI omzet
    omzet = "Rp " + f"{hasil['total'].sum():,.0f}".replace(",", ".")

    st.metric("Total omzet hasil pencarian", omzet)

    # Tabel hasil
    st.dataframe(hasil, hide_index=True)

    # Download CSV
    csv = hasil.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Unduh hasil pencarian CSV",
        data=csv,
        file_name="hasil_pencarian.csv",
        mime="text/csv"
    )
