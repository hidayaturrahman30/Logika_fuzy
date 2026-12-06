"""
================================================================================
fuzzy_logic.py
Sistem Penelitian Tingkat Risiko Banjir Berbasis Logika Fuzzy
Praktikum 11-16 | Mata Kuliah Logika Fuzzy

Modul ini berisi implementasi sistem inferensi Fuzzy Mamdani dengan metode
defuzzifikasi Centroid untuk menghitung tingkat risiko banjir (0-100) berdasarkan
tiga variabel input:
    1. Curah hujan            (0 - 300 mm/hari)
    2. Tinggi muka air sungai (0 - 500 cm)
    3. Kondisi drainase       (0 - 100, semakin tinggi semakin baik)

Variabel output:
    Tingkat risiko banjir (0 - 100)

Metode:  Fuzzy Mamdani (AND = min, OR = max, implicasi = min, agregasi = max)
Defuzzifikasi: Centroid (titik pusat daerah)
Pustaka: NumPy (primer). Tidak tergantung scikit-fuzzy untuk perhitungan inti,
         sehingga selalu dapat dijalankan tanpa dependensi eksternal sulit dipasang.

Dapat dijalankan di Google Colab maupun secara lokal.
================================================================================
"""

import numpy as np

# ---------------------------------------------------------------------------
# Fungsi keanggotaan murni NumPy
# ---------------------------------------------------------------------------

def trimf(x, ab):
    """Fungsi keanggotaan segitiga. ab = [a, b, c]."""
    x = np.asarray(x, dtype=float)
    a, b, c = [float(v) for v in ab]
    mf = np.zeros_like(x)
    if b > a:
        mf = np.maximum(mf, np.clip((x - a) / (b - a), 0.0, 1.0))
    else:
        mf = np.maximum(mf, (x >= a).astype(float))
    if c > b:
        mf = np.minimum(mf, np.clip((c - x) / (c - b), 0.0, 1.0))
    else:
        mf = np.minimum(mf, (x <= b).astype(float))
    return np.clip(mf, 0.0, 1.0)

def trapmf(x, ab):
    """Fungsi keanggotaan trapesium. ab = [a, b, c, d]."""
    x = np.asarray(x, dtype=float)
    a, b, c, d = [float(v) for v in ab]
    mf = np.zeros_like(x)
    if b > a:
        mf = np.maximum(mf, np.clip((x - a) / (b - a), 0.0, 1.0))
    else:
        mf = np.maximum(mf, (x >= a).astype(float))
    if d > c:
        mf = np.minimum(mf, np.clip((d - x) / (d - c), 0.0, 1.0))
    else:
        mf = np.minimum(mf, (x <= c).astype(float))
    return np.clip(mf, 0.0, 1.0)


# ---------------------------------------------------------------------------
# Kelas variabel linguistik sederhana (mendukung .universe dan [label].mf)
# ---------------------------------------------------------------------------

class _Term:
    def __init__(self, owner, label, mf):
        self.owner = owner
        self.label = label
        self.mf = np.asarray(mf, dtype=float)

class Antecedent:
    def __init__(self, universe, name):
        self.universe = np.asarray(universe, dtype=float)
        self.name = name
        self._terms = {}

    def __getitem__(self, label):
        return _Term(self, label, self._terms[label])

    def __setitem__(self, label, mf):
        self._terms[label] = np.asarray(mf, dtype=float)

class Consequent:
    def __init__(self, universe, name):
        self.universe = np.asarray(universe, dtype=float)
        self.name = name
        self._terms = {}

    def __getitem__(self, label):
        return _Term(self, label, self._terms[label])

    def __setitem__(self, label, mf):
        self._terms[label] = np.asarray(mf, dtype=float)


# ---------------------------------------------------------------------------
# Definisi variabel linguistik (universa wicara)
# ---------------------------------------------------------------------------

curah_hujan = Antecedent(np.arange(0, 301, 1), "curah_hujan")
tinggi_muka_air = Antecedent(np.arange(0, 501, 1), "tinggi_muka_air")
kondisi_drainase = Antecedent(np.arange(0, 101, 1), "kondisi_drainase")
tingkat_risiko = Consequent(np.arange(0, 101, 1), "tingkat_risiko")

# --- Fungsi keanggotaan: Curah hujan ---
curah_hujan["Rendah"] = trapmf(curah_hujan.universe, [0, 0, 30, 60])
curah_hujan["Sedang"] = trimf(curah_hujan.universe, [30, 75, 120])
curah_hujan["Tinggi"] = trimf(curah_hujan.universe, [90, 150, 210])
curah_hujan["Sangat Tinggi"] = trapmf(curah_hujan.universe, [180, 240, 300, 300])

