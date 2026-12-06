"""
theme.py
Tema visual "Storm & Ocean" untuk aplikasi Sistem Risiko Banjir Fuzzy.

Modul ini hanya berisi aset tampilan (CSS + potongan HTML) sehingga
perhitungan fuzzy dan logika halaman tetap berada di app.py / fuzzy_logic.py.
"""

# ---------------------------------------------------------------------------
# CSS kustom: tema badai / laut, kartu kaca, dan sidebar modern
# ---------------------------------------------------------------------------
CUSTOM_CSS = """
<style>
/* ===================== FONT & DASAR ===================== */
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"]  {
    font-family: 'Plus Jakarta Sans', 'Segoe UI', sans-serif !important;
}

.stApp {
    background:
        radial-gradient(1100px 560px at 88% -8%, rgba(34, 211, 238, .18), transparent 62%),
        radial-gradient(900px 520px at 2% 12%, rgba(59, 130, 246, .16), transparent 60%),
        linear-gradient(180deg, #06172a 0%, #08243c 48%, #061826 100%) !important;
}

/* ===================== TYPOGRAPHI ===================== */
h1, h2, h3, h4, h5 { color: #eaf8ff !important; letter-spacing: -.2px; }
.stMarkdown p, .stMarkdown li, .stCaptionContainer { color: #c7e2f2 !important; }
.stMarkdown strong { color: #7ee7fa !important; }
.stMarkdown hr { border-color: rgba(56, 189, 248, .18) !important; }

blockquote {
    background: linear-gradient(90deg, rgba(34, 211, 238, .12), rgba(34, 211, 238, .02)) !important;
    border-left: 4px solid #22d3ee !important;
    border-radius: 0 14px 14px 0 !important;
    padding: 12px 18px !important;
    color: #d6ecf8 !important;
}

/* ===================== HERO BANNER ===================== */
.hero {
    position: relative;
    overflow: hidden;
    padding: 28px 32px 34px 32px;
    margin-bottom: 22px;
    border-radius: 24px;
    background:
        radial-gradient(520px 240px at 92% 10%, rgba(45, 212, 191, .30), transparent 70%),
        linear-gradient(120deg, rgba(8, 47, 73, .96), rgba(6, 30, 54, .90) 55%, rgba(12, 74, 92, .86));
    border: 1px solid rgba(56, 189, 248, .28);
    box-shadow: 0 22px 60px rgba(0, 0, 0, .30), inset 0 1px 0 rgba(255, 255, 255, .08);
}
.hero::after {
    content: "";
    position: absolute;
    inset: 0;
    pointer-events: none;
    opacity: .22;
    background-image: repeating-linear-gradient(108deg, rgba(224, 247, 255, .55) 0 1px, transparent 1px 38px);
    background-size: 38px 38px;
    animation: hujan 1.5s linear infinite;
}
@keyframes hujan {
    from { background-position: 0 0; }
    to   { background-position: -38px 76px; }
}
.hero::before {
    content: "";
    position: absolute;
    left: 0; right: 0; bottom: 0; height: 46px;
    pointer-events: none;
    opacity: .55;
    background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 46' preserveAspectRatio='none'%3E%3Cpath d='M0 24 C 20 6, 40 42, 60 24 S 100 6, 120 24 L120 46 L0 46 Z' fill='%2322d3ee'/%3E%3C/svg%3E") repeat-x bottom / 120px 46px;
    animation: ombak 9s linear infinite;
}
@keyframes ombak {
    from { background-position: 0 0; }
    to   { background-position: -240px 0; }
}
.hero > * { position: relative; z-index: 2; }
.hero-badge {
    display: inline-block;
    padding: 6px 14px;
    margin-bottom: 14px;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.4px;
    color: #9beeff;
    background: rgba(34, 211, 238, .12);
    border: 1px solid rgba(34, 211, 238, .38);
    border-radius: 999px;
}
.hero h1 {
    margin: 0 0 8px 0 !important;
    font-size: clamp(26px, 3.1vw, 40px) !important;
    font-weight: 800 !important;
    color: #f2fcff !important;
    text-shadow: 0 4px 22px rgba(0, 0, 0, .35);
}
.hero h1 span { color: #5eead4; }
.hero p { margin: 0 0 18px 0 !important; font-size: 15px; color: #bfe3f4 !important; }
.hero-chips { display: flex; flex-wrap: wrap; gap: 8px; }
.hero-chip {
    font-size: 11px;
    font-weight: 700;
    color: #d7f4ff;
    background: rgba(255, 255, 255, .07);
    border: 1px solid rgba(148, 197, 225, .22);
    border-radius: 999px;
    padding: 6px 12px;
}

/* ===================== SIDEBAR MODERN ===================== */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #062338 0%, #041a2b 55%, #03121f 100%) !important;
    border-right: 1px solid rgba(34, 211, 238, .20) !important;
    box-shadow: 14px 0 44px rgba(0, 0, 0, .38) !important;
}
section[data-testid="stSidebar"]::before {
    content: "";
    position: absolute;
    top: 0; left: 0; right: 0; height: 180px;
    background: radial-gradient(300px 140px at 20% 0%, rgba(34, 211, 238, .18), transparent 70%);
    pointer-events: none;
}
section[data-testid="stSidebar"] .block-container { padding-top: 18px; }
.side-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 16px;
    border-radius: 18px;
    background: linear-gradient(135deg, rgba(14, 165, 233, .22), rgba(45, 212, 191, .10));
    border: 1px solid rgba(56, 189, 248, .28);
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, .08), 0 12px 26px rgba(0, 0, 0, .22);
}
.side-brand-icon {
    display: grid;
    place-items: center;
    width: 46px; height: 46px;
    font-size: 24px;
    border-radius: 14px;
    background: linear-gradient(135deg, #0ea5e9, #22d3ee);
    box-shadow: 0 8px 20px rgba(34, 211, 238, .32);
}
.side-brand-title { font-size: 17px; font-weight: 800; color: #f0fbff; line-height: 1.1; }
.side-brand-title span { color: #5eead4; }
.side-brand-sub { font-size: 10px; letter-spacing: .6px; color: #8fc4dd; margin-top: 4px; }
.side-status {
    display: flex;
    align-items: center;
    gap: 8px;
    margin: 12px 2px 20px 2px;
    padding: 9px 12px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: .5px;
    color: #a5f3fc;
    background: rgba(34, 211, 238, .08);
    border: 1px solid rgba(34, 211, 238, .20);
    border-radius: 999px;
}
.side-status .dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    background: #34d399;
    box-shadow: 0 0 0 4px rgba(52, 211, 153, .16);
    animation: denyut 2s ease-in-out infinite;
}
@keyframes denyut { 50% { opacity: .45; transform: scale(.85); } }
.side-status em { margin-left: auto; font-style: normal; color: #6f9db6; font-weight: 600; }

.side-section {
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.8px;
    color: #6f9db6;
    margin: 0 0 10px 4px;
}

/* Radio navigasi: pill modern */
section[data-testid="stSidebar"] div[data-testid="stRadio"] > div { gap: 6px; }
section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-testid="stWidgetLabel"] {
    display: none !important;
}
section[data-testid="stSidebar"] div[data-testid="stRadio"] label:not([data-testid="stWidgetLabel"]) {
    display: flex !important;
    align-items: center;
    padding: 11px 13px !important;
    margin: 0 0 6px 0 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    color: #b9d9ea !important;
    background: rgba(255, 255, 255, .035) !important;
    border: 1px solid rgba(148, 197, 225, .13) !important;
    border-radius: 13px !important;
    transition: all .22s ease !important;
    cursor: pointer;
}
section[data-testid="stSidebar"] div[data-testid="stRadio"] label:not([data-testid="stWidgetLabel"]):hover {
    color: #e8fbff !important;
    background: rgba(34, 211, 238, .10) !important;
    border-color: rgba(34, 211, 238, .40) !important;
    transform: translateX(4px);
}
/* Kompatibel dengan Streamlit >= 1.3x (data-selected) dan versi lama (aria-checked) */
section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-selected="true"],
section[data-testid="stSidebar"] div[data-testid="stRadio"] label:has([aria-checked="true"]) {
    color: #041c2b !important;
    font-weight: 800 !important;
    background: linear-gradient(120deg, #22d3ee, #38bdf8) !important;
    border-color: transparent !important;
    box-shadow: 0 8px 22px rgba(34, 211, 238, .30);
}
section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-selected="true"] p,
section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-selected="true"] div,
section[data-testid="stSidebar"] div[data-testid="stRadio"] label:has([aria-checked="true"]) p,
section[data-testid="stSidebar"] div[data-testid="stRadio"] label:has([aria-checked="true"]) div {
    color: #041c2b !important;
}
section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-selected="true"] > div > div > div,
section[data-testid="stSidebar"] div[data-testid="stRadio"] label:has([aria-checked="true"]) [role="radio"] > div {
    background: #041c2b !important;
    border-color: #041c2b !important;
}
.side-weather {
    margin-top: 20px;
    padding: 14px;
    border-radius: 16px;
    background: linear-gradient(160deg, rgba(30, 64, 92, .55), rgba(8, 30, 48, .55));
    border: 1px solid rgba(148, 197, 225, .14);
}
.side-weather-title { font-size: 10px; letter-spacing: 1.4px; font-weight: 800; color: #7fb4cf; margin-bottom: 10px; }
.wx-row { display: flex; align-items: center; gap: 10px; margin: 8px 0; }
.wx-icon {
    display: grid; place-items: center;
    width: 32px; height: 32px;
    border-radius: 10px;
    background: rgba(34, 211, 238, .12);
    font-size: 16px;
}
.wx-row b { display: block; font-size: 12px; color: #dff3ff; }
.wx-row small { display: block; font-size: 10px; color: #7fa9c0; }
.side-foot {
    margin-top: 18px;
    padding: 14px 16px;
    border-radius: 16px;
    background: rgba(45, 212, 191, .07);
    border: 1px dashed rgba(45, 212, 191, .28);
}
.side-foot-title { font-size: 10px; font-weight: 800; letter-spacing: 1.4px; color: #5eead4; }
.side-foot p { margin: 6px 0 10px 0 !important; font-size: 11px !important; line-height: 1.5 !important; color: #a9cddd !important; }
.side-version { font-size: 10px; color: #648fa6; letter-spacing: .4px; }

/* ===================== KARTU, METRIC, FORM ===================== */
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(15, 52, 80, .92), rgba(8, 31, 52, .88));
    border: 1px solid rgba(56, 189, 248, .24);
    border-radius: 18px;
    padding: 16px 18px !important;
    box-shadow: 0 12px 28px rgba(0, 0, 0, .22), inset 0 1px 0 rgba(255, 255, 255, .05);
    transition: transform .2s ease, border-color .2s ease;
}
div[data-testid="stMetric"]:hover { transform: translateY(-3px); border-color: rgba(34, 211, 238, .55); }
div[data-testid="stMetric"] label { color: #8fd4ff !important; font-weight: 700 !important; font-size: 12px !important; }
div[data-testid="stMetric"] [data-testid="stMetricValue"] { color: #f2fcff !important; font-weight: 800 !important; }

div[data-testid="stForm"] {
    background: rgba(9, 34, 55, .58);
    border: 1px solid rgba(56, 189, 248, .20);
    border-radius: 22px;
    padding: 24px !important;
    box-shadow: 0 18px 40px rgba(0, 0, 0, .20);
}
div[data-testid="stNumberInput"] > div {
    background: rgba(6, 27, 45, .85) !important;
    border: 1px solid rgba(56, 189, 248, .28) !important;
    border-radius: 12px !important;
}
div[data-testid="stNumberInput"] > div:focus-within {
    border-color: #22d3ee !important;
    box-shadow: 0 0 0 3px rgba(34, 211, 238, .14) !important;
}
input[type="number"] { color: #e6f6ff !important; }

/* Tombol utama & ekspor */
.stButton > button, .stDownloadButton > button {
    background: linear-gradient(120deg, #0ea5e9, #22d3ee) !important;
    color: #04263b !important;
    font-weight: 800 !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 10px 20px !important;
    box-shadow: 0 10px 24px rgba(34, 211, 238, .26) !important;
    transition: transform .2s ease, box-shadow .2s ease !important;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 14px 30px rgba(34, 211, 238, .40) !important;
    color: #04263b !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* Alert, tabel, grafik */
div[data-testid="stAlert"] { border-radius: 14px !important; border: 1px solid rgba(56, 189, 248, .22) !important; }
div[data-testid="stDataFrame"] {
    border: 1px solid rgba(56, 189, 248, .20);
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 14px 32px rgba(0, 0, 0, .20);
}
div[data-testid="stImage"], div[data-testid="stPlotlyChart"] { border-radius: 16px; }
.stSpinner > div { border-top-color: #22d3ee !important; }

/* Scrollbar */
::-webkit-scrollbar { width: 9px; height: 9px; }
::-webkit-scrollbar-track { background: #061826; }
::-webkit-scrollbar-thumb { background: #1d5674; border-radius: 9px; }
::-webkit-scrollbar-thumb:hover { background: #22d3ee; }
</style>
"""

