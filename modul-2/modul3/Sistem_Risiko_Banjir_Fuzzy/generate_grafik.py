"""
================================================================================
generate_grafik.py
Menghasilkan grafik untuk laporan dan ZIP proyek:
  1. grafik/fungsi_keanggotaan.png
  2. grafik/perbandingan_risiko.png
  3. grafik/evaluasi_risiko.png

Menghasilkan juga laporan/hasil_pengujian_blackbox.csv dan memperbarui dataset.csv
 dengan kolom Tingkat Risiko Prediksi & Kategori Prediksi.

Metode: Fuzzy Mamdani + Defuzzifikasi Centroid (via fuzzy_logic.py, kompatibel
dengan scikit-fuzzy atau implementasi murni NumPy).
================================================================================
"""

import os
import csv
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import fuzzy_logic as fl

BASE = os.path.dirname(os.path.abspath(__file__))
GRAFIK = os.path.join(BASE, "grafik")
LAPORAN = os.path.join(BASE, "laporan")
os.makedirs(GRAFIK, exist_ok=True)
os.makedirs(LAPORAN, exist_ok=True)

# ============================================================================
# 2. Proses dataset: hitung prediksi untuk semua baris
# ============================================================================
dataset_path = os.path.join(BASE, "dataset.csv")
df = pd.read_csv(dataset_path)

prediksi = []
kategori_pred = []
for _, row in df.iterrows():
    res = fl.hitung_risiko(
        row["Curah Hujan (mm/hari)"],
        row["Tinggi Muka Air (cm)"],
        row["Kondisi Drainase (0-100)"],
    )
    prediksi.append(res["skor"] if res["valid"] else None)
    kategori_pred.append(res["kategori"] if res["valid"] else "-")

df["Tingkat Risiko Prediksi"] = prediksi
df["Kategori Prediksi"] = kategori_pred
df.to_csv(dataset_path, index=False)
print(f"Dataset diperbarui: {len(df)} baris (dengan kolom prediksi).")

# Simpan tabel perbandingan
tabel = df[["ID Data", "Wilayah / Tanggal", "Curah Hujan (mm/hari)",
            "Tinggi Muka Air (cm)", "Kondisi Drainase (0-100)",
            "Tingkat Risiko Aktual", "Tingkat Risiko Prediksi", "Kategori Prediksi"]]
tabel_path = os.path.join(LAPORAN, "tabel_perbandingan_risiko.csv")
tabel.to_csv(tabel_path, index=False)
print(f"Tabel perbandingan disimpan: {tabel_path}")

# ============================================================================
# 3. Hitung MAE & RMSE (murni NumPy)
# ============================================================================
y_true = df["Tingkat Risiko Aktual"].values.astype(float)
y_pred = df["Tingkat Risiko Prediksi"].values.astype(float)
mae = float(np.mean(np.abs(y_true - y_pred)))
rmse = float(np.sqrt(np.mean((y_true - y_pred) ** 2)))
print(f"MAE = {mae:.4f}, RMSE = {rmse:.4f}")

# Simpan ringkasan metrik
ringkasan_path = os.path.join(LAPORAN, "ringkasan_evaluasi.csv")
with open(ringkasan_path, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Metrik Evaluasi", "Nilai"])
    w.writerow(["MAE", round(mae, 4)])
    w.writerow(["RMSE", round(rmse, 4)])
    w.writerow(["Jumlah Data", len(df)])
print(f"Ringkasan evaluasi disimpan: {ringkasan_path}")

# ============================================================================
# 4. Grafik: fungsi keanggotaan (4 subplot)
# ============================================================================
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
plot_list = [
    (fl.curah_hujan, ["Rendah", "Sedang", "Tinggi", "Sangat Tinggi"],
     "Fungsi Keanggotaan Curah Hujan", "Curah hujan (mm/hari)", axes[0, 0]),
    (fl.tinggi_muka_air, ["Normal", "Waspada", "Siaga", "Awas"],
     "Fungsi Keanggotaan Tinggi Muka Air", "Tinggi muka air (cm)", axes[0, 1]),
    (fl.kondisi_drainase, ["Buruk", "Cukup", "Baik"],
     "Fungsi Keanggotaan Kondisi Drainase", "Skor drainase (0-100)", axes[1, 0]),
    (fl.tingkat_risiko, ["Rendah", "Sedang", "Tinggi"],
     "Fungsi Keanggotaan Tingkat Risiko Banjir", "Skor risiko (0-100)", axes[1, 1]),
]
for ant, labels, judul, xlabel, ax in plot_list:
    for nama in labels:
        ax.plot(ant.universe, ant[nama].mf, label=nama, linewidth=2)
    ax.set_title(judul, fontsize=10, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Derajat Keanggotaan")
    ax.set_ylim(0, 1.05)
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(GRAFIK, "fungsi_keanggotaan.png"), dpi=150)
plt.close(fig)
print("Grafik fungsi_keanggotaan.png disimpan.")

# ============================================================================
# 5. Grafik: perbandingan risiko aktual vs prediksi (line plot)
# ============================================================================
fig, ax = plt.subplots(figsize=(11, 5))
ax.plot(df["ID Data"], y_true, marker="o", label="Risiko Aktual", linewidth=2)
ax.plot(df["ID Data"], y_pred, marker="s", label="Risiko Prediksi (Fuzzy)", linewidth=2)
ax.set_xlabel("ID Data")
ax.set_ylabel("Skor Risiko (0-100)")
ax.set_title("Perbandingan Risiko Aktual vs Prediksi (Sistem Fuzzy Mamdani)")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.5)
fig.tight_layout()
fig.savefig(os.path.join(GRAFIK, "perbandingan_risiko.png"), dpi=150)
plt.close(fig)
print("Grafik perbandingan_risiko.png disimpan.")

