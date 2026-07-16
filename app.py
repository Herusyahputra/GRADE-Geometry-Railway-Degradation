"""
app.py — Entry point dashboard GRADE.
======================================
File ini hanya sebagai "penghubung" antar modul.
Hampir tidak perlu diubah — semua konten ada di file lain:

  config.py        → nama aplikasi, kredensial, label
  styles.py        → tampilan / CSS
  auth.py          → halaman login
  data_loader.py   → baca file data
  tabs/
    tab_kondisi.py   → Tab 1: Kondisi & Prediksi Segmen
    tab_prioritas.py → Tab 2: Prioritas Pemeliharaan
    tab_akurasi.py   → Tab 3: Akurasi Sistem Prediksi
"""

import streamlit as st

from config import APP_TITLE, APP_SUBTITLE, APP_ICON, RAIL_ICON, KAI_LOGO_SVG
from styles import inject_css
from auth import show_login_page, logout_button
from data_loader import load_all
from tabs import tab_kondisi, tab_prioritas, tab_akurasi

# ── Konfigurasi halaman ───────────────────────────────────────
st.set_page_config(
    page_title=f"{APP_TITLE} — {APP_SUBTITLE}",
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()

# ── Login ─────────────────────────────────────────────────────
show_login_page()   # berhenti di sini jika belum login

# ── Muat data ─────────────────────────────────────────────────
metrics, prediction_df, priority_df, feature_imp_df = load_all()

# ── Guard: tampilkan pesan jika file data belum ada ───────────
if metrics is None or prediction_df is None:
    st.markdown("""
    <div class="guard-panel">
        <div class="guard-icon">
            <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#d6483f"
                 stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                 <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                 <polyline points="14 2 14 8 20 8"/>
                 <line x1="12" y1="18" x2="12" y2="12"/><line x1="12" y1="9" x2="12.01" y2="9"/></svg>
        </div>
        <div class="guard-title">Data Belum Tersedia</div>
        <div class="guard-desc">
            File <code>metrics.json</code> atau <code>prediction_result.csv</code>
            belum ditemukan di folder yang sama dengan <code>app.py</code>.
        </div>
        <div class="guard-steps">
            <strong>Langkah yang perlu dilakukan:</strong><br>
            1. Buka notebook Google Colab penelitian<br>
            2. Jalankan cell <code># 19. EXPORT DASHBOARD DATA</code><br>
            3. Download semua file hasil ekspor<br>
            4. Letakkan file tersebut sejajar dengan <code>app.py</code>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""
    <div style="border-bottom:1px solid rgba(255,255,255,0.08); padding-bottom:1.2rem; margin-bottom:1.2rem; text-align: center;">
        <div style="width: 90px; margin: 0 auto 0.75rem auto;">{KAI_LOGO_SVG}</div>
        <div style="font-size:1.6rem; font-weight:800; color:#ffffff; letter-spacing:0.05em; line-height:1;">{APP_TITLE}</div>
        <div style="font-size:0.72rem; color:#93aec6; margin-top:0.3rem;">{APP_SUBTITLE}</div>
    </div>
    """, unsafe_allow_html=True)

    logout_button()

    st.markdown("---")
    st.markdown("**Saring berdasarkan Jalur**")
    jalur_options  = sorted(prediction_df["JALUR"].dropna().unique().tolist())
    jalur_selected = st.multiselect("Jalur", jalur_options, default=[], label_visibility="collapsed")
    st.markdown('<div class="sidebar-hint">Biarkan kosong untuk melihat semua jalur</div>', unsafe_allow_html=True)
    st.markdown("---")

# ── Filter data ───────────────────────────────────────────────
filtered_df = prediction_df.copy()
if jalur_selected:
    filtered_df = filtered_df[filtered_df["JALUR"].isin(jalur_selected)]

with st.sidebar:
    st.markdown(f"""
    <div class="sidebar-stat">
        <div class="sidebar-stat-label">Segmen Ditampilkan</div>
        <div class="sidebar-stat-value">{len(filtered_df):,}</div>
        <div class="sidebar-stat-detail">dari {len(prediction_df):,} total segmen rel</div>
    </div>
    """, unsafe_allow_html=True)

# ── Hero header ───────────────────────────────────────────────
total      = len(prediction_df)
deg_total  = int(prediction_df["PRED_DEGRADED"].sum()) if "PRED_DEGRADED" in prediction_df.columns else 0
ok_total   = total - deg_total

st.markdown(f"""
<div class="hero-header">
    <div class="hero-title">{APP_TITLE} &mdash; Sistem Prediksi Degradasi Jalan Rel</div>
    <div class="hero-subtitle">DAOP 2 Bandung &mdash; Alat bantu pemantauan dan perencanaan pemeliharaan rel</div>
    <div class="hero-badges">
        <span class="hero-badge"><span class="badge-dot"></span> Total Segmen Rel: <strong>{total:,}</strong></span>
        <span class="hero-badge"><span class="badge-dot" style="background:#d6483f;"></span> Diprediksi Menurun: <strong>{deg_total:,}</strong></span>
        <span class="hero-badge"><span class="badge-dot" style="background:#0ea968;"></span> Kondisi Normal: <strong>{ok_total:,}</strong></span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── KPI 3 kartu ───────────────────────────────────────────────
high_risk = metrics.get("high_risk", 0)
pct_ok    = (ok_total / total * 100) if total > 0 else 0

ka1, ka2, ka3 = st.columns(3)
with ka1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Total Segmen Rel Dipantau</div>
        <div class="kpi-value">{total:,}</div>
        <div class="kpi-hint">Seluruh segmen rel DAOP 2 Bandung</div>
    </div>""", unsafe_allow_html=True)
with ka2:
    st.markdown(f"""
    <div class="kpi-card is-risk">
        <div class="kpi-label">Perlu Prioritas Pemeliharaan</div>
        <div class="kpi-value">{high_risk:,}</div>
        <div class="kpi-hint">Diprediksi berisiko tinggi mengalami degradasi</div>
    </div>""", unsafe_allow_html=True)
with ka3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Segmen Kondisi Baik</div>
        <div class="kpi-value">{pct_ok:.1f}%</div>
        <div class="kpi-hint">Tidak diprediksi mengalami penurunan kondisi</div>
    </div>""", unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs([
    "Kondisi & Prediksi Segmen",
    "Prioritas Pemeliharaan",
    "Akurasi Sistem Prediksi",
])

with tab1:
    tab_kondisi.render(filtered_df)

with tab2:
    tab_prioritas.render(priority_df, jalur_selected)

with tab3:
    tab_akurasi.render(metrics, feature_imp_df)

# ── Footer ────────────────────────────────────────────────────
st.markdown(f"""
<div class="dash-footer">
    <div class="dash-footer-title">{APP_TITLE} &mdash; {APP_SUBTITLE}</div>
    <div class="dash-footer-sub">DAOP 2 Bandung &mdash; Sistem Prediksi Degradasi Jalan Rel</div>
    <div class="dash-footer-note">
        Hasil prediksi bersifat informatif sebagai alat bantu perencanaan pemeliharaan.
        Keputusan akhir tetap pada petugas teknis yang berwenang.
    </div>
</div>
""", unsafe_allow_html=True)
