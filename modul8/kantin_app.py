import streamlit as st
import pandas as pd

# Konfigurasi halaman
st.set_page_config(
    page_title="Kasir Kantin Kampus",
    layout="wide"
)

# Inisialisasi session state
if "pesanan" not in st.session_state:
    st.session_state.pesanan = []

# Daftar menu dan harga
menu = {
    "Nasi Goreng": 15000,
    "Mie Goreng": 12000,
    "Ayam Geprek": 18000,
    "Bakso": 13000,
    "Es Teh": 5000,
    "Es Jeruk": 7000
}

# Judul aplikasi
st.title("Aplikasi Kasir Kantin Kampus")
st.caption("Sistem pemesanan dan pencatatan transaksi kantin")

# Sidebar
with st.sidebar:
    st.header("Informasi Kasir")

    nama_kasir = st.text_input("Nama Kasir")

    shift = st.selectbox(
        "Pilih Shift Kerja",
        ["Pagi", "Siang"]
    )

    st.divider()

    if st.button("Reset Seluruh Transaksi"):
        st.session_state.pesanan = []
        st.success("Seluruh transaksi berhasil direset!")

# Informasi shift
st.subheader("Informasi Operasional")
st.write(f"**Kasir:** {nama_kasir if nama_kasir else '-'}")
st.write(f"**Shift:** {shift}")

st.divider()

# Formulir pemesanan
st.subheader("Formulir Pemesanan")

with st.form("form_pesanan", clear_on_submit=True):

    nama_pemesan = st.text_input("Nama Pemesan")

    pilihan_menu = st.selectbox(
        "Pilih Menu",
        list(menu.keys())
    )

    jumlah = st.number_input(
        "Jumlah Porsi",
        min_value=1,
        max_value=100,
        value=1,
        step=1
    )

    bungkus = st.checkbox(
        "Bungkus / Take-away (+Rp2.000)"
    )

    submit = st.form_submit_button("Tambah Pesanan")

    if submit:
        if not nama_pemesan.strip():
            st.error("Nama pemesan wajib diisi!")
        else:
            harga = menu[pilihan_menu]
            biaya_bungkus = 2000 if bungkus else 0
            total = (harga + biaya_bungkus) * jumlah

            pesanan_baru = {
                "Nama Pemesan": nama_pemesan,
                "Menu": pilihan_menu,
                "Harga": harga,
                "Jumlah": jumlah,
                "Take-away": "Ya" if bungkus else "Tidak",
                "Total": total,
                "Kasir": nama_kasir,
                "Shift": shift
            }

            st.session_state.pesanan.append(pesanan_baru)

            st.success("Pesanan berhasil ditambahkan!")

st.divider()

# Rekap transaksi
st.subheader("Rekap Transaksi")

if st.session_state.pesanan:

    df = pd.DataFrame(st.session_state.pesanan)

    st.dataframe(df, use_container_width=True)

    total_pendapatan = df["Total"].sum()

    st.subheader("Total Pendapatan Kantin")
    st.success(
        f"Total pendapatan: Rp{total_pendapatan:,.0f}"
    )

    st.caption(
        f"Jumlah transaksi: {len(st.session_state.pesanan)}"
    )

else:
    st.warning("Belum ada transaksi yang tercatat.")