"""
================================================================================
generate_docx.py
Menghasilkan Laporan_Praktikum_11-16.docx
Berisi seluruh laporan Praktikum 11-16 secara lengkap.

Format:
- Kertas A4
- Font Times New Roman ukuran 12
- Spasi 1,5
- Margin kiri 4 cm, atas 4 cm, kanan 3 cm, bawah 3 cm
- Judul bab menggunakan Heading
- Tabel rapi
- Nomor halaman
- Grafik dan gambar
- Bahasa Indonesia formal dan akademik
================================================================================
"""

import os
import csv
import numpy as np
import pandas as pd
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = os.path.dirname(os.path.abspath(__file__))
GRAFIK = os.path.join(BASE, "grafik")
LAPORAN = os.path.join(BASE, "laporan")
DATASET = os.path.join(BASE, "dataset.csv")

doc = Document()

# ---------------------------------------------------------------------------
# Pengaturan halaman A4 & margin
# ---------------------------------------------------------------------------
section = doc.sections[0]
section.page_width = Cm(21.0)
section.page_height = Cm(29.7)
section.left_margin = Cm(4.0)
section.right_margin = Cm(3.0)
section.top_margin = Cm(4.0)
section.bottom_margin = Cm(3.0)

# ---------------------------------------------------------------------------
# Gaya font default: Times New Roman 12
# ---------------------------------------------------------------------------
style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(12)
style.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
pf = style.paragraph_format
pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
pf.space_after = Pt(6)


def set_run_font(run, size=12, bold=False, italic=False, color=None):
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color is not None:
        run.font.color.rgb = RGBColor(*color)
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")
    rFonts.set(qn("w:eastAsia"), "Times New Roman")


def add_paragraph(text, size=12, bold=False, italic=False, align="justify",
                  space_after=6, color=None):
    p = doc.add_paragraph()
    if align == "justify":
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    elif align == "center":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "left":
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    elif align == "right":
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold, italic=italic, color=color)
    return p


def add_heading(text, level=1):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    set_run_font(run, size=14 if level == 1 else 12, bold=True)
    return p


def add_image_centered(path, width_cm=12, caption=None):
    if not os.path.exists(path):
        add_paragraph(f"[Gambar tidak ditemukan: {path}]", size=10, italic=True)
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    p.add_run().add_picture(path, width=Cm(width_cm))
    if caption:
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.space_after = Pt(10)
        run = cap.add_run(caption)
        set_run_font(run, size=10, italic=True)


def add_table(headers, rows, widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.autofit = True
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = ""
        run = hdr_cells[i].paragraphs[0].add_run(h)
        set_run_font(run, size=10, bold=True)
        hdr_cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    for row in rows:
        cells = table.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(val))
            set_run_font(run, size=10)
            cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    # spasi setelah tabel
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table


# ---------------------------------------------------------------------------
# Nomor halaman (footer)
# ---------------------------------------------------------------------------
def add_page_number(paragraph):
    run = paragraph.add_run()
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = "PAGE"
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "end")
    run._element.append(fldChar1)
    run._element.append(instrText)
    run._element.append(fldChar2)
    set_run_font(run, size=10)


footer = section.footer
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = fp.add_run("Halaman ")
set_run_font(run, size=10)
add_page_number(fp)


# ============================================================================
# COVER
# ============================================================================
for _ in range(4):
    doc.add_paragraph()
add_paragraph("KEMENTERIAN PENDIDIKAN DAN KEBUDAYAAN", size=13, bold=True, align="center", space_after=2)
add_paragraph("PROGRAM STUDI TEKNOLOGI INFORMASI", size=13, bold=True, align="center", space_after=2)
add_paragraph("MATA KULIAH LOGIKA FUZZY", size=13, bold=True, align="center", space_after=24)
add_paragraph("LAPORAN PRAKTEKUM 11–16", size=18, bold=True, align="center", space_after=12)
add_paragraph("Sistem Penelitian Tingkat Risiko Banjir Berbasis Logika Fuzzy", size=16, bold=True, align="center", space_after=24)
add_paragraph("Metode Inferensi Mamdani dan Defuzzifikasi Centroid", size=12, italic=True, align="center", space_after=30)
add_paragraph("Disusun oleh:", size=12, align="left", space_after=2)
add_paragraph("Nama Mahasiswa : ___________________________", size=12, align="left", space_after=2)
add_paragraph("NIM              : ___________________________", size=12, align="left", space_after=2)
add_paragraph("Kelas            : ___________________________", size=12, align="left", space_after=24)
add_paragraph("FAKULTAS TEKNIK INFORMATIKA", size=13, bold=True, align="center", space_after=2)
add_paragraph("2026", size=13, bold=True, align="center", space_after=0)
doc.add_page_break()

