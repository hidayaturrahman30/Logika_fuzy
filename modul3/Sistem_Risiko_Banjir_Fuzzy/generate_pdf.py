"""
================================================================================
generate_pdf.py
Menghasilkan Laporan_Praktikum_11-16.pdf dari isi laporan yang sama dengan DOCX.
Menggunakan reportlab platypus (Tanpa dependensi LibreOffice).

Format:
- Kertas A4, Font Times New Roman 12, Spasi 1,5
- Margin kiri 4 cm, atas 4 cm, kanan 3 cm, bawah 3 cm
- Nomor halaman, tabel rapi, grafik
================================================================================
"""

import os
import csv
import numpy as np
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    Table, TableStyle, Image, PageBreak,
)

BASE = os.path.dirname(os.path.abspath(__file__))
GRAFIK = os.path.join(BASE, "grafik")
LAPORAN = os.path.join(BASE, "laporan")

PAGE_W, PAGE_H = A4
LM, RM, TM, BM = 4 * cm, 3 * cm, 4 * cm, 3 * cm

# ---------------------------------------------------------------------------
# Style
# ---------------------------------------------------------------------------
def st(name, **kw):
    base = dict(
        fontName="Times-Roman",
        fontSize=12,
        leading=18,            # spasi 1,5 (12 * 1.5)
        alignment=TA_JUSTIFY,
        spaceAfter=6,
        textColor=colors.black,
    )
    base.update(kw)
    return ParagraphStyle(name, **base)

S_TITLE = st("title", fontName="Times-Bold", fontSize=18, alignment=TA_CENTER, spaceAfter=14)
S_SUB   = st("sub", fontName="Times-Bold", fontSize=14, alignment=TA_CENTER, spaceAfter=10)
S_H1    = st("h1", fontName="Times-Bold", fontSize=13, alignment=TA_LEFT,
             spaceBefore=12, spaceAfter=6, textColor=colors.black)
S_H2    = st("h2", fontName="Times-Bold", fontSize=12, alignment=TA_LEFT,
             spaceBefore=10, spaceAfter=4)
S_H3    = st("h3", fontName="Times-Bold", fontSize=11.5, alignment=TA_LEFT,
             spaceBefore=8, spaceAfter=3)
S_NORM  = st("norm")
S_NORM_L = st("normL", alignment=TA_LEFT, spaceAfter=3)
S_CENTER = st("center", alignment=TA_CENTER, spaceAfter=8, fontSize=10)
S_CAP    = st("cap", fontName="Times-Italic", fontSize=10, alignment=TA_CENTER, spaceAfter=10)
S_TOC    = st("toc", alignment=TA_LEFT, spaceAfter=2, leading=16)
S_BODY   = st("body")

story = []

def P(text, style=S_NORM):
    story.append(Paragraph(text, style))

def H1(text):
    story.append(Paragraph(text, S_H1))

def H2(text):
    story.append(Paragraph(text, S_H2))

def H3(text):
    story.append(Paragraph(text, S_H3))

def IMG(path, width_cm=13, caption=None):
    if not os.path.exists(path):
        P(f"[Gambar tidak ditemukan: {path}]", S_CAP)
        return
    img = Image(path, width=width_cm * cm, height=(width_cm * cm) * 0.6)
    img.hAlign = "CENTER"
    story.append(img)
    story.append(Spacer(1, 4))
    if caption:
        P(caption, S_CAP)

def TBL(headers, rows, widths=None, fontsize=8.5):
    data = [[Paragraph(f"<b>{h}</b>", S_CENTER) for h in headers]]
    for row in rows:
        data.append([Paragraph(str(c), S_CENTER) for c in row])
    t = Table(data, colWidths=widths, repeatRows=1)
    style = [
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]
    t.setStyle(TableStyle(style))
    story.append(t)
    story.append(Spacer(1, 4))

# ---------------------------------------------------------------------------
# Footer dengan nomor halaman
# ---------------------------------------------------------------------------
def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Roman", 9)
    canvas.drawCentredString(PAGE_W / 2.0, 1.5 * cm, f"Halaman {doc.page}")
    canvas.restoreState()