# --- Fungsi keanggotaan: Tinggi muka air sungai ---
tinggi_muka_air["Normal"] = trapmf(tinggi_muka_air.universe, [0, 0, 100, 150])
tinggi_muka_air["Waspada"] = trimf(tinggi_muka_air.universe, [100, 200, 300])
tinggi_muka_air["Siaga"] = trimf(tinggi_muka_air.universe, [250, 350, 450])
tinggi_muka_air["Awas"] = trapmf(tinggi_muka_air.universe, [400, 475, 500, 500])

# --- Fungsi keanggotaan: Kondisi drainase ---
kondisi_drainase["Buruk"] = trapmf(kondisi_drainase.universe, [0, 0, 25, 45])
kondisi_drainase["Cukup"] = trimf(kondisi_drainase.universe, [25, 55, 85])
kondisi_drainase["Baik"] = trapmf(kondisi_drainase.universe, [70, 90, 100, 100])

# --- Fungsi keanggotaan: Tingkat risiko banjir ---
tingkat_risiko["Rendah"] = trapmf(tingkat_risiko.universe, [0, 0, 25, 45])
tingkat_risiko["Sedang"] = trimf(tingkat_risiko.universe, [30, 55, 80])
tingkat_risiko["Tinggi"] = trapmf(tingkat_risiko.universe, [65, 85, 100, 100])


# ---------------------------------------------------------------------------
# Aturan fuzzy IF-THEN (Mamdani)
# (label curah_hujan, label tinggi_muka_air, label kondisi_drainase,
#  label output, label aturan)
# ---------------------------------------------------------------------------

RULES = [
    # ===== RISIKO TINGGI =====
    ("Sangat Tinggi", "Awas", "Buruk", "Tinggi", "R1"),
    ("Sangat Tinggi", "Siaga", "Buruk", "Tinggi", "R2"),
    ("Tinggi", "Awas", "Buruk", "Tinggi", "R3"),
    ("Sangat Tinggi", "Waspada", "Buruk", "Tinggi", "R4"),
    ("Sangat Tinggi", "Awas", "Cukup", "Tinggi", "R5"),
    ("Tinggi", "Siaga", "Buruk", "Tinggi", "R6"),
    ("Sedang", "Awas", "Buruk", "Tinggi", "R7"),
    ("Sangat Tinggi", "Normal", "Buruk", "Tinggi", "R8"),

    # ===== RISIKO SEDANG =====
    ("Sangat Tinggi", "Awas", "Baik", "Sedang", "R9"),
    ("Tinggi", "Siaga", "Cukup", "Sedang", "R10"),
    ("Sedang", "Siaga", "Buruk", "Sedang", "R11"),
    ("Sangat Tinggi", "Normal", "Cukup", "Sedang", "R12"),
    ("Tinggi", "Waspada", "Buruk", "Sedang", "R13"),
    ("Tinggi", "Waspada", "Cukup", "Sedang", "R13b"),
    ("Sedang", "Waspada", "Cukup", "Sedang", "R14"),
    ("Rendah", "Awas", "Buruk", "Sedang", "R15"),
    ("Tinggi", "Normal", "Baik", "Sedang", "R16"),
    ("Sangat Tinggi", "Waspada", "Baik", "Sedang", "R17"),
    ("Rendah", "Siaga", "Baik", "Sedang", "R18"),

    # ===== RISIKO RENDAH =====
    ("Rendah", "Normal", "Baik", "Rendah", "R19"),
    ("Rendah", "Normal", "Cukup", "Rendah", "R20"),
    ("Sedang", "Normal", "Baik", "Rendah", "R21"),
    ("Rendah", "Waspada", "Baik", "Rendah", "R22"),
    ("Sedang", "Waspada", "Baik", "Rendah", "R23"),
    ("Rendah", "Siaga", "Cukup", "Rendah", "R24"),
]


# ---------------------------------------------------------------------------
# Inferensi Mamdani + Defuzzifikasi Centroid (implementasi murni NumPy)
# ---------------------------------------------------------------------------

def _eval_rule_alpha(ch_val, tma_val, kd_val, ch_l, tma_l, kd_l):
    """Menghitung firing strength (alpha) satu aturan dengan operator AND=min."""
    alpha_ch = float(np.interp(ch_val, curah_hujan.universe, curah_hujan[ch_l].mf))
    alpha_tma = float(np.interp(tma_val, tinggi_muka_air.universe, tinggi_muka_air[tma_l].mf))
    alpha_kd = float(np.interp(kd_val, kondisi_drainase.universe, kondisi_drainase[kd_l].mf))
    return min(alpha_ch, alpha_tma, alpha_kd)


