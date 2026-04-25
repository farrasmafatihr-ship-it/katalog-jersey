import streamlit as st
import pandas as pd
import os

# Konfigurasi Halaman agar lebih lebar
st.set_page_config(page_title="Jersey Store", page_icon="⚽", layout="wide")

st.title("⚽ Katalog Jersey Bola")
st.write("Koleksi jersey terbaru untuk musim ini.")
st.divider()

try:
    # Membaca file CSV jersey
    df = pd.read_csv('data_jersey1.csv')
    
    # Membersihkan spasi pada nama kolom (untuk menghindari error 'kategori')
    df.columns = df.columns.str.strip()
    
    # Membuat grid 3 kolom
    kolom = st.columns(3)
    
    for index, row in df.iterrows():
        # Menghitung posisi kolom (0, 1, atau 2)
        posisi = index % 3
        
        with kolom[posisi]:
            with st.container(border=True):
                # Menampilkan Foto Jersey
                nama_file_foto = str(row['foto']).strip()
                if os.path.exists(nama_file_foto):
                    st.image(nama_file_foto, use_container_width=True)
                else:
                    st.warning(f"⚠️ Foto '{nama_file_foto}' tidak ditemukan.")
                
                # Informasi Produk
                st.subheader(row['nama'])
                st.markdown(f"### **Rp {row['harga']:,}**")
                
                # Informasi Kategori dan Stok
                st.info(f"📁 {row['kategori']} | 📦 Stok: {row['stok']}")
                
                # Status Ketersediaan
                status = str(row['status']).lower().strip()
                if status == 'tersedia':
                    st.success("✅ Tersedia")
                else:
                    st.error("❌ Habis")
                
                st.button(f"Pesan {row['nama']}", key=f"btn_{index}", use_container_width=True)

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")