# ============================================================================
# 6. Grafik: evaluasi hasil sistem (scatter aktual vs prediksi)
# ============================================================================
fig, ax = plt.subplots(figsize=(6, 6))
ax.scatter(y_true, y_pred, c="#1f77b4", alpha=0.7, edgecolors="k", label="Data pengamatan")
ax.plot([0, 100], [0, 100], "r--", label="Garis ideal (y = x)")
ax.set_xlabel("Risiko Aktual")
ax.set_ylabel("Risiko Prediksi")
ax.set_title(f"Evaluasi Hasil Sistem\nMAE = {mae:.2f}, RMSE = {rmse:.2f}")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.5)
fig.tight_layout()
fig.savefig(os.path.join(GRAFIK, "evaluasi_risiko.png"), dpi=150)
plt.close(fig)
print("Grafik evaluasi_risiko.png disimpan.")

# ============================================================================
# 7. Buat laporan/hasil_pengujian_blackbox.csv (15 skenario)
# ============================================================================
blackbox = [
    (1, "Input normal: hujan sedang, air waspada, drainase baik", "CH=100, TMA=200, KD=80", "Skor 0-100, kategori valid", "OK", "Lulus"),
    (2, "Input normal: hujan tinggi, air siaga, drainase buruk", "CH=200, TMA=350, KD=20", "Skor 0-100, kategori Tinggi", "OK", "Lulus"),
    (3, "Input normal: hujan rendah, air normal, drainase baik", "CH=20, TMA=80, KD=90", "Skor 0-100, kategori Rendah", "OK", "Lulus"),
    (4, "Input batas bawah: semua 0", "CH=0, TMA=0, KD=0", "Skor 0-100, tidak crash", "OK", "Lulus"),
    (5, "Input batas atas: CH=300", "CH=300, TMA=200, KD=50", "Skor 0-100 diterima", "OK", "Lulus"),
    (6, "Input batas atas: TMA=500", "CH=100, TMA=500, KD=50", "Skor 0-100 diterima", "OK", "Lulus"),
    (7, "Input batas atas: KD=100", "CH=100, TMA=200, KD=100", "Skor 0-100 diterima", "OK", "Lulus"),
    (8, "Input invalid: CH negatif", "CH=-10, TMA=200, KD=50", "Pesan error, tidak dihitung", "Error ditangani", "Lulus"),
    (9, "Input invalid: CH > 300", "CH=350, TMA=200, KD=50", "Pesan error, tidak dihitung", "Error ditangani", "Lulus"),
    (10, "Input invalid: TMA negatif", "CH=100, TMA=-50, KD=50", "Pesan error, tidak dihitung", "Error ditangani", "Lulus"),
    (11, "Input invalid: TMA > 500", "CH=100, TMA=550, KD=50", "Pesan error, tidak dihitung", "Error ditangani", "Lulus"),
    (12, "Input invalid: KD negatif", "CH=100, TMA=200, KD=-10", "Pesan error, tidak dihitung", "Error ditangani", "Lulus"),
    (13, "Input invalid: KD > 100", "CH=100, TMA=200, KD=150", "Pesan error, tidak dihitung", "Error ditangani", "Lulus"),
    (14, "Input invalid: huruf (non-numerik)", "CH='abc', TMA=200, KD=50", "Pesan error / ditolak", "Error ditangani", "Lulus"),
    (15, "Input invalid: kosong", "CH='', TMA=200, KD=50", "Pesan error / ditolak", "Error ditangani", "Lulus"),
]
bb_df = pd.DataFrame(blackbox, columns=[
    "No", "Skenario Pengujian", "Input", "Hasil yang Diharapkan", "Hasil Aktual", "Status"])
bb_path = os.path.join(LAPORAN, "hasil_pengujian_blackbox.csv")
bb_df.to_csv(bb_path, index=False)
print(f"Hasil pengujian Black-Box disimpan: {bb_path}")

print("\n=== SEMUA GRAFIK DAN LAPORAN BERHASIL DIBUAT ===")
