import streamlit as st

st.title("Profil Mahasiswa")
st.write("Silakan isi data profil Anda.")

# Input data
nama = st.text_input("Nama")
nim = st.text_input("NIM")

prodi = st.selectbox(
    "Program Studi",
    ["Sains Data", "Informatika", "Sistem Informasi"]
)

# Menampilkan profil
st.header("Hasil Profil")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="Nama", value=nama if nama else "-")

with col2:
    st.metric(label="NIM", value=nim if nim else "-")

with col3:
    st.metric(label="Program Studi", value=prodi)