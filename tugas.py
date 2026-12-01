from pathlib import Path
import pandas as pd
import streamlit as st

LOKASI_FOLDER = Path(__file__).parent
FILE_CSV_BAWAAN = LOKASI_FOLDER / "2. data_kantin.csv"


# Fungsi buat baca file CSV
def ambil_data(sumber_data):
    df = pd.read_csv(sumber_data)
    df.columns = df.columns.str.strip()
    return df


# Fungsi buat saring data sesuai pilihan di sidebar
def saring_data(df, pilih_kategori, pilih_hari):
    data_hasil = df.copy()
    if pilih_kategori:
        data_hasil = data_hasil[data_hasil["kategori"].isin(pilih_kategori)]
    if pilih_hari:
        data_hasil = data_hasil[data_hasil["hari"].isin(pilih_hari)]
    return data_hasil


# Fungsi buat nampilin 2 metric utama
def tampil_metric(data):
    kol1, kol2 = st.columns(2)
    total_duit = int(data["pendapatan"].sum())
    total_porsi = int(data["porsi"].sum())

    kol1.metric("Total Pendapatan", f"Rp {total_duit:,}".replace(",", "."))
    kol2.metric("Total Porsi Terjual", f"{total_porsi} porsi")


st.set_page_config(page_title="Dashboard Kantin", layout="wide")
st.title("Dashboard Penjualan Kantin")
st.write("Lihat rekap penjualan harian kantin dan coba filter di sebelah kiri.")

st.sidebar.header("Filter Data")
upload_csv = st.sidebar.file_uploader("Upload file CSV (opsional)", type="csv")

if upload_csv is not None:
    df_kantin = ambil_data(upload_csv)
elif FILE_CSV_BAWAAN.exists():
    df_kantin = ambil_data(FILE_CSV_BAWAAN)
else:
    st.error("File '2. data_kantin.csv' tidak ditemukan di folder proyek. Upload CSV lewat sidebar ya.")
    st.stop()

semua_kategori = sorted(df_kantin["kategori"].dropna().unique().tolist())
semua_hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
hari_ada = [h for h in semua_hari if h in df_kantin["hari"].dropna().unique().tolist()]

pilih_kategori = st.sidebar.multiselect(
    "Pilih Kategori",
    options=semua_kategori,
    default=semua_kategori,
)

pilih_hari = st.sidebar.multiselect(
    "Pilih Hari",
    options=hari_ada,
    default=hari_ada,
)

data_filtered = saring_data(df_kantin, pilih_kategori, pilih_hari)

if len(data_filtered) == 0:
    st.warning("Datanya kosong nih, coba pilih kategori atau hari yang lain.")
else:
    tampil_metric(data_filtered)

    tab_grafik, tab_tabel = st.tabs(["Grafik", "Tabel"])

    with tab_grafik:
        rekap_menu = data_filtered.groupby("menu", as_index=False)["pendapatan"].sum()
        st.bar_chart(rekap_menu, x="menu", y="pendapatan")

    with tab_tabel:
        st.dataframe(data_filtered, use_container_width=True)