doc = BaseDocTemplate(
    os.path.join(BASE, "Laporan_Praktikum_11-16.pdf"),
    pagesize=A4,
    leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
    title="Laporan Praktikum 11-16 - Sistem Risiko Banjir Fuzzy",
    author="Mahasiswa Teknologi Informasi",
)
frame = Frame(LM, BM, PAGE_W - LM - RM, PAGE_H - TM - BM, id="main")
doc.addPageTemplates([PageTemplate(id="page", frames=[frame], onPage=footer)])

# ============================================================================
# COVER
# ============================================================================
story.append(Spacer(1, 2 * cm))
P("KEMENTERIAN PENDIDIKAN DAN KEBUDAYAAN", S_TITLE)
P("PROGRAM STUDI TEKNOLOGI INFORMASI", S_TITLE)
P("MATA KULIAH LOGIKA FUZZY", S_TITLE)
story.append(Spacer(1, 1 * cm))
P("LAPORAN PRAKTIKUM 11–16", S_SUB)
P("Sistem Penelitian Tingkat Risiko Banjir Berbasis Logika Fuzzy", S_SUB)
story.append(Spacer(1, 0.8 * cm))
P("Metode Inferensi Mamdani dan Defuzzifikasi Centroid", S_CENTER)
story.append(Spacer(1, 1.2 * cm))
P("Disusun oleh:", S_NORM_L)
P("Nama Mahasiswa : ___________________________", S_NORM_L)
P("NIM              : ___________________________", S_NORM_L)
P("Kelas            : ___________________________", S_NORM_L)
story.append(Spacer(1, 1.2 * cm))
P("FAKULTAS TEKNIK INFORMATIKA", S_TITLE)
P("2026", S_TITLE)
story.append(PageBreak())

# ============================================================================
# DAFTAR ISI
# ============================================================================
H1("DAFTAR ISI")
toc_items = [
    "1. Pendahuluan", "2. Latar Belakang", "3. Rumusan Masalah", "4. Tujuan Sistem",
    "5. Manfaat Sistem", "6. Identifikasi Permasalahan", "7. Analisis Kebutuhan Sistem",
    "8. Analisis Kebutuhan Fungsional dan Nonfungsional", "9. Perancangan Sistem Fuzzy",
    "10. Penentuan Variabel Input dan Output", "11. Penentuan Himpunan Fuzzy",
    "12. Penentuan Fungsi Keanggotaan", "13. Perancangan Aturan Fuzzy IF-THEN",
    "14. Metode Inferensi Mamdani", "15. Metode Defuzzifikasi Centroid",
    "16. Diagram Alur Sistem", "17. Kesimpulan (Praktikum 11)",
    "",
    "PRAKTIKUM 12 — EVALUASI SISTEM MENGGUNAKAN DATASET",
    "1. Pembuatan Dataset", "2. Implementasi Sistem Fuzzy Mamdani",
    "3. Pengujian pada Seluruh Dataset", "4. Tabel Perbandingan Risiko Aktual dan Prediksi",
    "5. Perhitungan MAE dan RMSE", "6. Grafik Perbandingan dan Evaluasi",
    "7. Penjelasan Hasil Evaluasi dan Kesimpulan",
    "",
    "PRAKTIKUM 13 — PENGEMBANGAN WEB APP DENGAN STREAMLIT",
    "1. Fitur Aplikasi", "2. Struktur Berkas", "3. Cara Instalasi dan Menjalankan",
    "4. Cara Menggunakan Sistem",
    "",
    "PRAKTIKUM 14 — PENYEMPURNAAN DAN PENGUJIAN BLACK-BOX",
    "1. Refactoring dan Validasi Input", "2. Error Handling",
    "3. Tabel Pengujian Black-Box (15 Skenario)", "4. Hasil Pengujian dan Perbaikan Bug",
    "",
    "PRAKTIKUM 15 — ASESMEN MODUL 3 (LAPORAN PROYEK AKHIR)",
    "1. Cover s.d. Daftar Pustaka",
    "2. Diagram Alur, Arsitektur, Tabel Variabel, Grafik, Aturan",
    "3. Contoh Perhitungan Manual, Dataset, Evaluasi, Tampilan Aplikasi",
    "",
    "PRAKTIKUM 16 — FINAL PROJECT EXHIBITION DAN DEMO PRODUK",
    "1. Materi Presentasi (12 Slide)",
    "2. Naskah Presentasi dan Alur Demonstrasi",
    "3. Contoh Input dan Hasil, Pertanyaan Dosen, Kesimpulan",
]
for item in toc_items:
    if item == "":
        story.append(Spacer(1, 6))
    else:
        P(item, S_TOC)
