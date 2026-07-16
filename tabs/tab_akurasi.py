"""
tabs/tab_akurasi.py — Tab 3: Akurasi Sistem Prediksi
======================================================
Edit file ini jika ingin mengubah:
  - Ambang batas penilaian "Sangat Baik / Cukup / Perlu Peningkatan"
  - Penjelasan teks di bawah setiap grafik
  - Grafik mana yang ditampilkan
"""

import plotly.graph_objects as go
import streamlit as st

from config import DATA_DIR, XAI_DIR, FEATURE_LABELS


# ── Ambang penilaian akurasi ──────────────────────────────────
# Ubah angka ini jika patokan "Sangat Baik" berubah
def _grade(val, batas_atas, batas_bawah):
    if val >= batas_atas: return "Sangat Baik"
    if val >= batas_bawah: return "Cukup"
    return "Perlu Peningkatan"


# ─────────────────────────────────────────────────────────────
def render(metrics, feature_imp_df):
    """
    Render isi Tab 3.
    metrics        : dict hasil load metrics.json
    feature_imp_df : DataFrame feature_importance (bisa None)
    """

    st.markdown("""
    <div class="sec-header">
        <div class="sec-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                 stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
        </div>
        <h2>Seberapa Akurat Sistem Prediksi Ini?</h2>
        <span class="sec-desc">Hasil pengujian terhadap data yang sudah diketahui kondisi aktualnya</span>
    </div>
    """, unsafe_allow_html=True)

    # ── Penjelasan cara pengujian ──────────────────────────────
    n_train = metrics.get("n_data_total", 0) - metrics.get("n_test", 0)
    n_test  = metrics.get("n_test", 0)

    st.markdown(f"""

    """, unsafe_allow_html=True)

    # ── 3 kartu akurasi ────────────────────────────────────────
    r2   = metrics["regression"]["r2"]
    rmse = metrics["regression"]["rmse"]
    acc  = metrics["classification"]["bal_acc"]
    auc  = metrics["binary_degraded"]["auc"]

    ka1, ka2, ka3 = st.columns(3)
    with ka1:
        g = _grade(r2, 0.75, 0.50)
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Akurasi Prediksi Nilai Kondisi Rel</div>
            <div class="kpi-value">{r2*100:.0f}%</div>
            <div class="kpi-hint">{g} — rata-rata meleset ±{rmse:.1f} unit TQI</div>
        </div>
        """, unsafe_allow_html=True)

    with ka2:
        g = _grade(acc, 0.75, 0.55)
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Akurasi Prediksi Kategori Kondisi</div>
            <div class="kpi-value">{acc*100:.0f}%</div>
            <div class="kpi-hint">{g} — prediksi benar Kat 1–4</div>
        </div>
        """, unsafe_allow_html=True)

    with ka3:
        g = _grade(auc, 0.85, 0.70)
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Akurasi Deteksi Penurunan Kondisi</div>
            <div class="kpi-value">{auc*100:.0f}%</div>
            <div class="kpi-hint">{g} — mendeteksi segmen yang akan menurun</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("**Grafik Bukti: Prediksi vs Kondisi Nyata**")

    # ── Grafik kiri ───────────────────────────────────────────
    c1, c2 = st.columns(2)
    with c1:
        _img_card(
            "Prediksi vs Aktual — Nilai TQI",
            "Titik mendekati garis diagonal = prediksi tepat. Makin tersebar = makin besar penyimpangan.",
            "scatter_actual_prediction.png",
        )
        _img_card(
            "Prediksi vs Aktual — Kategori Kondisi",
            "Kotak diagonal dominan berarti sistem berhasil memprediksi kategori dengan benar.",
            "confusion_matrix.png",
        )

    # ── Grafik kanan ──────────────────────────────────────────
    with c2:
        _img_card(
            "Distribusi Selisih Prediksi",
            "Idealnya kurva menumpuk di angka 0. Makin simetris dan sempit = makin akurat.",
            "residual.png",
        )
        _feature_importance_chart(feature_imp_df)


# ── Helper: tampilkan gambar dalam card ───────────────────────
def _img_card(title, caption, filename):
    st.markdown(f"""
    <div class="card">
        <div class="card-title"><span class="bar"></span> {title}</div>
        <div style="font-size:0.75rem; color:var(--label); margin-bottom:0.5rem;">{caption}</div>
    """, unsafe_allow_html=True)

    # Cari di XAI_DIR terlebih dahulu
    path = XAI_DIR / filename
    if not path.exists():
        path = DATA_DIR / filename

    if path.exists():
        st.image(str(path), use_container_width=True)
    else:
        st.info(f"File {filename} tidak ditemukan.")

    st.markdown("</div>", unsafe_allow_html=True)


# ── Helper: grafik faktor paling berpengaruh ─────────────────
def _feature_importance_chart(df):
    st.markdown("""
    <div class="card">
        <div class="card-title"><span class="bar"></span> Faktor Paling Berpengaruh pada Kondisi Rel</div>
        <div style="font-size:0.75rem; color:var(--label); margin-bottom:0.5rem;">
            Semakin panjang batang, semakin besar pengaruh faktor tersebut dalam menentukan prediksi.
        </div>
    """, unsafe_allow_html=True)

    if df is not None:
        top = df.head(8).copy()
        top["Label"] = top["Feature"].apply(
            lambda x: FEATURE_LABELS.get(x, x.replace("_", " "))
        )
        fig = go.Figure([go.Bar(
            x=top["Mean_SHAP"], y=top["Label"], orientation="h",
            marker=dict(color=top["Mean_SHAP"], colorscale=[[0, "#a9c4de"], [1, "#0f2b46"]]),
        )])
        fig.update_layout(
            font=dict(family="Inter, sans-serif", size=11, color="#1a2332"),
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=220, r=20, t=10, b=20), height=360,
            xaxis_title="Tingkat Pengaruh",
            xaxis=dict(gridcolor="rgba(0,0,0,0.04)"),
            yaxis=dict(autorange="reversed"), showlegend=False,
        )
        st.plotly_chart(fig, use_container_width=True, theme=None)
    else:
        st.info("File feature_importance.csv tidak ditemukan.")

    st.markdown("</div>", unsafe_allow_html=True)
