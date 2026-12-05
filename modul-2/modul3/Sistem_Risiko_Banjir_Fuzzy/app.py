"""
================================================================================
app.py
Aplikasi Web Interaktif - Sistem Penelitian Tingkat Risiko Banjir Berbasis
Logika Fuzzy (Streamlit)
Praktikum 13 & 14 | Mata Kuliah Logika Fuzzy

Menjalankan aplikasi:
    streamlit run app.py

Modul ini terpisah dari logika perhitungan (fuzzy_logic.py) sesuai ketentuan
Praktikum 14 (refactoring & pemisahan perhitungan dan tampilan).
================================================================================
"""

import os
import io
import csv
from datetime import datetime

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# Impor modul logika fuzzy (pemisahan perhitungan dan tampilan)
from fuzzy_logic import (
    curah_hujan,
    tinggi_muka_air,
    kondisi_drainase,
    tingkat_risiko,
    hitung_risiko,
    validasi_input,
    kategorikan_risiko,
)

# Modul tampilan (tema "Storm & Ocean")
from theme import (
    CUSTOM_CSS,
    HERO_HTML,
    SIDEBAR_HEADER_HTML,
    SIDEBAR_FOOTER_HTML,
    WARNA_GRAFIK,
    MATPLOTLIB_THEME,
)

# Samakan warna grafik matplotlib dengan tema aplikasi
plt.rcParams.update(MATPLOTLIB_THEME)

# ---------------------------------------------------------------------------
# Konfigurasi halaman Streamlit
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Sistem Risiko Banjir Fuzzy",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Terapkan CSS kustom (tema badai/laut + sidebar modern)
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Judul dan deskripsi singkat (hero banner)
st.markdown(HERO_HTML, unsafe_allow_html=True)
st.markdown(
    "> **Catatan:** Hasil perhitungan adalah estimasi risiko oleh sistem fuzzy "
    "simulasi, bukan peringatan dini atau keputusan resmi dari BMKG, BPBD, "
    "atau instansi berwenang. Data yang digunakan adalah data simulasi."
)

# ---------------------------------------------------------------------------
# Inisialisasi state riwayat perhitungan
# ---------------------------------------------------------------------------
if "riwayat" not in st.session_state:
    st.session_state.riwayat = []