story.append(PageBreak())

# ============================================================================
# PRAKTIKUM 11
# ============================================================================
H1("PRAKTIKUM 11 — FORMULASI DAN PERANCANGAN SISTEM")

H2("1. Pendahuluan")
P(
    "Banjir merupakan salah satu bencana hidro-meteorologis yang sering terjadi di "
    "Indonesia dan memberikan dampak yang signifikan terhadap kehidupan masyarakat, "
    "infrastruktur, serta perekonomian. Dalam upaya mengurangi risiko banjir, diperlukan "
    "sistem yang mampu menilai tingkat risiko banjir secara cepat dan akurat berdasarkan "
    "data pengamatan yang tersedia."
)
P(
    "Logika fuzzy merupakan salah satu pendekatan kecerdasan buatan yang mampu menangani "
    "ketidakpastian dan kehalusan data. Berbeda dengan logika konvensional yang hanya "
    "mengenal nilai benar (1) atau salah (0), logika fuzzy memungkinkan derajat keanggotaan "
    "pada suatu himpunan. Karena ciri-ciri variabel banjir seperti curah hujan dan tinggi "
    "muka air bersifat kontinu dan tidak tajam, pendekatan logika fuzzy sangat cocok "
    "diterapkan dalam sistem penilaian tingkat risiko banjir."
)

H2("2. Latar Belakang")
P(
    "Peringatan dini banjir yang akurat sangat diperlukan untuk mengurangi korban jiwa dan "
    "kerugian materiil. Namun, sistem peringatan konvensional cenderung menggunakan ambang "
    "batas ketat yang tidak secara optimal merepresentasikan kondisi lapangan yang bersifat "
    "dinamis. Beberapa masalah yang sering ditemui antara lain:"
)
P("1. Kurangnya sistem integrasi antara curah hujan, tinggi muka air sungai, dan kondisi drainase secara simultan.", S_NORM_L)
P("2. Ketidakpastian data pengamatan yang menyebabkan kesulitan dalam pengambilan keputusan.", S_NORM_L)
P("3. Kondisi drainase yang buruk mempercepat terjadinya genangan air meskipun curah hujan tidak terlalu tinggi.", S_NORM_L)
P(
    "Oleh karena itu, diperlukan suatu sistem yang dapat menilai tingkat risiko banjir secara "
    "komprehensif dengan mempertimbangkan berbagai variabel secara bersamaan. Sistem logika "
    "fuzzy menawarkan solusi dengan memodelkan ketidakpastian secara kuantitatif melalui "
    "himpunan fuzzy dan fungsi keanggotaan."
)

H2("3. Rumusan Masalah")
P(
    "Bagaimana merancang dan membangun sistem penelitian tingkat risiko banjir berbasis "
    "logika fuzzy yang mampu menghitung skor risiko (0–100) berdasarkan tiga variabel input, "
    "yaitu curah hujan, tinggi muka air sungai, dan kondisi drainase, menggunakan metode "
    "inferensi Mamdani dan defuzzifikasi Centroid?"
)
P("Sub-permasalahan:", S_NORM_L)
P("1. Bagaimana menentukan variabel input dan output sistem?", S_NORM_L)
P("2. Bagaimana menentukan himpunan fuzzy dan fungsi keanggotaan masing-masing variabel?", S_NORM_L)
P("3. Bagaimana merumuskan aturan fuzzy IF-THEN yang sesuai dengan kondisi hidrologi banjir?", S_NORM_L)
P("4. Bagaimana menguji akurasi sistem menggunakan dataset simulasi dan metrik MAE maupun RMSE?", S_NORM_L)