# ---------------------------------------------------------------------------
# Potongan HTML untuk header utama (hero)
# ---------------------------------------------------------------------------
HERO_HTML = """
<div class="hero">
    <div class="hero-badge">🌧️ PRAKTIKUM 13–14 · LOGIKA FUZZY</div>
    <h1>🌊 Sistem Penelitian <span>Tingkat Risiko Banjir</span></h1>
    <p>Berbasis <b>Logika Fuzzy</b> · Metode <b>Mamdani</b> · Defuzzifikasi <b>Centroid</b> · Skor risiko 0–100</p>
    <div class="hero-chips">
        <span class="hero-chip">🌧️ 3 Variabel Input</span>
        <span class="hero-chip">📊 1 Variabel Output</span>
        <span class="hero-chip">⚡ Inferensi Real-time</span>
        <span class="hero-chip">🧪 Data Simulasi</span>
    </div>
</div>
"""

# ---------------------------------------------------------------------------
# Potongan HTML untuk sidebar
# ---------------------------------------------------------------------------
SIDEBAR_HEADER_HTML = """
<div class="side-brand">
    <div class="side-brand-icon">🌊</div>
    <div>
        <div class="side-brand-title">FLOOD<span>INTEL</span></div>
        <div class="side-brand-sub">FUZZY RISK MONITORING</div>
    </div>
</div>
<div class="side-status"><span class="dot"></span> SISTEM AKTIF <em>simulasi</em></div>
<div class="side-section">MENU UTAMA</div>
"""

