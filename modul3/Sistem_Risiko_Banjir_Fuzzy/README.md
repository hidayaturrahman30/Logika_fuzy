# Sistem Penelitian Tingkat Risiko Banjir Berbasis Logika Fuzzy

Projek lengkap mata kuliah **Logika Fuzzy** (Praktikum 11 s/d 16) berdasarkan
**Modul 3** repositori https://github.com/ashril/logika-fuzzy/tree/main/Modul-3.

Judul proyek: **Sistem Penelitian Tingkat Risiko Banjir Berbasis Logika Fuzzy**

Metode: **Fuzzy Mamdani** dengan defuzzifikasi **Centroid**.
Bahasa pemrograman: **Python**.
Aplikasi web: **Streamlit**.
Evaluasi dataset: **Google Colab** (Jupyter Notebook).

## Deskripsi Singkat

Sistem ini menghitung estimasi tingkat risiko banjir (skor 0–100) berdasarkan tiga
variabel input:
1. Curah hujan (0–300 mm/hari)
2. Tinggi muka air sungai (0–500 cm)
3. Kondisi drainase (0–100, semakin tinggi semakin baik)

Hasil output adalah skor tingkat risiko banjir (0–100) yang dikategorikan menjadi
**Rendah**, **Sedang**, atau **Tinggi**.

> **Catatan penting:** Hasil perhitungan adalah estimasi risiko oleh sistem fuzzy
> simulasi, bukan peringatan dini atau keputusan resmi dari BMKG, BPBD, atau
> instansi berwenang. Data yang digunakan adalah data simulasi.

## Struktur Proyek

```
Sistem_Risiko_Banjir_Fuzzy/
├── Laporan_Praktikum_11-16.docx      # Laporan lengkap (Praktikum 11-16)
├── Laporan_Praktikum_11-16.pdf       # Versi PDF laporan
├── README.md                         # Berkas ini
├── requirements.txt                  # Daftar pustaka Python
├── app.py                            # Aplikasi web Streamlit
├── fuzzy_logic.py                    # Modul inferensi Fuzzy Mamdani (Core)
├── dataset.csv                       # Dataset simulasi pengamatan banjir
├── notebook/
│   └── evaluasi_dataset.ipynb        # Notebook evaluasi (Google Colab)
├── laporan/
│   └── hasil_pengujian_blackbox.csv  # Hasil pengujian Black-Box
├── grafik/
│   ├── fungsi_keanggotaan.png        # Grafik fungsi keanggotaan
│   ├── evaluasi_risiko.png           # Grafik evaluasi hasil sistem
│   └── perbandingan_risiko.png       # Grafik perbandingan aktual vs prediksi
└── presentasi/
    └── Presentasi_Praktikum_16.pptx  # Presentasi 12 slide
```

## Cara Instalasi (Lokal)

```bash
# 1. Clone/unduh proyek ini
# 2. Masuk ke folder proyek
cd Sistem_Risiko_Banjir_Fuzzy

# 3. Buat dan aktifkan virtual environment (opsional namun disarankan)
python -m venv venv
venv\Scripts\activate        # Windows
# atau
source venv/bin/activate     # Linux/macOS

# 4. Instal dependensi
pip install -r requirements.txt
```

## Cara Menjalankan Aplikasi Streamlit

```bash
streamlit run app.py
```

Buka browser dan kunjungi `http://localhost:8501`.

## Cara Menjalankan Evaluasi Dataset (Google Colab)

1. Unggah berkas `notebook/evaluasi_dataset.ipynb` ke Google Colab.
2. Unggah juga `dataset.csv` (atau biarkan notebook menghasilkan data simulasi).
3. Jalankan seluruh sel (Runtime > Run all).
4. Notebook akan mencetak tabel perbandingan, MAE, RMSE, dan menampilkan grafik.

## Fitur Aplikasi Streamlit

- Dashboard utama dengan ringkasan sistem
- Form input data pengamatan (curah hujan, tinggi muka air, drainase)
- Validasi input dan penanganan error
- Tombol hitung tingkat risiko banjir
- Hasil skor risiko (0–100) dan kategori (Rendah/Sedang/Tinggi)
- Visualisasi fungsi keanggotaan fuzzy
- Visualisasi hasil inferensi (firing strength aturan)
- Tabel riwayat perhitungan
- Ekspor data ke CSV
- Melihat dataset pengamatan
- Tampilan responsif dan modern

## Daftar Pustaka (Singkat)

- Modul 3 Logika Fuzzy, https://github.com/ashril/logika-fuzzy/tree/main/Modul-3
- scikit-fuzzy documentasi: https://pythonhosted.org/scikit-fuzzy/
- Streamlit documentasi: https://docs.streamlit.io/

## Pembuat

Projek ini disusun sebagai kelengkapan Praktikum 11–16 mata kuliah Logika Fuzzy.