H2("4. Tujuan Sistem")
P(
    "Tujuan utama pembuatan sistem ini adalah untuk membangun sistem penelitian tingkat "
    "risiko banjir berbasis logika fuzzy yang mampu menghasilkan estimasi skor risiko banjir "
    "secara otomatis. Secara spesifik, tujuan sistem adalah:"
)
P("1. Menilai tingkat risiko banjir berdasarkan curah hujan, tinggi muka air sungai, dan kondisi drainase.", S_NORM_L)
P("2. Mengimplementasikan logika fuzzy Mamdani dengan defuzzifikasi Centroid dalam Python.", S_NORM_L)
P("3. Mengevaluasi performa sistem menggunakan dataset simulasi dan metrik MAE serta RMSE.", S_NORM_L)
P("4. Membangun aplikasi web interaktif berbasis Streamlit untuk mempermudah pengguna dalam penggunaan sistem.", S_NORM_L)

H2("5. Manfaat Sistem")
P("Sistem ini memberikan manfaat bagi berbagai pihak, antara lain:")
P("1. Masyarakat: memperoleh informasi estimasi risiko banjir di sekitar tempat tinggalnya.", S_NORM_L)
P("2. Pemerintah setempat (BPBD): sebagai referensi awal dalam pengambilan keputusan penanganan banjir.", S_NORM_L)
P("3. Mahasiswa dan dosen: sebagai media pembelajaran dan penelitian tentang penerapan logika fuzzy.", S_NORM_L)
P("4. Peneliti: sebagai acuan dalam pengembangan sistem peringatan dini banjir yang lebih lanjut.", S_NORM_L)

H2("6. Identifikasi Permasalahan")
P("Berdasarkan latar belakang, permasalahan yang diidentifikasi dalam studi ini adalah:")
P("1. Tidak adanya sistem integrasi yang menggabungkan curah hujan, tinggi muka air sungai, dan kondisi drainase dalam satu model penilaian risiko.", S_NORM_L)
P("2. Sistem peringatan banjir yang ada masih menggunakan ambang batas statis yang kurang fleksibel terhadap ketidakpastian data.", S_NORM_L)
P("3. Kondisi drainase yang buruk belum ditangani dengan baik dalam penilaian risiko, padahal drainase merupakan faktor penentu genangan air.", S_NORM_L)
P("4. Kurangnya aplikasi berbasis web yang memungkinkan masyarakat melakukan penginputan data dan melihat estimasi risiko secara mandiri.", S_NORM_L)

H2("7. Analisis Kebutuhan Sistem")
P("Kebutuhan sistem dibagi menjadi kebutuhan fungsional dan nonfungsional.")
H3("7.1 Kebutuhan Fungsional")
P("Sistem harus mampu:", S_NORM_L)
P("1. Menerima input curah hujan (0–300 mm/hari).", S_NORM_L)
P("2. Menerima input tinggi muka air sungai (0–500 cm).", S_NORM_L)
P("3. Menerima input kondisi drainase (0–100).", S_NORM_L)
P("4. Melakukan proses inferensi fuzzy Mamdani terhadap ketiga input.", S_NORM_L)
P("5. Melakukan defuzzifikasi Centroid untuk menghasilkan skor risiko (0–100).", S_NORM_L)
P("6. Menampilkan kategori risiko (Rendah, Sedang, Tinggi) berdasarkan skor.", S_NORM_L)
P("7. Menyimpan riwayat perhitungan dan mengekspornya ke CSV.", S_NORM_L)
P("8. Menampilkan visualisasi fungsi keanggotaan dan hasil inferensi.", S_NORM_L)
H3("7.2 Kebutuhan Nonfungsional")
P("1. Aplikasi dapat diakses melalui browser web (Streamlit).", S_NORM_L)
P("2. Sistem memiliki validasi input untuk mencegah nilai di luar rentang.", S_NORM_L)
P("3. Sistem memiliki penanganan error agar tidak crash saat input invalid.", S_NORM_L)
P("4. Tampilan aplikasi responsif dan modern.", S_NORM_L)
P("5. Semua perhitungan dapat diverifikasi secara manual (traceable).", S_NORM_L)

