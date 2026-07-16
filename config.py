"""
config.py — Semua konstanta, label, dan pengaturan aplikasi GRADE.
================================================================
Edit file ini jika ingin mengubah:
  - Nama aplikasi / subtitle
  - Kredensial login
  - Label kategori kondisi rel
  - Warna & ikon
"""

from pathlib import Path

# ── Lokasi data ──────────────────────────────────────────────
DATA_DIR = Path(__file__).parent
XAI_DIR = DATA_DIR / "output-XAI" if (DATA_DIR / "output-XAI").exists() else (DATA_DIR / "outputXAI" if (DATA_DIR / "outputXAI").exists() else DATA_DIR)

# ── Identitas aplikasi ───────────────────────────────────────
APP_TITLE    = "GRADE"
APP_SUBTITLE = "Geometri RAilway DEgradation"
APP_DESC     = "Sistem Prediksi Degradasi Jalan Rel — DAOP 2 Bandung"
APP_ICON     = "🚆"

# ── Kredensial login (username: password) ────────────────────
# Tambahkan baris baru untuk menambah user
USERS = {
    "superadmin": "superadmin",
    # "operator":  "kai2025",   # contoh tambah user
}

# ── Label kategori kondisi rel ───────────────────────────────
# Kat 1–4 sesuai standar KAI
KAT_LABEL = {
    1: "Sangat Baik",
    2: "Baik",
    3: "Cukup",
    4: "Perlu Tindakan",
}

# ── Ramp warna untuk kategori (hijau→merah) ──────────────────
COLOR_RAMP = ["#0ea968", "#e0b90c", "#e08e0b", "#d6483f", "#b5342c"]

# ── Ikon sidebar (SVG inline) ────────────────────────────────
RAIL_ICON = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
    'stroke-linejoin="round"><rect x="4" y="3" width="16" height="18" rx="2"/>'
    '<path d="M4 11h16"/><path d="M12 3v18"/></svg>'
)

KAI_LOGO_SVG = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 294.74 124.22">
    <defs>
        <style>
            .kai-w{fill:#ffffff;}
            .kai-o{fill:#ed6b23;}
        </style>
    </defs>
    <g id="Layer_2">
        <g id="Layer_1-2">
            <path class="kai-w" d="M99.58,124.22h28.56l-6.55-10.77Zm16.67-19.53L86.56,55.91,144.12,0H98.65a13.65,13.65,0,0,0-9.54,3.88L48.79,43.28,53.33,0H12.27L0,116.81a6.71,6.71,0,0,0,6.68,7.42h33.6L43.07,98,55.45,86l21.78,34.43a8.13,8.13,0,0,0,6.87,3.78H99.58l7.81-15.57Z"/>
            <path class="kai-o" d="M141,124.22l55.61-33.81,7.08,28.71a6.71,6.71,0,0,0,6.52,5.11h36L230.13,70l61.24-37.24.26-2.5-192,93.95Zm83.38-73.65L209.37,0H174a19.52,19.52,0,0,0-17.45,10.77L106,111.37,292,26.52l.29-2.85ZM164.6,74.24,177,48l3.27-7.25a2.23,2.23,0,0,1,4.19.38l5.67,23Z"/>
            <path class="kai-w" d="M269.53,0a19.52,19.52,0,0,0-19.41,17.49l-2.5,23.88,44.69-17.7L294.74,0Zm-30.6,124.22h43l9.42-91.45L245.6,60.61Z"/>
        </g>
    </g>
</svg>
"""

# ── Label nama fitur teknis → bahasa operasional ─────────────
# Dipakai di grafik "Faktor Paling Berpengaruh"
FEATURE_LABELS = {
    "TQI_CAT_t":     "Kategori kondisi rel saat ini",
    "TQI_x_MAX":     "Nilai kondisi maksimum historis",
    "SKILU_3M_t":    "Lendutan vertikal rel (Skilu 3M)",
    "LEST_RT_t":     "Pelebaran rel (Lestringan)",
    "N_EXCEED_KAT3": "Frekuensi lewat ambang Kat 3",
    "PERT_t":        "Pertinggian rel",
    "KM_start":      "Lokasi KM",
    "STD_PARAM_t":   "Variasi parameter rel",
    "ANG_RT_t":      "Angkatan rel",
}
