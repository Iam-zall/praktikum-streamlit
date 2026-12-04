import streamlit as st

st.title("Kalkulator Sederhana")
st.write("Kalkulator menggunakan Streamlit.")

# Input angka
angka1 = st.number_input("Masukkan angka pertama")
angka2 = st.number_input("Masukkan angka kedua")

# Pilihan operasi
operasi = st.selectbox(
    "Pilih operasi",
    ["+", "-", "x", ":", "pangkat"]
)

# Tombol hitung
if st.button("Hitung"):
    if operasi == "+":
        hasil = angka1 + angka2
    elif operasi == "-":
        hasil = angka1 - angka2
    elif operasi == "x":
        hasil = angka1 * angka2
    elif operasi == ":":
        if angka2 == 0:
            st.error("Tidak bisa membagi dengan nol!")
        else:
            hasil = angka1 / angka2
    elif operasi == "pangkat":
        hasil = angka1 ** angka2

    if operasi != ":" or angka2 != 0:
        st.success(f"Hasil: {hasil}")