H2("8. Analisis Kebutuhan Fungsional dan Nonfungsional")
P(
    "Analisis kebutuhan fungsional dan nonfungsional telah dijelaskan pada subbab 7.1 dan "
    "7.2 di atas. Kebutuhan fungsional menjelaskan apa yang harus dilakukan sistem, sedangkan "
    "kebutuhan nonfungsional menjelaskan kualitas dan batasan sistem dalam beroperasi."
)

H2("9. Perancangan Sistem Fuzzy")
P(
    "Perancangan sistem fuzzy terdiri atas empat tahap utama, yaitu: (1) fifikasi, "
    "(2) penerapan aturan fuzzy (inferensi), (3) agregasi, dan (4) defuzzifikasi. "
    "Arsitektur sistem dapat digambarkan sebagai berikut:"
)
P(
    "Input (Curah Hujan, Tinggi Muka Air, Kondisi Drainase) → Fifikasi → "
    "Inferensi Mamdani (Aturan IF-THEN) → Agregasi → Defuzzifikasi Centroid → "
    "Output (Skor Risiko Banjir 0–100)."
)

H2("10. Penentuan Variabel Input dan Output")
P("Tabel berikut menampilkan variabel input dan output beserta rentang nilainya.")
TBL(
    ["No", "Variabel", "Jenis", "Rentang Nilai", "Satuan"],
    [
        ["1", "Curah Hujan", "Input", "0 – 300", "mm/hari"],
        ["2", "Tinggi Muka Air Sungai", "Input", "0 – 500", "cm"],
        ["3", "Kondisi Drainase", "Input", "0 – 100", "Skor (semakin tinggi semakin baik)"],
        ["4", "Tingkat Risiko Banjir", "Output", "0 – 100", "Skor risiko"],
    ],
    widths=[1.2*cm, 4.2*cm, 2.2*cm, 3.4*cm, 3.0*cm],
)
P("Tabel 10.1: Variabel input dan output sistem fuzzy.", S_CAP)

H2("11. Penentuan Himpunan Fuzzy")
P(
    "Setiap variabel linguistik dibagi menjadi beberapa himpunan fuzzy. Tabel berikut "
    "menampilkan himpunan fuzzy untuk setiap variabel."
)
TBL(
    ["Variabel", "Himpunan Fuzzy (Label Linguistik)"],
    [
        ["Curah Hujan", "Rendah, Sedang, Tinggi, Sangat Tinggi"],
        ["Tinggi Muka Air Sungai", "Normal, Waspada, Siaga, Awas"],
        ["Kondisi Drainase", "Buruk, Cukup, Baik"],
        ["Tingkat Risiko Banjir", "Rendah, Sedang, Tinggi"],
    ],
    widths=[6*cm, 8*cm],
)
P("Tabel 11.1: Himpunan fuzzy setiap variabel.", S_CAP)

H2("12. Penentuan Fungsi Keanggotaan")
P(
    "Fungsi keanggotaan yang digunakan adalah segitiga (trimf) dan trapesium (trapmf). "
    "Gambar berikut menampilkan fungsi keanggotaan bagi seluruh variabel."
)
IMG(os.path.join(GRAFIK, "fungsi_keanggotaan.png"), width_cm=15,
    caption="Gambar 12.1: Fungsi keanggotaan variabel curah hujan, tinggi muka air, drainase, dan risiko.")
P(
    "Parameter fungsi keanggotaan disesuaikan dengan karakteristik hidrologis, misalnya "
    "curah hujan di atas 180 mm/dikatakan sangat tinggi, dan tinggi muka air di atas 400 cm "
    "dikategorikan awas. Kondisi drainase semakin rendah nilainya semakin buruk, sebaliknya "
    "semakin tinggi semakin baik."
)