SIDEBAR_FOOTER_HTML = """
<div class="side-weather">
    <div class="side-weather-title">🌦️ KONDISI TERKINI</div>
    <div class="wx-row">
        <div class="wx-icon">🌧️</div>
        <div><b>Potensi Hujan</b><small>Skenario data simulasi</small></div>
    </div>
    <div class="wx-row">
        <div class="wx-icon">📡</div>
        <div><b>Mode Perhitungan</b><small>Mamdani · Centroid</small></div>
    </div>
</div>
<div class="side-foot">
    <div class="side-foot-title">💡 TIPS CEPAT</div>
    <p>Buka menu <b>Input &amp; Perhitungan Risiko</b>, isi data pengamatan, lalu tekan tombol hitung untuk melihat skor risikonya.</p>
    <div class="side-version">FloodIntel v1.0 · Praktikum 11–16</div>
</div>
"""

# Palet warna grafik selaras dengan tema
WARNA_GRAFIK = ["#22d3ee", "#60a5fa", "#a78bfa", "#fbbf24", "#34d399", "#fb7185"]

# Konfigurasi matplotlib agar grafik menyatu dengan latar gelap
MATPLOTLIB_THEME = {
    "figure.facecolor": "#08243c",
    "axes.facecolor": "#0a2b45",
    "axes.edgecolor": "#38bdf8",
    "axes.labelcolor": "#c7e2f2",
    "axes.titlecolor": "#eaf8ff",
    "text.color": "#eaf8ff",
    "xtick.color": "#a9d2e8",
    "ytick.color": "#a9d2e8",
    "grid.color": "#1e4b6b",
    "legend.facecolor": "#0a2b45",
    "legend.edgecolor": "#1e4b6b",
    "legend.fontsize": 9,
}