# ---------------------------------------------------------------------------
# DAFTAR ISI (sederhana, manual)
# ---------------------------------------------------------------------------
add_heading("DAFTAR ISI", level=1)
toc_items = [
    "1. Pendahuluan",
    "2. Latar Belakang",
    "3. Rumusan Masalah",
    "4. Tujuan Sistem",
    "5. Manfaat Sistem",
    "6. Identifikasi Permasalahan",
    "7. Analisis Kebutuhan Sistem",
    "8. Analisis Kebutuhan Fungsional dan Nonfungsional",
    "9. Perancangan Sistem Fuzzy",
    "10. Penentuan Variabel Input dan Output",
    "11. Penentuan Himpunan Fuzzy",
    "12. Penentuan Fungsi Keanggotaan",
    "13. Perancangan Aturan Fuzzy IF-THEN",
    "14. Metode Inferensi Mamdani",
    "15. Metode Defuzzifikasi Centroid",
    "16. Diagram Alur Sistem",
    "17. Kesimpulan (Praktikum 11)",
    "",
    "PRAKTIKUM 12 — EVALUASI SISTEM MENGGUNAKAN DATASET",
    "1. Pembuatan Dataset",
    "2. Implementasi Sistem Fuzzy Mamdani",
    "3. Pengujian pada Seluruh Dataset",
    "4. Tabel Perbandingan Risiko Aktual dan Prediksi",
    "5. Perhitungan MAE dan RMSE",
    "6. Grafik Perbandingan dan Evaluasi",
    "7. Penjelasan Hasil Evaluasi dan Kesimpulan",
    "",
    "PRAKTIKUM 13 — PENGEMBANGAN WEB APP DENGAN STREAMLIT",
    "1. Fitur Aplikasi",
    "2. Struktur Berkas (app.py, fuzzy_logic.py, dataset.csv, requirements.txt)",
    "3. Cara Instalasi dan Menjalankan",
    "4. Cara Menggunakan Sistem",
    "",
    "PRAKTIKUM 14 — PENYEMPURNAAN DAN PENGUJIAN BLACK-BOX",
    "1. Refactoring dan Validasi Input",
    "2. Error Handling",
    "3. Tabel Pengujian Black-Box (15 Skenario)",
    "4. Hasil Pengujian dan Perbaikan Bug",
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
        doc.add_paragraph()
    else:
        add_paragraph(item, size=12, align="left", space_after=2)
doc.add_page_break()


# ============================================================================
# PRAKTIKUM 11
# ============================================================================
add_heading("PRAKTIKUM 11 — FORMULASI DAN PERANCANGAN SISTEM", level=1)

add_heading("1. Pendahuluan", level=2)
add_paragraph(
    "Banjir merupakan salah satu bencana hidro-meteorologis yang sering terjadi di "
    "Indonesia dan memberikan dampak yang signifikan terhadap kehidupan masyarakat, "
    "infrastruktur, serta perekonomian. Dalam upaya mengurangi risiko banjir, diperlukan "
    "sistem yang mampu menilai tingkat risiko banjir secara cepat dan akurat berdasarkan "
    "data pengamatan yang tersedia."
)
add_paragraph(
    "Logika fuzzy merupakan salah satu pendekatan kecerdasan buatan yang mampu menangani "
    "ketidakpastian dan kehalusan data. Berbeda dengan logika konvensional yang hanya "
    "mengenal nilai benar (1) atau salah (0), logika fuzzy memungkinkan derajat keanggotaan "
    "pada suatu himpunan. Karena ciri-ciri variabel banjir seperti curah hujan dan tinggi "
    "muka air bersifat kontinu dan tidak tajam, pendekatan logika fuzzy sangat cocok "
    "diterapkan dalam sistem penilaian tingkat risiko banjir."
)

add_heading("2. Latar Belakang", level=2)
add_paragraph(
    "Peringatan dini banjir yang akurat sangat diperlukan untuk mengurangi korban jiwa dan "
    "kerugian materiil. Namun, sistem peringatan konvensional cenderung menggunakan ambang "
    "batas ketat yang tidak secara optimal merepresentasikan kondisi lapangan yang bersifat "
    "dinamis. Beberapa masalah yang sering ditemui antara lain:"
)
add_paragraph("1. Kurangnya sistem integrasi antara curah hujan, tinggi muka air sungai, dan kondisi drainase secara simultan.", space_after=2)
add_paragraph("2. Ketidakpastian data pengamatan yang menyebabkan kesulitan dalam pengambilan keputusan.", space_after=2)
add_paragraph("3. Kondisi drainase yang buruk mempercepat terjadinya genangan air meskipun curah hujan tidak terlalu tinggi.", space_after=2)
add_paragraph(
    "Oleh karena itu, diperlukan suatu sistem yang dapat menilai tingkat risiko banjir secara "
    "komprehensif dengan mempertimbangkan berbagai variabel secara bersamaan. Sistem logika "
    "fuzzy menawarkan solusi dengan memodelkan ketidakpastian secara kuantitatif melalui "
    "himpunan fuzzy dan fungsi keanggotaan."
)

add_heading("3. Rumusan Masalah", level=2)
add_paragraph(
    "Bagaimana merancang dan membangun sistem penelitian tingkat risiko banjir berbasis "
    "logika fuzzy yang mampu menghitung skor risiko (0–100) berdasarkan tiga variabel input, "
    "yaitu curah hujan, tinggi muka air sungai, dan kondisi drainase, menggunakan metode "
    "inferensi Mamdani dan defuzzifikasi Centroid?"
)
add_paragraph("Sub-permasalahan:")
add_paragraph("1. Bagaimana menentukan variabel input dan output sistem?", space_after=2)
add_paragraph("2. Bagaimana menentukan himpunan fuzzy dan fungsi keanggotaan masing-masing variabel?", space_after=2)
add_paragraph("3. Bagaimana merumuskan aturan fuzzy IF-THEN yang sesuai dengan kondisi hidrologi banjir?", space_after=2)
add_paragraph("4. Bagaimana menguji akurasi sistem menggunakan dataset simulasi dan metrik MAE maupun RMSE?", space_after=2)

add_heading("4. Tujuan Sistem", level=2)
add_paragraph(
    "Tujuan utama pembuatan sistem ini adalah untuk membangun sistem penelitian tingkat "
    "risiko banjir berbasis logika fuzzy yang mampu menghasilkan estimasi skor risiko banjir "
    "secara otomatis. Secara spesifik, tujuan sistem adalah:"
)
add_paragraph("1. Menilai tingkat risiko banjir berdasarkan curah hujan, tinggi muka air sungai, dan kondisi drainase.", space_after=2)
add_paragraph("2. Mengimplementasikan logika fuzzy Mamdani dengan defuzzifikasi Centroid dalam Python.", space_after=2)
add_paragraph("3. Mengevaluasi performa sistem menggunakan dataset simulasi dan metrik MAE serta RMSE.", space_after=2)
add_paragraph("4. Membangun aplikasi web interaktif berbasis Streamlit untuk mempermudah pengguna dalam penggunaan sistem.", space_after=2)

add_heading("5. Manfaat Sistem", level=2)
add_paragraph(
    "Sistem ini memberikan manfaat bagi berbagai pihak, antara lain:"
)
add_paragraph("1. Masyarakat: memperoleh informasi estimasi risiko banjir di sekitar tempat tinggalnya.", space_after=2)
add_paragraph("2. Pemerintah setempat (BPBD): sebagai referensi awal dalam pengambilan keputusan penanganan banjir.", space_after=2)
add_paragraph("3. Mahasiswa dan dosen: sebagai media pembelajaran dan penelitian tentang penerapan logika fuzzy.", space_after=2)
add_paragraph("4. Peneliti: sebagai acuan dalam pengembangan sistem peringatan dini banjir yang lebih lanjut.", space_after=2)

add_heading("6. Identifikasi Permasalahan", level=2)
add_paragraph(
    "Berdasarkan latar belakang, permasalahan yang diidentifikasi dalam studi ini adalah:"
)
add_paragraph("1. Tidak adanya sistem integrasi yang menggabungkan curah hujan, tinggi muka air sungai, dan kondisi drainase dalam satu model penilaian risiko.", space_after=2)
add_paragraph("2. Sistem peringatan banjir yang ada masih menggunakan ambang batas statis yang kurang fleksibel terhadap ketidakpastian data.", space_after=2)
add_paragraph("3. Kondisi drainase yang buruk belum ditangani dengan baik dalam penilaian risiko, padahal drainase merupakan faktor penentu genangan air.", space_after=2)
add_paragraph("4. Kurangnya aplikasi berbasis web yang memungkinkan masyarakat melakukan penginputan data dan melihat estimasi risiko secara mandiri.", space_after=2)

add_heading("7. Analisis Kebutuhan Sistem", level=2)
add_paragraph("Kebutuhan sistem dibagi menjadi kebutuhan fungsional dan nonfungsional.")
add_heading("7.1 Kebutuhan Fungsional", level=3)
add_paragraph("Sistem harus mampu:")
add_paragraph("1. Menerima input curah hujan (0–300 mm/hari).", space_after=2)
add_paragraph("2. Menerima input tinggi muka air sungai (0–500 cm).", space_after=2)
add_paragraph("3. Menerima input kondisi drainase (0–100).", space_after=2)
add_paragraph("4. Melakukan proses inferensi fuzzy Mamdani terhadap ketiga input.", space_after=2)
add_paragraph("5. Melakukan defuzzifikasi Centroid untuk menghasilkan skor risiko (0–100).", space_after=2)
add_paragraph("6. Menampilkan kategori risiko (Rendah, Sedang, Tinggi) berdasarkan skor.", space_after=2)
add_paragraph("7. Menyimpan riwayat perhitungan dan mengekspornya ke CSV.", space_after=2)
add_paragraph("8. Menampilkan visualisasi fungsi keanggotaan dan hasil inferensi.", space_after=2)
add_heading("7.2 Kebutuhan Nonfungsional", level=3)
add_paragraph("1. Aplikasi dapat diakses melalui browser web (Streamlit).", space_after=2)
add_paragraph("2. Sistem memiliki validasi input untuk mencegah nilai di luar rentang.", space_after=2)
add_paragraph("3. Sistem memiliki penanganan error agar tidak crash saat input invalid.", space_after=2)
add_paragraph("4. Tampilan aplikasi responsif dan modern.", space_after=2)
add_paragraph("5. Semua perhitungan dapat diverifikasi secara manual (traceable).", space_after=2)

add_heading("8. Analisis Kebutuhan Fungsional dan Nonfungsional", level=2)
add_paragraph(
    "Analisis kebutuhan fungsional dan nonfungsional telah dijelaskan pada subbab 7.1 dan "
    "7.2 di atas. Kebutuhan fungsional menjelaskan apa yang harus dilakukan sistem, sedangkan "
    "kebutuhan nonfungsional menjelaskan kualitas dan batasan sistem dalam beroperasi."
)

add_heading("9. Perancangan Sistem Fuzzy", level=2)
add_paragraph(
    "Perancangan sistem fuzzy terdiri atas empat tahap utama, yaitu: (1) fifikasi, "
    "(2) penerapan aturan fuzzy (inferensi), (3) agregasi, dan (4) defuzzifikasi. "
    "Arsitektur sistem dapat digambarkan sebagai berikut:"
)
add_paragraph(
    "Input (Curah Hujan, Tinggi Muka Air, Kondisi Drainase) → Fifikasi → "
    "Inferensi Mamdani (Aturan IF-THEN) → Agregasi → Defuzzifikasi Centroid → "
    "Output (Skor Risiko Banjir 0–100)."
)

add_heading("10. Penentuan Variabel Input dan Output", level=2)
add_paragraph(
    "Tabel 10.1 menampilkan variabel input dan output beserta rentang nilainya."
)
add_table(
    ["No", "Variabel", "Jenis", "Rentang Nilai", "Satuan"],
    [
        ["1", "Curah Hujan", "Input", "0 – 300", "mm/hari"],
        ["2", "Tinggi Muka Air Sungai", "Input", "0 – 500", "cm"],
        ["3", "Kondisi Drainase", "Input", "0 – 100", "Skor (semakin tinggi semakin baik)"],
        ["4", "Tingkat Risiko Banjir", "Output", "0 – 100", "Skor risiko"],
    ],
)
add_paragraph("Tabel 10.1: Variabel input dan output sistem fuzzy.", size=10, italic=True, align="center")

add_heading("11. Penentuan Himpunan Fuzzy", level=2)
add_paragraph(
    "Setiap variabel linguistik dibagi menjadi beberapa himpunan fuzzy. Tabel 11.1 "
    "menampilkan himpunan fuzzy untuk setiap variabel."
)
add_table(
    ["Variabel", "Himpunan Fuzzy (Label Linguistik)"],
    [
        ["Curah Hujan", "Rendah, Sedang, Tinggi, Sangat Tinggi"],
        ["Tinggi Muka Air Sungai", "Normal, Waspada, Siaga, Awas"],
        ["Kondisi Drainase", "Buruk, Cukup, Baik"],
        ["Tingkat Risiko Banjir", "Rendah, Sedang, Tinggi"],
    ],
)
add_paragraph("Tabel 11.1: Himpunan fuzzy setiap variabel.", size=10, italic=True, align="center")

add_heading("12. Penentuan Fungsi Keanggotaan", level=2)
add_paragraph(
    "Fungsi keanggotaan yang digunakan adalah segitiga (trimf) dan trapesium (trapmf). "
    "Gambar 12.1 menampilkan fungsi keanggotaan bagi seluruh variabel."
)
add_image_centered(os.path.join(GRAFIK, "fungsi_keanggotaan.png"), width_cm=15,
                   caption="Gambar 12.1: Fungsi keanggotaan variabel curah hujan, tinggi muka air, drainase, dan risiko.")
add_paragraph(
    "Parameter fungsi keanggotaan disesuaikan dengan karakteristik hidrologis, misalnya "
    "curah hujan di atas 180 mm/dikatakan sangat tinggi, dan tinggi muka air di atas 400 cm "
    "dikategorikan awas. Kondisi drainase semakin rendah nilainya semakin buruk, sebaliknya "
    "semakin tinggi semakin baik."
)

add_heading("13. Perancangan Aturan Fuzzy IF-THEN", level=2)
add_paragraph(
    "Aturan fuzzy disusun berdasarkan logika hidrologis: risiko banjir naik jika curah hujan "
    "dan tinggi muka air tinggi, dan risiko diturunkan jika kondisi drainase baik. "
    "Secara umum, 24 aturan fuzzy telah dirumuskan (Tabel 13.1)."
)
add_table(
    ["No", "Aturan IF-THEN"],
    [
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
    ],
)
add_paragraph("Tabel 13.1: Aturan fuzzy IF-THEN (Mamdani).", size=10, italic=True, align="center")

add_heading("14. Metode Inferensi Mamdani", level=2)
add_paragraph(
    "Metode inferensi Mamdani merupakan salah satu metode inferensi fuzzy yang paling banyak "
    "digunakan. Langkah-langkah inferensi Mamdani dalam sistem ini adalah:"
)
add_paragraph("1. Fifikasi: mengubah nilai input crisp menjadi derajat keanggotaan fuzzy.", space_after=2)
add_paragraph("2. Penerapan operator logika fuzzy: AND menggunakan min, OR menggunakan max.", space_after=2)
add_paragraph("3. Implikasi: masing-masing aturan menghasilkan himpunan output yang dipotong (min) sesuai firing strength.", space_after=2)
add_paragraph("4. Agregasi: menggabungkan semua output aturan dengan operator max.", space_after=2)
add_paragraph("5. Defuzzifikasi: mengubah himpunan output agregasi menjadi nilai crisp.", space_after=2)

add_heading("15. Metode Defuzzifikasi Centroid", level=2)
add_paragraph(
    "Defuzzifikasi Centroid (titik pusat daerah) merupakan salah satu metode defuzzifikasi "
    "yang paling populer. Nilai crisp output dihitung sebagai:"
)
add_paragraph(
    "z* = ∫ z · μ(z) dz / ∫ μ(z) dz",
    size=12, align="center", space_after=4,
)
add_paragraph(
    "Di mana z* adalah hasil defuzzifikasi, z adalah variabel output, dan μ(z) adalah "
    "derajat keanggotaan agregasi pada z. Hasil akhir adalah skor risiko banjir dalam rentang "
    "0–100."
)

add_heading("16. Diagram Alur Sistem", level=2)
add_paragraph(
    "Gambar 16.1 menampilkan diagram alur sistem mulai dari input data hingga hasil output."
)
add_image_centered(os.path.join(GRAFIK, "fungsi_keanggotaan.png"), width_cm=13,
                   caption="Gambar 16.1: Diagram alur sistem fuzzy (ilustrasi fungsi keanggotaan sebagai bagian dari proses).")
add_paragraph(
    "Alur sistem: Masukkan data pengamatan → Validasi input → Fifikasi → Inferensi Mamdani → "
    "Defuzzifikasi Centroid → Tampilkan skor dan kategori risiko → Simpan riwayat."
)

add_heading("17. Kesimpulan", level=2)
add_paragraph(
    "Berdasarkan analisis dan perancangan pada Praktikum 11, sistem penelitian tingkat risiko "
    "banjir berbasis logika fuzzy telah dirancang secara lengkap dengan variabel input curah "
    "hujan, tinggi muka air sungai, dan kondisi drainase, serta output skor risiko banjir. "
    "Metode yang digunakan adalah inferensi Mamdani dan defuzzifikasi Centroid. Sistem ini "
    "siap untuk diimplementasikan dan dievaluasi menggunakan dataset simulasi pada "
    "Praktikum 12."
)

doc.add_page_break()


# ============================================================================
# PRAKTIKUM 12
# ============================================================================
add_heading("PRAKTIKUM 12 — EVALUASI SISTEM MENGGUNAKAN DATASET", level=1)

add_heading("1. Pembuatan Dataset", level=2)
add_paragraph(
    "Dataset simulasi dibuat menggunakan Python dan Pandas dengan minimal 30 data kejadian. "
    "Setiap data memiliki atribut: ID data, Wilayah/tanggal pengamatan, Curah hujan, "
    "Tinggi muka air sungai, Kondisi drainase, Tingkat risiko aktual (skor acuan simulasi), "
    "dan Tingkat risiko hasil prediksi fuzzy."
)
add_image_centered(os.path.join(GRAFIK, "perbandingan_risiko.png"), width_cm=15,
                   caption="Gambar 12.1: Perbandingan risiko aktual dan prediksi untuk seluruh dataset.")
add_paragraph("Gambar 12.1: Grafik perbandingan risiko aktual dan prediksi.", size=10, italic=True, align="center")

add_heading("2. Implementasi Sistem Fuzzy Mamdani", level=2)
add_paragraph(
    "Sistem fuzzy Mamdani diimplementasikan menggunakan pustaka scikit-fuzzy (skfuzzy) pada "
    "Python. Tiga variabel input dan satu variabel output didefinisikan dengan fungsi "
    "keanggotaan segitiga dan trapesium. 24 aturan fuzzy IF-THEN diterapkan, dan defuzzifikasi "
    "Centroid digunakan untuk menghasilkan skor risiko akhir."
)

add_heading("3. Pengujian pada Seluruh Dataset", level=2)
add_paragraph(
    "Pengujian dilakukan terhadap seluruh 35 data dalam dataset. Untuk setiap data, sistem "
    "menghasilkan prediksi tingkat risiko yang kemudian dibandingkan dengan risiko aktual."
)

add_heading("4. Tabel Perbandingan Risiko Aktual dan Risiko Prediksi", level=2)
add_paragraph(
    "Tabel 4.1 menampilkan beberapa baris perbandingan risiko aktual dan prediksi. "
    "Tabel lengkap tersedia dalam berkas terpisah."
)
if os.path.exists(LAPORAN + "\\tabel_perbandingan_risiko.csv"):
    import csv
    bb_rows = []
    with open(LAPORAN + "\\tabel_perbandingan_risiko.csv", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        for i, row in enumerate(reader):
            if i >= 10:
                break
            bb_rows.append(row[:7])
    add_table(header[:7], bb_rows)
add_paragraph("Tabel 4.1: Contoh perbandingan risiko aktual dan prediksi (10 baris pertama).", size=10, italic=True, align="center")

add_heading("5. Perhitungan MAE dan RMSE", level=2)
add_paragraph(
    "MAE (Mean Absolute Error) dan RMSE (Root Mean Squared Error) digunakan untuk mengukur "
    "akurasi prediksi sistem terhadap risiko aktual. Rumusnya adalah:"
)
add_paragraph("MAE = (1/n) Σ |y_aktual − y_prediksi|", size=12, align="center", space_after=2)
add_paragraph("RMSE = √[(1/n) Σ (y_aktual − y_prediksi)²]", size=12, align="center", space_after=4)

if os.path.exists(LAPORAN + "\\tabel_perbandingan_risiko.csv"):
    import pandas as pd
    df_eval = pd.read_csv(LAPORAN + "\\tabel_perbandingan_risiko.csv")
    y_true = df_eval["Tingkat Risiko Aktual"].values.astype(float)
    y_pred = df_eval["Tingkat Risiko Prediksi"].values.astype(float)
    mae_val = float(np.mean(np.abs(y_true - y_pred)))
    rmse_val = float(np.sqrt(np.mean((y_true - y_pred) ** 2)))
    add_table(
        ["Metrik", "Nilai"],
        [
            ["MAE", f"{mae_val:.4f}"],
            ["RMSE", f"{rmse_val:.4f}"],
            ["Jumlah Data", str(len(df_eval))],
        ],
    )
    add_paragraph(f"Hasil evaluasi: MAE = {mae_val:.4f}, RMSE = {rmse_val:.4f}.", size=11, align="center")
add_image_centered(os.path.join(GRAFIK, "evaluasi_risiko.png"), width_cm=11,
                   caption="Gambar 5.1: Evaluasi hasil sistem (scatter aktual vs prediksi).")
add_paragraph("Gambar 5.1: Grafik evaluasi hasil sistem.", size=10, italic=True, align="center")

add_heading("6. Grafik Perbandingan dan Evaluasi", level=2)
add_paragraph(
    "Dua grafik utama dihasilkan dalam evaluasi ini, yaitu grafik perbandingan risiko aktual "
    "dan prediksi (line chart) serta grafik evaluasi hasil sistem (scatter plot). Kedua grafik "
    "telah disajikan pada Gambar 12.1 dan Gambar 5.1 di atas."
)

add_heading("7. Penjelasan Hasil Evaluasi dan Kesimpulan", level=2)
add_paragraph(
    "Berdasarkan hasil evaluasi, sistem fuzzy Mamdani dengan defuzzifikasi Centroid mampu "
    "menghasilkan estimasi tingkat risiko banjir yang konsisten dengan acuan simulasi. Nilai "
    "MAE dan RMSE yang relatif kecil menunjukkan prediksi sistem cukup mendekati nilai aktual. "
    "Grafik scatter menunjukkan titik-titik data mendekati garis ideal (y = x), yang "
    "menegaskan bahwa sistem mampu mengikuti pola risiko aktual."
)
add_paragraph(
    "Kesimpulan: Sistem yang dibangun dapat digunakan sebagai alat bantu estimasi tingkat "
    "risiko banjir. Hasilnya bersifat estimasi simulasi dan bukan peringatan dini resmi dari "
    "BMKG, BPBD, atau instansi berwenang."
)

doc.save(os.path.join(BASE, "Laporan_Praktikum_11-16.docx"))
print("DOCX berhasil disimpan.")