# ---------------------------------------------------------------------------
# Sidebar : Navigasi
# ---------------------------------------------------------------------------
st.sidebar.markdown(SIDEBAR_HEADER_HTML, unsafe_allow_html=True)
pilihan_menu = st.sidebar.radio(
    "Pilih halaman:",
    [
        "🌊 Dashboard",
        "🧮 Input & Perhitungan Risiko",
        "📈 Visualisasi Fungsi Keanggotaan",
        "🕘 Riwayat Perhitungan",
        "🗂️ Dataset Pengamatan",
        "ℹ️ Tentang Sistem",
    ],
    index=0,
    label_visibility="collapsed",
)
# Hilangkan ikon dari label agar perbandingan menu tetap memakai nama halaman
menu_key = pilihan_menu.split(" ", 1)[1]
st.sidebar.markdown(SIDEBAR_FOOTER_HTML, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Fungsi bantu : plotting fungsi keanggotaan
# ---------------------------------------------------------------------------

def plot_fungsi_keanggotaan(antecedent, label_sets, judul, xlabel):
    """Menggambar fungsi keanggotaan untuk satu variabel."""
    fig, ax = plt.subplots(figsize=(8, 3.6))
    for i, nama in enumerate(label_sets):
        warna = WARNA_GRAFIK[i % len(WARNA_GRAFIK)]
        ax.plot(
            antecedent.universe,
            antecedent[nama].mf,
            label=nama,
            linewidth=2.4,
            color=warna,
        )
        ax.fill_between(antecedent.universe, antecedent[nama].mf, alpha=0.10, color=warna)
    ax.set_title(judul, fontsize=12, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Derajat Keanggotaan")
    ax.set_ylim(0, 1.05)
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(loc="best", fontsize=9)
    fig.tight_layout()
    return fig


def plot_inferensi(alpha_rules):
    """Menggambar bar chart firing strength (alpha) setiap aturan yang aktif."""
    if not alpha_rules:
        return None
    fig, ax = plt.subplots(figsize=(8, 3.4))
    labels = [r["label"] for r in alpha_rules]
    values = [r["alpha"] for r in alpha_rules]
    warna = ["#22d3ee" if v < 0.5 else "#fb7185" for v in values]
    bars = ax.barh(labels, values, color=warna)
    ax.set_xlabel("Firing Strength (α)")
    ax.set_title("Aturan Fuzzy yang Aktif (Inferensi Mamdani)", fontsize=12, fontweight="bold")
    ax.set_xlim(0, 1.05)
    ax.grid(axis="x", linestyle="--", alpha=0.5)
    for bar, v in zip(bars, values):
        ax.text(v + 0.02, bar.get_y() + bar.get_height() / 2,
                f"{v:.3f}", va="center", fontsize=9)
    fig.tight_layout()
    return fig


# ---------------------------------------------------------------------------
# Halaman : Dashboard
# ---------------------------------------------------------------------------
if menu_key == "Dashboard":
    st.subheader("Dashboard Utama")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Variabel Input", "3", help="Curah hujan, Tinggi muka air, Kondisi drainase")
    with col2:
        st.metric("Variabel Output", "1", help="Tingkat risiko banjir (0-100)")
    with col3:
        st.metric("Metode Inferensi", "Mamdani", help="Defuzzifikasi Centroid")

    st.markdown("---")
    st.markdown("### Ringkasan Variabel Fuzzy")
    st.markdown(
        "- **Curah hujan** (0–300 mm/hari): Rendah, Sedang, Tinggi, Sangat Tinggi"
    )
    st.markdown(
        "- **Tinggi muka air sungai** (0–500 cm): Normal, Waspada, Siaga, Awas"
    )
    st.markdown(
        "- **Kondisi drainase** (0–100, semakin tinggi semakin baik): Buruk, Cukup, Baik"
    )
    st.markdown(
        "- **Tingkat risiko banjir** (0–100): Rendah, Sedang, Tinggi"
    )

    st.markdown("---")
    st.markdown("### Langkah Penggunaan Singkat")
    st.markdown(
        "1. Pilih menu **Input & Perhitungan Risiko** di sidebar.\n"
        "2. Masukkan nilai curah hujan, tinggi muka air sungai, dan kondisi drainase.\n"
        "3. Klik tombol **Hitung Tingkat Risiko Banjir**.\n"
        "4. Lihat hasil skor risiko dan kategorinya.\n"
        "5. Lihat visualisasi fungsi keanggotaan dan hasil inferensi.\n"
        "6. Riwayat perhitungan disimpan otomatis dan dapat diekspor ke CSV."
    )
    st.info(
        "Jumlah riwayat perhitungan saat ini: "
        f"{len(st.session_state.riwayat)} kali."
    )

# ---------------------------------------------------------------------------
# Halaman : Input & Perhitungan Risiko
# ---------------------------------------------------------------------------
elif menu_key == "Input & Perhitungan Risiko":
    st.subheader("Form Input Data Pengamatan")

    with st.form("form_input", clear_on_submit=False):
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            ch = st.number_input(
                "Curah hujan (mm/hari)",
                min_value=0.0,
                max_value=300.0,
                value=100.0,
                step=1.0,
                help="Rentang valid: 0 – 300 mm/hari",
            )
        with col_b:
            tma = st.number_input(
                "Tinggi muka air sungai (cm)",
                min_value=0.0,
                max_value=500.0,
                value=200.0,
                step=1.0,
                help="Rentang valid: 0 – 500 cm",
            )
        with col_c:
            kd = st.number_input(
                "Kondisi drainase (0–100)",
                min_value=0.0,
                max_value=100.0,
                value=50.0,
                step=1.0,
                help="Semakin tinggi nilainya, semakin baik drainasenya",
            )
        submitted = st.form_submit_button("Hitung Tingkat Risiko Banjir")

    if submitted:
        # Validasi input (Praktikum 14)
        is_valid, pesan_error = validasi_input(ch, tma, kd)
        if not is_valid:
            st.error(f"Input tidak valid: {pesan_error}")
        else:
            # Perhitungan fuzzy (memisahkan perhitungan dari tampilan)
            hasil = hitung_risiko(ch, tma, kd)

            if not hasil["valid"]:
                st.error(f"Terjadi kesalahan perhitungan: {hasil['pesan_error']}")
            else:
                # Tampilkan hasil utama
                st.success("Perhitungan berhasil dilakukan!")
                res_col1, res_col2 = st.columns(2)
                with res_col1:
                    st.metric("Skor Tingkat Risiko Banjir", f"{hasil['skor']} / 100")
                with res_col2:
                    kat = hasil["kategori"]
                    warna_kategori = {"Rendah": "🟢", "Sedang": "🟡", "Tinggi": "🔴"}
                    st.metric(
                        "Kategori Risiko",
                        f"{warna_kategori.get(kat, '')} {kat}",
                    )

                # Simpan ke riwayat (session state)
                entri = {
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "curah_hujan": ch,
                    "tinggi_muka_air": tma,
                    "kondisi_drainase": kd,
                    "skor": hasil["skor"],
                    "kategori": hasil["kategori"],
                }
                st.session_state.riwayat.append(entri)

                # Visualisasi inferensi (firing strength aturan)
                st.markdown("### Hasil Inferensi (Aturan Fuzzy yang Aktif)")
                fig_infer = plot_inferensi(hasil["alpha_rules"])
                if fig_infer:
                    st.pyplot(fig_infer)
                else:
                    st.info("Tidak ada aturan fuzzy yang teraktivasi untuk input ini.")

                # Detail keanggotaan output
                st.markdown("### Derajat Keanggotaan Output")
                detail = hasil["detail"]
                dc1, dc2, dc3 = st.columns(3)
                with dc1:
                    st.metric("Rendah", f"{detail.get('Rendah', 0):.3f}")
                with dc2:
                    st.metric("Sedang", f"{detail.get('Sedang', 0):.3f}")
                with dc3:
                    st.metric("Tinggi", f"{detail.get('Tinggi', 0):.3f}")

# ---------------------------------------------------------------------------
# Halaman : Visualisasi Fungsi Keanggotaan
# ---------------------------------------------------------------------------
elif menu_key == "Visualisasi Fungsi Keanggotaan":
    st.subheader("Visualisasi Fungsi Keanggotaan Fuzzy")

    st.markdown("#### Curah hujan (mm/hari)")
    fig_ch = plot_fungsi_keanggotaan(
        curah_hujan,
        ["Rendah", "Sedang", "Tinggi", "Sangat Tinggi"],
        "Fungsi Keanggotaan Curah Hujan",
        "Curah hujan (mm/hari)",
    )
    st.pyplot(fig_ch)

    st.markdown("#### Tinggi muka air sungai (cm)")
    fig_tma = plot_fungsi_keanggotaan(
        tinggi_muka_air,
        ["Normal", "Waspada", "Siaga", "Awas"],
        "Fungsi Keanggotaan Tinggi Muka Air Sungai",
        "Tinggi muka air (cm)",
    )
    st.pyplot(fig_tma)

    st.markdown("#### Kondisi drainase (0–100, semakin tinggi semakin baik)")
    fig_kd = plot_fungsi_keanggotaan(
        kondisi_drainase,
        ["Buruk", "Cukup", "Baik"],
        "Fungsi Keanggotaan Kondisi Drainase",
        "Skor kondisi drainase",
    )
    st.pyplot(fig_kd)

    st.markdown("#### Tingkat risiko banjir (0–100)")
    fig_risiko = plot_fungsi_keanggotaan(
        tingkat_risiko,
        ["Rendah", "Sedang", "Tinggi"],
        "Fungsi Keanggotaan Tingkat Risiko Banjir",
        "Skor risiko (0–100)",
    )
    st.pyplot(fig_risiko)

# ---------------------------------------------------------------------------
# Halaman : Riwayat Perhitungan
# ---------------------------------------------------------------------------
elif menu_key == "Riwayat Perhitungan":
    st.subheader("Tabel Riwayat Perhitungan")

    if len(st.session_state.riwayat) == 0:
        st.info("Belum ada riwayat perhitungan. Silakan hitung risiko terlebih dahulu.")
    else:
        df_riwayat = pd.DataFrame(st.session_state.riwayat)
        st.dataframe(df_riwayat, use_container_width=True)

        # Fitur ekspor data ke CSV (Praktikum 13 fitur 12)
        csv_buffer = io.StringIO()
        df_riwayat.to_csv(csv_buffer, index=False)
        st.download_button(
            label="Ekspor Riwayat ke CSV",
            data=csv_buffer.getvalue(),
            file_name="riwayat_perhitungan_risiko_banjir.csv",
            mime="text/csv",
        )

# ---------------------------------------------------------------------------
# Halaman : Dataset Pengamatan
# ---------------------------------------------------------------------------
elif menu_key == "Dataset Pengamatan":
    st.subheader("Dataset Pengamatan Banjir (Simulasi)")

    path_dataset = os.path.join(os.path.dirname(__file__), "dataset.csv")
    if os.path.exists(path_dataset):
        df_dataset = pd.read_csv(path_dataset)
        st.dataframe(df_dataset, use_container_width=True)
        st.caption(f"Jumlah data: {len(df_dataset)} baris")

        csv_buffer = io.StringIO()
        df_dataset.to_csv(csv_buffer, index=False)
        st.download_button(
            label="Ekspor Dataset ke CSV",
            data=csv_buffer.getvalue(),
            file_name="dataset_pengamatan_banjir.csv",
            mime="text/csv",
        )
    else:
        st.warning("Berkas dataset.csv tidak ditemukan di direktori proyek.")

# ---------------------------------------------------------------------------
# Halaman : Tentang Sistem
# ---------------------------------------------------------------------------
elif menu_key == "Tentang Sistem":
    st.subheader("Tentang Sistem")
    st.markdown(
        """
        **Judul:** Sistem Penelitian Tingkat Risiko Banjir Berbasis Logika Fuzzy

        **Mata Kuliah:** Logika Fuzzy (Praktikum 11 – 16)

        **Metode:** Inferensi Fuzzy Mamdani, Defuzzifikasi Centroid

        **Variabel Input:**
        - Curah hujan (0 – 300 mm/hari)
        - Tinggi muka air sungai (0 – 500 cm)
        - Kondisi drainase (0 – 100, semakin tinggi semakin baik)

        **Variabel Output:**
        - Tingkat risiko banjir (0 – 100)

        **Teknologi:** Python, scikit-fuzzy, Streamlit, Pandas, Matplotlib

        > Disclaimer: Hasil estimasi risiko bukan peringatan dini atau keputusan
        > resmi dari BMKG, BPBD, atau instansi berwenang.
        """
    )

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown("---")
st.caption(
    "Sistem Penelitian Tingkat Risiko Banjir Berbasis Logika Fuzzy | "
    "Praktikum 11–16 | Mata Kuliah Logika Fuzzy"
)