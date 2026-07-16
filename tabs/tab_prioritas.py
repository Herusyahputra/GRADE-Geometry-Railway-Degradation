"""
tabs/tab_prioritas.py — Tab 2: Prioritas Pemeliharaan
======================================================
Edit file ini jika ingin mengubah:
  - Ambang batas tingkat risiko (merah/oranye/kuning/hijau)
  - Kolom yang ditampilkan di tabel prioritas
  - Jumlah default segmen yang ditampilkan
"""

import streamlit as st


# ── Batas tingkat risiko ──────────────────────────────────────
# Ubah angka ini jika definisi risiko berubah
BATAS_SANGAT_TINGGI = 0.80   # >= 80 % probabilitas
BATAS_TINGGI        = 0.60   # >= 60 %
BATAS_SEDANG        = 0.40   # >= 40 %


def _level_risiko(prob):
    if prob >= BATAS_SANGAT_TINGGI: return "🔴 Sangat Tinggi"
    if prob >= BATAS_TINGGI:        return "🟠 Tinggi"
    if prob >= BATAS_SEDANG:        return "🟡 Sedang"
    return "🟢 Rendah"


# ─────────────────────────────────────────────────────────────
def render(priority_df, jalur_filter):
    """
    Render isi Tab 2.
    priority_df   : DataFrame maintenance_priority (belum difilter).
    jalur_filter  : list jalur yang dipilih di sidebar ([] = semua).
    """

    st.markdown("""
    <div class="sec-header">
        <div class="sec-icon risk">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                 stroke-linecap="round" stroke-linejoin="round">
                 <path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/>
                 <line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
        </div>
        <h2>Segmen Rel yang Perlu Segera Diperhatikan</h2>
        <span class="sec-desc">Diurutkan dari risiko penurunan kondisi tertinggi</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:var(--warning-bg); border:1px solid var(--warning); border-radius:8px;
                padding:0.75rem 1rem; font-size:0.82rem; color:var(--ink-soft); margin-bottom:1rem;">
        <strong>Cara membaca daftar ini:</strong> Segmen paling atas adalah yang <em>paling mendesak</em>
        untuk diperiksa. Semakin tinggi <em>Risiko Degradasi</em>, semakin besar kemungkinan kondisi rel
        akan menurun pada periode berikutnya.
    </div>
    """, unsafe_allow_html=True)

    if priority_df is None:
        st.info("File maintenance_priority.csv tidak ditemukan.")
        return

    # ── Filter & urutkan ─────────────────────────────────────
    df = priority_df.copy()
    if jalur_filter and "JALUR" in df.columns:
        df = df[df["JALUR"].isin(jalur_filter)]
    if "PRED_DEGRADED_PROB" in df.columns:
        df = df.sort_values("PRED_DEGRADED_PROB", ascending=False)

    top_n = st.slider("Tampilkan berapa segmen teratas?", 5, 100, 20)
    top   = df.head(top_n).copy()

    if "PRED_DEGRADED_PROB" in top.columns:
        top["Tingkat Risiko"] = top["PRED_DEGRADED_PROB"].apply(_level_risiko)

    # ── Tabel ────────────────────────────────────────────────
    _show_table(top)

    # ── Ringkasan kartu risiko ───────────────────────────────
    if "Tingkat Risiko" in top.columns:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("**Ringkasan tingkat risiko dari daftar di atas:**")
        _show_risk_cards(top)


# ── Helper: tabel prioritas ───────────────────────────────────
def _show_table(top):
    col_map = {
        "SEGMENT_ID":        "ID Segmen",
        "JALUR":             "Jalur",
        "KM_start":          "KM Awal",
        "PRED_TQI":          "Prediksi Nilai TQI",
        "PRED_DEGRADED_PROB":"Risiko Degradasi (%)",
        "Tingkat Risiko":    "Tingkat Risiko",
    }
    show = [c for c in col_map if c in top.columns]
    out  = top[show].copy().rename(columns=col_map)

    if "Risiko Degradasi (%)" in out.columns:
        out["Risiko Degradasi (%)"] = out["Risiko Degradasi (%)"].apply(lambda x: f"{x*100:.0f}%")
    if "Prediksi Nilai TQI" in out.columns:
        out["Prediksi Nilai TQI"] = out["Prediksi Nilai TQI"].round(1)

    st.dataframe(out, use_container_width=True, height=360, hide_index=True)
    st.download_button(
        "Unduh Daftar Prioritas (CSV)",
        data=top.to_csv(index=False).encode("utf-8"),
        file_name="prioritas_pemeliharaan.csv", mime="text/csv",
    )


# ── Helper: kartu ringkasan risiko ────────────────────────────
def _show_risk_cards(top):
    counts = top["Tingkat Risiko"].value_counts()
    config = [
        ("🔴 Sangat Tinggi", "r-critical", "#d6483f", "Paling mendesak"),
        ("🟠 Tinggi",        "r-high",     "#e08e0b", "Perlu segera dicek"),
        ("🟡 Sedang",        "r-medium",   "#d1a80c", "Pantau berkala"),
        ("🟢 Rendah",        "r-low",      "#0ea968", "Relatif aman"),
    ]
    for col, (label, cls, color, desc) in zip(st.columns(4), config):
        with col:
            st.markdown(f"""
            <div class="risk-card {cls}">
                <div class="risk-label">{label}</div>
                <div class="risk-count" style="color:{color};">{counts.get(label, 0)} segmen</div>
                <div style="font-size:0.68rem; color:var(--label); margin-top:0.2rem;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)
