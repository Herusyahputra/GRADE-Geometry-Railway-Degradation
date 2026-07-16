"""
tabs/tab_kondisi.py — Tab 1: Kondisi & Prediksi Segmen
=======================================================
Edit file ini jika ingin mengubah:
  - Grafik distribusi kondisi rel
  - Form "cek kondisi segmen tertentu"
  - Kolom yang ditampilkan di tabel
"""

import plotly.graph_objects as go
import streamlit as st

from config import KAT_LABEL


# ── Layout Plotly (dipakai semua grafik di tab ini) ──────────
_LAYOUT = dict(
    font=dict(family="Inter, sans-serif", size=11, color="#1a2332"),
    plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=40, r=20, t=35, b=65),
    xaxis=dict(gridcolor="rgba(0,0,0,0.04)"),
    yaxis=dict(gridcolor="rgba(0,0,0,0.04)"),
)


def _severity_ramp(n):
    stops = ["#0ea968", "#e0b90c", "#e08e0b", "#d6483f", "#b5342c"]
    if n <= 1: return [stops[0]]
    if n <= len(stops):
        return [stops[round(i * (len(stops)-1) / (n-1))] for i in range(n)]
    return [stops[i % len(stops)] for i in range(n)]


# ─────────────────────────────────────────────────────────────
def render(df):
    """
    Render isi Tab 1.
    df : DataFrame hasil prediksi (sudah difilter oleh sidebar).
    """

    # ── Grafik ringkasan ──────────────────────────────────────
    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="card">
            <div class="card-title"><span class="bar"></span> Tingkat Kondisi Rel — Hasil Prediksi</div>
            <div style="font-size:0.78rem; color:var(--label); margin-bottom:0.75rem;">
                Kat 1 = Sangat Baik &nbsp;|&nbsp; Kat 2 = Baik &nbsp;|&nbsp; Kat 3 = Cukup &nbsp;|&nbsp; Kat 4 = Perlu Tindakan
            </div>
        """, unsafe_allow_html=True)

        if "PRED_CAT" in df.columns:
            cat_map  = {1: "Kat 1\nSangat Baik", 2: "Kat 2\nBaik", 3: "Kat 3\nCukup", 4: "Kat 4\nPerlu Tindakan"}
            counts   = df["PRED_CAT"].value_counts().sort_index().rename_axis("K").reset_index(name="N")
            counts["K"] = counts["K"].apply(lambda x: cat_map.get(x, f"Kat {x}"))
            fig = go.Figure([go.Bar(
                x=counts["K"], y=counts["N"],
                marker=dict(color=_severity_ramp(len(counts))),
                text=counts["N"], textposition="outside",
                textfont=dict(size=12, color="#1a2332"),
            )])
            fig.update_layout(**_LAYOUT, height=340,
                xaxis_title="Kategori Kondisi", yaxis_title="Jumlah Segmen", showlegend=False)
            st.plotly_chart(fig, use_container_width=True, theme=None)

        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="card">
            <div class="card-title"><span class="bar"></span> Berapa Segmen yang Diprediksi Akan Menurun?</div>
            <div style="font-size:0.78rem; color:var(--label); margin-bottom:0.75rem;">
                <strong style="color:#d6483f;">Menurun</strong> berarti kondisi geometri rel 
                diperkirakan turun kategori pada pemantauan berikutnya.
            </div>
        """, unsafe_allow_html=True)

        if "PRED_DEGRADED" in df.columns:
            deg = (
                df["PRED_DEGRADED"].map({0: "Kondisi Terjaga", 1: "Diprediksi Menurun"})
                .value_counts().rename_axis("S").reset_index(name="N")
            )
            fig = go.Figure([go.Pie(
                labels=deg["S"], values=deg["N"], hole=0.5,
                marker=dict(colors=["#0ea968", "#d6483f"], line=dict(color="#fff", width=2)),
                textinfo="percent", textfont=dict(size=12),
            )])
            fig.update_layout(
                height=340, margin=dict(l=30, r=30, t=30, b=50),
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Inter, sans-serif", size=11, color="#1a2332"),
                showlegend=True,
                legend=dict(orientation="h", yanchor="bottom", y=-0.18, xanchor="center", x=0.5),
            )
            st.plotly_chart(fig, use_container_width=True, theme=None)

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Cek segmen tertentu ───────────────────────────────────
    st.markdown("""
    <div class="sec-header">
        <div class="sec-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                 stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
        </div>
        <h2>Cek Kondisi Segmen Rel Tertentu</h2>
        <span class="sec-desc">Pilih jalur dan segmen untuk detail prediksi</span>
    </div>
    """, unsafe_allow_html=True)

    jalurs = sorted(df["JALUR"].dropna().unique().tolist())
    if jalurs:
        col1, col2 = st.columns(2)
        with col1:
            jalur = st.selectbox("Pilih Jalur Rel", jalurs)
        segs = df[df["JALUR"] == jalur]["SEGMENT_ID"].tolist()
        with col2:
            seg_id = st.selectbox("Pilih Segmen", segs) if segs else None

        if seg_id:
            _show_segment_detail(df, seg_id)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Tabel semua segmen ────────────────────────────────────
    st.markdown("""
    <div class="sec-header">
        <div class="sec-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                 stroke-linecap="round" stroke-linejoin="round">
                 <rect x="3" y="3" width="18" height="18" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/>
                 <line x1="3" y1="15" x2="21" y2="15"/><line x1="9" y1="3" x2="9" y2="21"/></svg>
        </div>
        <h2>Data Seluruh Segmen Rel</h2>
        <span class="sec-desc">Filter jalur via sidebar untuk mempersempit tampilan</span>
    </div>
    """, unsafe_allow_html=True)

    _show_table(df)


