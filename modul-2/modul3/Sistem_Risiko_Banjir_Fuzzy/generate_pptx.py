"""
================================================================================
generate_pptx.py
Menghasilkan Presentasi_Praktikum_16.pptx (12 slide)
untuk Final Project Exhibition dan Demo Produk.
================================================================================
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

BASE = os.path.dirname(os.path.abspath(__file__))
GRAFIK = os.path.join(BASE, "grafik")

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

BLUE = RGBColor(0x1F, 0x4E, 0x79)
LIGHT_BLUE = RGBColor(0xDE, 0xEB, 0xF7)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x26, 0x26, 0x26)

def add_title_slide(title, subtitle, footer):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.shapes.add_shape(1, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = BLUE
    bg.line.fill.background()
    tf = slide.shapes.add_textbox(Inches(0.5), Inches(2.2), Inches(12.33), Inches(3))
    tf.text_frame.word_wrap = True
    p = tf.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = title
    run.font.size = Pt(34)
    run.font.bold = True
    run.font.color.rgb = WHITE
    p2 = tf.text_frame.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    run2 = p2.add_run()
    run2.text = subtitle
    run2.font.size = Pt(18)
    run2.font.color.rgb = LIGHT_BLUE
    tf2 = slide.shapes.add_textbox(Inches(0.5), Inches(6.6), Inches(12.33), Inches(0.6))
    p3 = tf2.text_frame.paragraphs[0]
    p3.alignment = PP_ALIGN.CENTER
    run3 = p3.add_run()
    run3.text = footer
    run3.font.size = Pt(12)
    run3.font.color.rgb = LIGHT_BLUE
    return slide

def add_content_slide(title, bullets, image_path=None, image_left=Inches(7.2), image_top=Inches(1.6), image_width=Inches(5.6)):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    # Header bar
    bar = slide.shapes.add_shape(1, 0, 0, prs.slide_width, Inches(0.9))
    bar.fill.solid()
    bar.fill.fore_color.rgb = BLUE
    bar.line.fill.background()
    tf = slide.shapes.add_textbox(Inches(0.4), Inches(0.15), Inches(12.5), Inches(0.6))
    p = tf.text_frame.paragraphs[0]
    run = p.add_run()
    run.text = title
    run.font.size = Pt(26)
    run.font.bold = True
    run.font.color.rgb = WHITE
    # Bullets
    tb = slide.shapes.add_textbox(Inches(0.4), Inches(1.2), Inches(6.6), Inches(5.8))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, b in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        run = p.add_run()
        run.text = "• " + b
        run.font.size = Pt(16)
        run.font.color.rgb = DARK
        p.space_after = Pt(10)
    if image_path and os.path.exists(image_path):
        slide.shapes.add_picture(image_path, image_left, image_top, width=image_width)
    return slide

# ============================================================================
# Slide 1: Judul
# ============================================================================
add_title_slide(
    "Sistem Penelitian Tingkat Risiko Banjir Berbasis Logika Fuzzy",
    "Praktikum 16 — Final Project Exhibition dan Demo Produk\nMata Kuliah Logika Fuzzy",
    "Disusun oleh: Mahasiswa Teknologi Informasi | Tahun 2026",
)

# ============================================================================
# Slide 2: Latar belakang
# ============================================================================
add_content_slide(
    "Latar Belakang",
    [
        "Banjir adalah bencana hidro-meteorologis yang sering terjadi di Indonesia.",
        "Dampak banjir: korban jiwa, kerusakan infrastruktur, dan kerugian perekonomian.",
        "Sistem peringatan konvensional menggunakan ambang batas statis yang kurang fleksibel.",
        "Ketidakpastian data pengamatan memerlukan pendekatan yang mampu memodelkan kehalusan.",
        "Logika fuzzy cocok menangani variabel kontinu seperti curah hujan dan tinggi muka air.",
        "Diperlukan sistem integrasi curah hujan, tinggi muka air, dan kondisi drainase.",
    ],
)

# ============================================================================
# Slide 3: Permasalahan
# ============================================================================
add_content_slide(
    "Permasalahan",
    [
        "Tidak adanya integrasi antara curah hujan, tinggi muka air, dan kondisi drainase.",
        "Sistem peringatan belum menanggulangi ketidakpastian data secara optimal.",
        "Kondisi drainase buruk belum ditangani dengan baik dalam penilaian risiko.",
        "Kurangnya aplikasi web interaktif untuk estimasi risiko oleh masyarakat.",
        "Butuh metode yang mampu menghasilkan estimasi risiko secara otomatis dan cepat.",
    ],
)

# ============================================================================
# Slide 4: Tujuan dan manfaat
# ============================================================================
add_content_slide(
    "Tujuan dan Manfaat",
    [
        "Tujuan: membangun sistem estimasi risiko banjir berbasis logika fuzzy (Mamdani + Centroid).",
        "Menghasilkan skor risiko (0–100) dari tiga variabel input secara otomatis.",
        "Mengevaluasi akurasi sistem dengan dataset simulasi (MAE dan RMSE).",
        "Manfaat: informasi awal bagi masyarakat tentang risiko banjir di sekitarnya.",
        "Referensi bagi BPBD dalam pengambilan keputusan penanganan banjir.",
        "Media pembelajaran dan penelitian penerapan logika fuzzy bagi mahasiswa.",
    ],
)

# ============================================================================
# Slide 5: Konsep logika fuzzy
# ============================================================================
add_content_slide(
    "Konsep Logika Fuzzy",
    [
        "Logika fuzzy mengenal derajat keanggotaan (0 sampai 1), bukan hanya 0 atau 1.",
        "Metode yang digunakan: Inferensi Mamdani dan Defuzzifikasi Centroid.",
        "Proses: Fifikasi → Aturan IF-THEN → Agregasi → Defuzzifikasi.",
        "Mamdani menggunakan operator AND (min) dan OR (max).",
        "Centroid menghasilkan nilai crisp (skor 0–100) dari himpunan output.",
        "Cocok untuk modelisasi sistem yang tidak tajam dan kontinyu.",
    ],
)

# ============================================================================
# Slide 6: Variabel input dan output
# ============================================================================
add_content_slide(
    "Variabel Input dan Output",
    [
        "Input 1: Curah hujan (0–300 mm/hari).",
        "Input 2: Tinggi muka air sungai (0–500 cm).",
        "Input 3: Kondisi drainase (0–100, semakin tinggi semakin baik).",
        "Output: Tingkat risiko banjir (0–100).",
        "Kategori output: Rendah, Sedang, Tinggi.",
        "Semua variabel direpresentasikan dalam himpunan fuzzy linguistik.",
    ],
    image_path=os.path.join(GRAFIK, "fungsi_keanggotaan.png"),
)

# ============================================================================
# Slide 7: Fungsi keanggotaan fuzzy
# ============================================================================
add_content_slide(
    "Fungsi Keanggotaan Fuzzy",
    [
        "Curah hujan: Rendah, Sedang, Tinggi, Sangat Tinggi (trimf & trapmf).",
        "Tinggi muka air: Normal, Waspada, Siaga, Awas.",
        "Kondisi drainase: Buruk, Cukup, Baik.",
        "Tingkat risiko: Rendah, Sedang, Tinggi.",
        "Fungsi segitiga dan trapesium menyesuaikan karakteristik hidrologis.",
        "Grafik derajat keanggotaan ditampilkan dalam aplikasi Streamlit.",
    ],
    image_path=os.path.join(GRAFIK, "fungsi_keanggotaan.png"),
)

# ============================================================================
# Slide 8: Aturan IF-THEN dan inferensi
# ============================================================================
add_content_slide(
    "Aturan IF-THEN dan Metode Inferensi",
    [
        "24 aturan fuzzy IF-THEN disusun berdasarkan logika hidrologi banjir.",
        "Contoh: IF hujan Sangat Tinggi AND air Awas AND drainase Buruk THEN risiko Tinggi.",
        "Drainase baik berfungsi sebagai mitigasi (menurunkan risiko).",
        "Inferensi Mamdani: firing strength = min, agregasi = max.",
        "Defuzzifikasi Centroid menghasilkan skor risiko akhir (0–100).",
        "Hasil inferensi divisualisasikan sebagai firing strength setiap aturan.",
    ],
)

# ============================================================================
# Slide 9: Arsitektur dan teknologi
# ============================================================================
add_content_slide(
    "Arsitektur dan Teknologi Aplikasi",
    [
        "Bahasa pemrograman: Python.",
        "Logika fuzzy: scikit-fuzzy (skfuzzy).",
        "Pengolahan data: Pandas dan NumPy.",
        "Visualisasi: Matplotlib.",
        "Aplikasi web: Streamlit (app.py dipisahkan dari fuzzy_logic.py).",
        "Data: dataset.csv (simulasi 35 data pengamatan banjir).",
    ],
)

# ============================================================================
# Slide 10: Hasil pengujian dan evaluasi
# ============================================================================
add_content_slide(
    "Hasil Pengujian dan Evaluasi",
    [
        "Dataset simulasi: 35 data kejadian banjir.",
        "Pengujian dilakukan terhadap seluruh dataset (Black-Box 15 skenario).",
        "MAE dan RMSE dihitung untuk mengukur akurasi prediksi.",
        "Grafik perbandingan risiko aktual vs prediksi ditampilkan.",
        "Hasil estimasi konsisten dengan acuan simulasi (titik mendekati garis ideal).",
        "Semua input divalidasi dan diberi penanganan error.",
    ],
    image_path=os.path.join(GRAFIK, "evaluasi_risiko.png"),
)

# ============================================================================
# Slide 11: Demo aplikasi Streamlit
# ============================================================================
add_content_slide(
    "Demo Aplikasi Streamlit",
    [
        "Menjalankan aplikasi: streamlit run app.py",
        "Halaman: Dashboard, Input & Perhitungan Risiko, Visualisasi, Riwayat, Dataset.",
        "Pengguna memasukkan curah hujan, tinggi muka air, dan kondisi drainase.",
        "Tombol hitung menampilkan skor risiko (0–100) dan kategori.",
        "Fitur ekspor riwayat perhitungan ke CSV dan melihat dataset pengamatan.",
        "Tampilan responsif dan modern, dengan validasi input dan error handling.",
    ],
)

# ============================================================================
# Slide 12: Kesimpulan dan pengembangan selanjutnya
# ============================================================================
add_content_slide(
    "Kesimpulan dan Pengembangan Selanjutnya",
    [
        "Sistem risiko banjir berbasis logika fuzzy berhasil dibangun dan diuji.",
        "Metode Mamdani + Centroid menghasilkan estimasi risiko yang konsisten.",
        "Aplikasi web Streamlit memudahkan pengguna dalam penggunaan sistem.",
        "Hasil adalah estimasi simulasi, bukan peringatan dini resmi BMKG/BPBD.",
        "Pengembangan: integrasi data real-time BMKG, notifikasi, dan model machine learning.",
        "Pengujian lapangan dan validasi dengan data historis banjir aktual.",
    ],
)

pptx_path = os.path.join(BASE, "presentasi", "Presentasi_Praktikum_16.pptx")
os.makedirs(os.path.dirname(pptx_path), exist_ok=True)
prs.save(pptx_path)
print(f"PPTX berhasil disimpan: {pptx_path} ({len(prs.slides.__iter__.__self__._sldIdLst)} slide)")