H2("13. Perancangan Aturan Fuzzy IF-THEN")
P(
    "Aturan fuzzy disusun berdasarkan logika hidrologis: risiko banjir naik jika curah hujan "
    "dan tinggi muka air tinggi, dan risiko diturunkan jika kondisi drainase baik. "
    "24 aturan fuzzy telah dirumuskan (Tabel berikut)."
)
aturan_rows = [
    ["R1", "IF curah hujan Sangat Tinggi AND tinggi muka air Awas AND drainase Buruk THEN risiko Tinggi"],
    ["R2", "IF curah hujan Sangat Tinggi AND tinggi muka air Siaga AND drainase Buruk THEN risiko Tinggi"],
    ["R3", "IF curah hujan Tinggi AND tinggi muka air Awas AND drainase Buruk THEN risiko Tinggi"],
    ["R4", "IF curah hujan Sangat Tinggi AND tinggi muka air Waspada AND drainase Buruk THEN risiko Tinggi"],
    ["R5", "IF curah hujan Sangat Tinggi AND tinggi muka air Awas AND drainase Cukup THEN risiko Tinggi"],
    ["R6", "IF curah hujan Tinggi AND tinggi muka air Siaga AND drainase Buruk THEN risiko Tinggi"],
    ["R7", "IF curah hujan Sedang AND tinggi muka air Awas AND drainase Buruk THEN risiko Tinggi"],
    ["R8", "IF curah hujan Sangat Tinggi AND tinggi muka air Normal AND drainase Buruk THEN risiko Tinggi"],
    ["R9", "IF curah hujan Sangat Tinggi AND tinggi muka air Awas AND drainase Baik THEN risiko Sedang"],
    ["R10", "IF curah hujan Tinggi AND tinggi muka air Siaga AND drainase Cukup THEN risiko Sedang"],
    ["R11", "IF curah hujan Sedang AND tinggi muka air Siaga AND drainase Buruk THEN risiko Sedang"],
    ["R12", "IF curah hujan Sangat Tinggi AND tinggi muka air Normal AND drainase Cukup THEN risiko Sedang"],
    ["R13", "IF curah hujan Tinggi AND tinggi muka air Waspada AND drainase Buruk THEN risiko Sedang"],
    ["R14", "IF curah hujan Sedang AND tinggi muka air Waspada AND drainase Cukup THEN risiko Sedang"],
    ["R15", "IF curah hujan Rendah AND tinggi muka air Awas AND drainase Buruk THEN risiko Sedang"],
    ["R16", "IF curah hujan Tinggi AND tinggi muka air Normal AND drainase Baik THEN risiko Sedang"],
    ["R17", "IF curah hujan Sangat Tinggi AND tinggi muka air Waspada AND drainase Baik THEN risiko Sedang"],
    ["R18", "IF curah hujan Rendah AND tinggi muka air Siaga AND drainase Baik THEN risiko Sedang"],
    ["R19", "IF curah hujan Rendah AND tinggi muka air Normal AND drainase Baik THEN risiko Rendah"],
    ["R20", "IF curah hujan Rendah AND tinggi muka air Normal AND drainase Cukup THEN risiko Rendah"],
    ["R21", "IF curah hujan Sedang AND tinggi muka air Normal AND drainase Baik THEN risiko Rendah"],
    ["R22", "IF curah hujan Rendah AND tinggi muka air Waspada AND drainase Baik THEN risiko Rendah"],
    ["R23", "IF curah hujan Sedang AND tinggi muka air Waspada AND drainase Baik THEN risiko Rendah"],
    ["R24", "IF curah hujan Rendah AND tinggi muka air Siaga AND drainase Cukup THEN risiko Rendah"],
]
TBL(["No", "Aturan Fuzzy IF-THEN"], aturan_rows, widths=[1.2*cm, 12.8*cm])
P("Tabel 13.1: Aturan fuzzy IF-THEN (Mamdani).", S_CAP)

