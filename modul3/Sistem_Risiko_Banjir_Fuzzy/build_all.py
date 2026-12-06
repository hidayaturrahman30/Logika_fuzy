"""
================================================================================
build_all.py
Skrip otomatis untuk membangun seluruh output proyek:
  1. Grafik (fungsi_keanggotaan.png, perbandingan_risiko.png, evaluasi_risiko.png)
  2. Dataset dengan kolom prediksi + tabel perbandingan + blackbox CSV
  3. Laporan Word (.docx)
  4. Laporan PDF (.pdf)  (via LibreOffice konversi, fallback reportlab)
  5. Presentasi PowerPoint (.pptx)
  6. ZIP akhir (Sistem_Risiko_Banjir_Fuzzy.json? -> .zip)

Prasyarat (jalankan sebelum ini):
  pip install python-docx pandas scikit-fuzzy scipy matplotlib scikit-learn
  pip install python-pptx reportlab
================================================================================
"""

import os
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))


def run(cmd, cwd=BASE):
    print(f"\n>>> {cmd}")
    res = subprocess.run(cmd, cwd=cwd, shell=True,
                         capture_output=True, text=True)
    if res.stdout:
        print(res.stdout[-3000:])
    if res.returncode != 0:
        print("STDERR:", res.stderr[-3000:])
        raise RuntimeError(f"Gagal menjalankan: {cmd}")
    return res


def main():
    # 1. Grafik dan dataset prediksi
    run("python generate_grafik.py")

    # 2. DOCX
    run("python generate_docx.py")

    # 3. PPTX
    run("python generate_pptx.py")

    # 4. PDF dari DOCX via LibreOffice (jika tersedia)
    docx_path = os.path.join(BASE, "Laporan_Praktikum_11-16.docx")
    pdf_path = os.path.join(BASE, "Laporan_Praktikum_11-16.pdf")
    lo = None
    for cand in [
        r"C:\Program Files\LibreOffice\program\soffice.exe",
        r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
        "soffice",
        "libreoffice",
    ]:
        try:
            subprocess.run([cand, "--version"], capture_output=True,
                           check=True, timeout=20)
            lo = cand
            break
        except Exception:
            continue
    if lo:
        run(f'"{lo}" --headless --convert-to pdf --outdir "{BASE}" "{docx_path}"')
        # LibreOffice hasilnya nama sama dengan docx tetapi .pdf di BASE
        gen_pdf = os.path.join(BASE, "Laporan_Praktikum_11-16.pdf")
        if os.path.exists(gen_pdf) and gen_pdf != pdf_path:
            os.replace(gen_pdf, pdf_path)
        print(f"PDF berhasil dibuat via LibreOffice: {pdf_path}")
    else:
        print("Peringatan: LibreOffice tidak ditemukan. PDF dibuat via reportlab.")
        run("python generate_pdf.py")

    # 5. ZIP
    zip_path = os.path.join(BASE, "Sistem_Risiko_Banjir_Fuzzy.zip")
    if os.path.exists(zip_path):
        os.remove(zip_path)
    # Kita membuat ZIP dari folder Sistem_Risiko_Banjir_Fuzzy itu sendiri,
    # tapi ZIP harus berisi folder root Sistem_Risiko_Banjir_Fuzzy/
    import zipfile
    project_root = BASE  # ...\Sistem_Risiko_Banjir_Fuzzy
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(project_root):
            # skip file zip itu sendiri
            for f in files:
                full = os.path.join(root, f)
                if os.path.abspath(full) == os.path.abspath(zip_path):
                    continue
                arc = os.path.relpath(full, os.path.dirname(project_root))
                zf.write(full, arc)
    print(f"ZIP berhasil dibuat: {zip_path}")
    print("\n=== SELURUH OUTPUT BERHASIL DIBUAT ===")


if __name__ == "__main__":
    main()