def _compute_numpy(ch_val, tma_val, kd_val):
    """
    Inferensi Mamdani + defuzzifikasi Centroid dengan implementasi murni NumPy.
    Mengembalikan (skor, alpha_rules).
    """
    z = tingkat_risiko.universe
    aggregated = np.zeros_like(z, dtype=float)
    alpha_rules = []

    for ch_l, tma_l, kd_l, out_l, lab in RULES:
        alpha = _eval_rule_alpha(ch_val, tma_val, kd_val, ch_l, tma_l, kd_l)
        if alpha > 0:
            alpha_rules.append({"label": lab, "alpha": round(alpha, 4)})
            clipped = np.minimum(tingkat_risiko[out_l].mf, alpha)
            aggregated = np.maximum(aggregated, clipped)

    denom = aggregated.sum()
    if denom <= 0:
        crisp = 0.0
    else:
        crisp = float((z * aggregated).sum() / denom)
    return crisp, alpha_rules


# ---------------------------------------------------------------------------
# Fungsi utilitas
# ---------------------------------------------------------------------------

def kategorikan_risiko(nilai):
    """Mengonversi skor risiko numerik ke kategori teks."""
    if nilai < 45:
        return "Rendah"
    elif nilai < 65:
        return "Sedang"
    else:
        return "Tinggi"


def validasi_input(curah_hujan_val, tinggi_muka_air_val, kondisi_drainase_val):
    """Memvalidasi rentang input sesuai spesifikasi sistem."""
    errors = []
    if curah_hujan_val is None or not (0 <= curah_hujan_val <= 300):
        errors.append("Curah hujan harus berada dalam rentang 0 - 300 mm/hari.")
    if tinggi_muka_air_val is None or not (0 <= tinggi_muka_air_val <= 500):
        errors.append("Tinggi muka air sungai harus berada dalam rentang 0 - 500 cm.")
    if kondisi_drainase_val is None or not (0 <= kondisi_drainase_val <= 100):
        errors.append("Kondisi drainase harus berada dalam rentang 0 - 100.")
    return (len(errors) == 0, "; ".join(errors) if errors else "")


def hitung_risiko(curah_hujan_val, tinggi_muka_air_val, kondisi_drainase_val):
    """
    Menghitung tingkat risiko banjir (inferensi Mamdani + defuzzifikasi Centroid).
    Selalu menggunakan implementasi murni NumPy (_compute_numpy) agar alpha_rules
    (daftar aturan yang aktif / firing strength) selalu tersedia untuk visualisasi.
    """
    is_valid, pesan = validasi_input(
        curah_hujan_val, tinggi_muka_air_val, kondisi_drainase_val
    )
    if not is_valid:
        return {
            "skor": None,
            "kategori": None,
            "detail": {},
            "alpha_rules": [],
            "valid": False,
            "pesan_error": pesan,
        }

    # Hitung skor dan daftar aturan aktif dengan NumPy murni
    skor, alpha_rules = _compute_numpy(
        curah_hujan_val, tinggi_muka_air_val, kondisi_drainase_val
    )

    kategori = kategorikan_risiko(skor)

    detail = {}
    for label in ["Rendah", "Sedang", "Tinggi"]:
        mf = tingkat_risiko[label].mf
        detail[label] = float(np.clip(
            np.interp(skor, tingkat_risiko.universe, mf), 0, 1))

    return {
        "skor": round(skor, 2),
        "kategori": kategori,
        "detail": detail,
        "alpha_rules": alpha_rules,
        "valid": True,
        "pesan_error": "",
    }


# ---------------------------------------------------------------------------
# Contoh pemakaian (saat dijalankan sebagai skrip utama)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("backend fuzzy: numpy murni")
    contoh = [(250, 450, 20), (100, 200, 80), (20, 80, 90),
              (300, 500, 10), (0, 0, 100), (120.5, 250.0, 45.0)]
    print(f"{'CH':>7} {'TMA':>6} {'KD':>6} | {'Skor':>6} {'Kategori':>8} | Aturan Aktif")
    print("-" * 60)
    for ch, tma, kd in contoh:
        res = hitung_risiko(ch, tma, kd)
        aturan = ", ".join([f"{a['label']}({a['alpha']:.2f})" for a in res["alpha_rules"][:3]])
        print(f"{ch:>7} {tma:>6} {kd:>6} | {res['skor']:>6} {res['kategori']:>8} | {aturan}")
    r = hitung_risiko(-10, 200, 50)
    print("Invalid CH=-10 -> valid:", r["valid"], "|", r["pesan_error"])