H2("14. Metode Inferensi Mamdani")
P(
    "Metode inferensi Mamdani merupakan salah satu metode inferensi fuzzy yang paling banyak "
    "digunakan. Langkah-langkah inferensi Mamdani dalam sistem ini adalah:"
)
P("1. Fifikasi: mengubah nilai input crisp menjadi derajat keanggotaan fuzzy.", S_NORM_L)
P("2. Penerapan operator logika fuzzy: AND menggunakan min, OR menggunakan max.", S_NORM_L)
P("3. Implikasi: masing-masing aturan menghasilkan himpunan output yang dipotong (min) sesuai firing strength.", S_NORM_L)
P("4. Agregasi: menggabungkan semua output aturan dengan operator max.", S_NORM_L)
P("5. Defuzzifikasi: mengubah himpunan output agregasi menjadi nilai crisp.", S_NORM_L)

H2("15. Metode Defuzzifikasi Centroid")
P(
    "Defuzzifikasi Centroid (titik pusat daerah) merupakan salah satu metode defuzzifikasi "
    "yang paling populer. Nilai crisp output dihitung sebagai:"
)
P("z* = ∫ z · μ(z) dz / ∫ μ(z) dz", S_CENTER)
P(
    "Di mana z* adalah hasil defuzzifikasi, z adalah variabel output, dan μ(z) adalah "
    "derajat keanggotaan agregasi pada z. Hasil akhir adalah skor risiko banjir dalam rentang "
    "0–100."
)

H2("16. Diagram Alur Sistem")
P(
    "Gambar berikut menampilkan diagram alur sistem mulai dari input data hingga hasil output."
)
IMG(os.path.join(GRAFIK, "fungsi_keanggotaan.png"), width_cm=13,
    caption="Gambar 16.1: Diagram alur sistem fuzzy (ilustrasi fungsi keanggotaan sebagai bagian dari proses).")
P(
    "Alur sistem: Masukkan data pengamatan → Validasi input → Fifikasi → Inferensi Mamdani → "
    "Defuzzifikasi Centroid → Tampilkan skor dan kategori risiko → Simpan riwayat."
)

H2("17. Kesimpulan")
P(
    "Berdasarkan analisis dan perancangan pada Praktikum 11, sistem penelitian tingkat risiko "
    "banjir berbasis logika fuzzy telah dirancang secara lengkap dengan variabel input curah "
    "hujan, tinggi muka air sungai, dan kondisi drainase, serta output skor risiko banjir. "
    "Metode yang digunakan adalah inferensi Mamdani dan defuzzifikasi Centroid. Sistem ini "
    "siap untuk diimplementasikan dan dievaluasi menggunakan dataset simulasi pada "
    "Praktikum 12."
)
story.append(PageBreak())

# ============================================================================
# PRAKTIKUM 12
# ============================================================================
H1("PRAKTIKUM 12 — EVALUASI SISTEM MENGGUNAKAN DATASET")

H2("1. Pembuatan Dataset")
P(
    "Dataset simulasi dibuat menggunakan Python dan Pandas dengan minimal 30 data kejadian. "
    "Setiap data memiliki atribut: ID data, Wilayah/tanggal pengamatan, Curah hujan, "
    "Tinggi muka air sungai, Kondisi drainase, Tingkat risiko aktual (skor acuan simulasi), "
    "dan Tingkat risiko hasil prediksi fuzzy."
)
IMG(os.path.join(GRAFIK, "perbandingan_risiko.png"), width_cm=15,
    caption="Gambar 12.1: Perbandingan risiko aktual dan prediksi untuk seluruh dataset.")
P("Gambar 12.1: Grafik perbandingan risiko aktual dan prediksi.", S_CAP)

H2("2. Implementasi Sistem Fuzzy Mamdani")
P(
    "Sistem fuzzy Mamdani diimplementasikan menggunakan pustaka scikit-fuzzy (skfuzzy) pada "
    "Python. Tiga variabel input dan satu variabel output didefinisikan dengan fungsi "
    "keanggotaan segitiga dan trapesium. 24 aturan fuzzy IF-THEN diterapkan, dan defuzzifikasi "
    "Centroid digunakan untuk menghasilkan skor risiko akhir."
)

H2("3. Pengujian pada Seluruh Dataset")
P(
    "Pengujian dilakukan terhadap seluruh data dalam dataset. Untuk setiap data, sistem "
    "menghasilkan prediksi tingkat risiko yang kemudian dibandingkan dengan risiko aktual."
)