# ── Helper: detail satu segmen ────────────────────────────────
def _show_segment_detail(df, seg_id):
    seg = df[df["SEGMENT_ID"] == seg_id].iloc[0]
    is_down     = seg["PRED_DEGRADED"] == 1
    status_text = "⚠️ DIPREDIKSI MENURUN — Perlu Perhatian" if is_down else "✅ KONDISI TERJAGA"
    clr         = "var(--danger)"  if is_down else "var(--success)"
    bg          = "var(--danger-bg)" if is_down else "var(--success-bg)"
    prob_pct    = seg["PRED_DEGRADED_PROB"] * 100
    yakin       = "Sangat yakin" if prob_pct >= 80 else ("Cukup yakin" if prob_pct >= 60 else "Kemungkinan sedang")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"""
        <div class="card">
            <div class="card-title"><span class="bar"></span> Informasi Lokasi Segmen</div>
            <table style="width:100%; border-collapse:collapse; font-size:0.88rem;">
                <tr style="border-bottom:1px solid var(--border);"><td style="padding:7px 0; color:var(--label);">Jalur</td>
                    <td style="padding:7px 0; font-weight:600; text-align:right;">{seg['JALUR']}</td></tr>
                <tr style="border-bottom:1px solid var(--border);"><td style="padding:7px 0; color:var(--label);">KM Awal</td>
                    <td style="padding:7px 0; font-weight:600; text-align:right; font-family:var(--font-mono);">{seg['KM_start']}</td></tr>
                <tr style="border-bottom:1px solid var(--border);"><td style="padding:7px 0; color:var(--label);">Lintas</td>
                    <td style="padding:7px 0; font-weight:600; text-align:right;">{seg['LINTAS']}</td></tr>
                <tr><td style="padding:7px 0; color:var(--label);">Kondisi Saat Ini</td>
                    <td style="padding:7px 0; font-weight:600; text-align:right;">
                        Kat {seg['TQI_CAT_t']} — {KAT_LABEL.get(int(seg['TQI_CAT_t']), '-')}</td></tr>
            </table>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="card">
            <div class="card-title"><span class="bar"></span> Prediksi Sistem</div>
            <div style="background:{bg}; border:1px solid {clr}; border-radius:8px;
                        padding:1rem; text-align:center; margin-bottom:0.8rem;">
                <div style="font-size:1rem; font-weight:800; color:{clr};">{status_text}</div>
                <div style="font-size:0.78rem; color:var(--ink-soft); margin-top:0.4rem;">
                    Tingkat keyakinan: <strong>{prob_pct:.0f}%</strong> ({yakin})
                </div>
            </div>
            <table style="width:100%; border-collapse:collapse; font-size:0.88rem;">
                <tr style="border-bottom:1px solid var(--border);"><td style="padding:7px 0; color:var(--label);">Prediksi Nilai TQI</td>
                    <td style="padding:7px 0; font-weight:600; text-align:right; font-family:var(--font-mono);">{seg['PRED_TQI']:.1f}</td></tr>
                <tr style="border-bottom:1px solid var(--border);"><td style="padding:7px 0; color:var(--label);">Nilai TQI Aktual</td>
                    <td style="padding:7px 0; font-weight:600; text-align:right; font-family:var(--font-mono);">{seg['TQI_NEXT']:.1f}</td></tr>
                <tr><td style="padding:7px 0; color:var(--label);">Prediksi Kategori</td>
                    <td style="padding:7px 0; font-weight:600; text-align:right;">
                        Kat {seg['PRED_CAT']} — {KAT_LABEL.get(int(seg['PRED_CAT']), '-')}</td></tr>
            </table>
        </div>
        """, unsafe_allow_html=True)


# ── Helper: tabel semua segmen ────────────────────────────────
def _show_table(df):
    cols = ["SEGMENT_ID", "JALUR", "KM_start", "TQI_CAT_t",
            "PRED_TQI", "PRED_CAT", "PRED_DEGRADED", "PRED_DEGRADED_PROB"]
    cols = [c for c in cols if c in df.columns]
    if not cols:
        return

    out = df[cols].copy().rename(columns={
        "SEGMENT_ID":        "ID Segmen",
        "JALUR":             "Jalur",
        "KM_start":          "KM Awal",
        "TQI_CAT_t":         "Kondisi Saat Ini",
        "PRED_TQI":          "Prediksi TQI",
        "PRED_CAT":          "Prediksi Kategori",
        "PRED_DEGRADED":     "Akan Menurun?",
        "PRED_DEGRADED_PROB":"Keyakinan",
    })

    if "Akan Menurun?" in out.columns:
        out["Akan Menurun?"] = out["Akan Menurun?"].map({0: "Tidak", 1: "Ya"})
    if "Prediksi Kategori" in out.columns:
        out["Prediksi Kategori"] = out["Prediksi Kategori"].apply(lambda x: f"Kat {x}")
    if "Kondisi Saat Ini" in out.columns:
        out["Kondisi Saat Ini"] = out["Kondisi Saat Ini"].apply(lambda x: f"Kat {x}")
    if "Keyakinan" in out.columns:
        out["Keyakinan"] = out["Keyakinan"].apply(lambda x: f"{x*100:.0f}%")

    st.dataframe(out, use_container_width=True, height=360, hide_index=True)
    st.download_button(
        "Unduh Data (CSV)",
        data=df[cols].to_csv(index=False).encode("utf-8"),
        file_name="hasil_prediksi_grade.csv", mime="text/csv",
    )