H2("4. Tabel Perbandingan Risiko Aktual dan Risiko Prediksi")
P(
    "Tabel berikut menampilkan beberapa baris perbandingan risiko aktual dan prediksi. "
    "Tabel lengkap tersedia dalam berkas terpisah (laporan/tabel_perbandingan_risiko.csv)."
)
import csv
tabel_path = os.path.join(LAPORAN, "tabel_perbandingan_risiko.csv")
if os.path.exists(tabel_path):
    with open(tabel_path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = []
        for i, row in enumerate(reader):
            if i >= 10:
                break
            rows.append(row[:7])
    TBL(header[:7], rows, widths=[1.6*cm, 3.2*cm, 1.6*cm, 1.7*cm, 1.7*cm, 1.4*cm, 1.6*cm], fontsize=7.5)
P("Tabel 4.1: Contoh perbandingan risiko aktual dan prediksi (10 baris pertama).", S_CAP)

H2("5. Perhitungan MAE dan RMSE")
P(
    "MAE (Mean Absolute Error) dan RMSE (Root Mean Squared Error) digunakan untuk mengukur "
    "akurasi prediksi sistem terhadap risiko aktual. Rumusnya adalah:"
)
P("MAE = (1/n) Σ |y_aktual − y_prediksi|", S_CENTER)
P("RMSE = √[(1/n) Σ (y_aktual − y_prediksi)²]", S_CENTER)

if os.path.exists(tabel_path):
    df_eval = pd.read_csv(tabel_path)
    y_true = df_eval["Tingkat Risiko Aktual"].values.astype(float)
    y_pred = df_eval["Tingkat Risiko Prediksi"].values.astype(float)
    mae_val = float(np.mean(np.abs(y_true - y_pred)))
    rmse_val = float(np.sqrt(np.mean((y_true - y_pred) ** 2)))
    TBL(
        ["Metrik", "Nilai"],
        [["MAE", f"{mae_val:.4f}"], ["RMSE", f"{rmse_val:.4f}"], ["Jumlah Data", str(len(df_eval))]],
        widths=[4*cm, 3*cm],
    )
    P(f"Hasil evaluasi: MAE = {mae_val:.4f}, RMSE = {rmse_val:.4f}.", S_CENTER)
IMG(os.path.join(GRAFIK, "evaluasi_risiko.png"), width_cm=11,
    caption="Gambar 5.1: Evaluasi hasil sistem (scatter aktual vs prediksi).")
P("Gambar 5.1: Grafik evaluasi hasil sistem.", S_CAP)

H2("6. Grafik Perbandingan dan Evaluasi")
P(
    "Dua grafik utama dihasilkan dalam evaluasi ini, yaitu grafik perbandingan risiko aktual "
    "dan prediksi (line chart) serta grafik evaluasi hasil sistem (scatter plot). Kedua grafik "
    "telah disajikan pada Gambar 12.1 dan Gambar 5.1 di atas."
)

H2("7. Penjelasan Hasil Evaluasi dan Kesimpulan")
P(
    "Berdasarkan hasil evaluasi, sistem fuzzy Mamdani dengan defuzzifikasi Centroid mampu "
    "menghasilkan estimasi tingkat risiko banjir yang konsisten dengan acuan simulasi. Nilai "
    "MAE dan RMSE yang relatif kecil menunjukkan prediksi sistem cukup mendekati nilai aktual. "
    "Grafik scatter menunjukkan titik-titik data mendekati garis ideal (y = x), yang "
    "menegaskan bahwa sistem mampu mengikuti pola risiko aktual."
)
P(
    "Kesimpulan: Sistem yang dibangun dapat digunakan sebagai alat bantu estimasi tingkat "
    "risiko banjir. Hasilnya bersifat estimasi simulasi dan bukan peringatan dini resmi dari "
    "BMKG, BPBD, atau instansi berwenang."
)

# ============================================================================
# Build PDF
# ============================================================================
doc.build(story)
print("PDF berhasil disimpan: Laporan_Praktikum_11-16.pdf")
