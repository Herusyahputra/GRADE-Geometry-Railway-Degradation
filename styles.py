"""
styles.py — Seluruh CSS untuk dashboard GRADE.
================================================
Edit file ini jika ingin mengubah tampilan visual:
  - Warna, font, ukuran
  - Kartu (card, kpi-card, risk-card)
  - Header hero, sidebar, footer
  - Efek hover & animasi
"""

import streamlit as st


def inject_css():
    """Menyuntikkan seluruh CSS ke dalam halaman Streamlit."""
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=IBM+Plex+Mono:wght@500;600;700&display=swap');

        :root {
            --navy-900: #0a1628;
            --navy-800: #0f2b46;
            --navy-700: #1a4a73;
            --accent:   #2d6ca8;
            --accent-soft: #e8f0f9;

            --success:    #0ea968;
            --success-bg: #e3f7ee;
            --warning:    #e08e0b;
            --warning-bg: #fdf1dc;
            --danger:     #d6483f;
            --danger-bg:  #fbe9e7;

            --ink:      #0f172a;
            --ink-soft: #334155;
            --label:    #475569;
            --border:   #e2e8f0;
            --bg:       #f4f6fb;
            --surface:  #ffffff;

            --font-ui:   'Inter', -apple-system, sans-serif;
            --font-mono: 'IBM Plex Mono', Consolas, monospace;

            --radius-sm: 8px;
            --radius-md: 10px;
            --radius-lg: 14px;
            --shadow-sm: 0 1px 2px rgba(15,43,70,0.06);
            --shadow-md: 0 6px 20px rgba(15,43,70,0.08);
        }

        *, *::before, *::after { box-sizing: border-box; }
        .stApp { background: var(--bg); font-family: var(--font-ui); }
        #MainMenu, header[data-testid="stHeader"], footer { visibility: hidden; }
        .block-container { padding-top: 1.5rem; max-width: 1320px; }

        /* ── Sidebar ── */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, var(--navy-800) 0%, var(--navy-900) 100%) !important;
            border-right: 1px solid rgba(255,255,255,0.06);
        }
        [data-testid="stSidebar"] * { color: #c9d6e3 !important; font-family: var(--font-ui) !important; }
        [data-testid="stSidebar"] .stMultiSelect [data-baseweb="select"] {
            background: rgba(255,255,255,0.04) !important;
            border: 1px solid rgba(255,255,255,0.12) !important;
            border-radius: var(--radius-sm) !important;
        }
        [data-testid="stSidebar"] .stMultiSelect [data-baseweb="tag"] {
            background: rgba(96,165,250,0.18) !important;
            border: 1px solid rgba(96,165,250,0.3) !important;
        }
        [data-testid="stSidebar"] hr { border-color: rgba(255,255,255,0.08) !important; margin: 1rem 0 !important; }
        .sidebar-hint { font-size: 0.72rem; color: #5a7a97 !important; margin-top: -0.4rem; }
        .sidebar-stat {
            background: rgba(96,165,250,0.08); border: 1px solid rgba(96,165,250,0.16);
            border-radius: var(--radius-md); padding: 0.85rem; text-align: center;
        }
        .sidebar-stat-label { font-size: 0.66rem; color: #5a7a97; text-transform: uppercase; letter-spacing: 0.06em; font-weight: 600; }
        .sidebar-stat-value { font-size: 1.3rem; font-weight: 600; color: #60a5fa; margin: 0.15rem 0; font-family: var(--font-mono); }
        .sidebar-stat-detail { font-size: 0.74rem; color: #5a7a97; }

        /* ── Hero header ── */
        .hero-header {
            background: linear-gradient(135deg, var(--navy-900) 0%, var(--navy-700) 100%);
            padding: 2rem 2.25rem; border-radius: var(--radius-lg);
            margin-bottom: 1.5rem; box-shadow: var(--shadow-md);
        }
        .hero-title   { color: #fff; font-size: 1.6rem; font-weight: 700; letter-spacing: -0.02em; line-height: 1.25; }
        .hero-subtitle{ color: #93aec6; font-size: 0.86rem; margin-top: 0.4rem; }
        .hero-badges  { display: flex; gap: 0.5rem; margin-top: 1.15rem; flex-wrap: wrap; }
        .hero-badge {
            background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12);
            padding: 0.3rem 0.8rem; border-radius: 100px; font-size: 0.74rem;
            color: #a9bdd1; font-weight: 500; display: inline-flex; align-items: center; gap: 0.45rem;
        }
        .hero-badge .badge-dot { width: 5px; height: 5px; border-radius: 50%; display: inline-block; background: #60a5fa; }
        .hero-badge strong { color: #fff; font-weight: 600; font-family: var(--font-mono); font-size: 0.72rem; }

        /* ── Tabs ── */
        .stTabs [data-baseweb="tab-list"] {
            gap: 0; background: var(--surface); border: 1px solid var(--border);
            border-radius: var(--radius-md); padding: 4px; margin-top: 1rem; margin-bottom: 1.25rem;
            box-shadow: var(--shadow-sm);
        }
        .stTabs [data-baseweb="tab"] {
            background: transparent; border: none; border-radius: 8px;
            padding: 0.6rem 1.1rem; font-weight: 600; font-size: 0.82rem;
            color: var(--ink-soft); transition: all 0.15s; white-space: nowrap;
        }
        .stTabs [data-baseweb="tab"]:hover { color: var(--ink); background: var(--bg); }
        .stTabs [aria-selected="true"] {
            color: #ffffff !important; background-color: var(--navy-800) !important;
            box-shadow: 0 2px 8px rgba(15,43,70,0.2);
        }
        .stTabs button[data-baseweb="tab"][aria-selected="true"] *,
        .stTabs button[data-baseweb="tab"][aria-selected="true"] p,
        .stTabs button[data-baseweb="tab"][aria-selected="true"] span,
        .stTabs button[data-baseweb="tab"][aria-selected="true"] div,
        .stTabs [aria-selected="true"] * {
            color: #ffffff !important;
        }
        .stTabs [data-baseweb="tab-highlight"],
        .stTabs [data-baseweb="tab-border"] { display: none !important; }

        /* ── Section header ── */
        .sec-header {
            display: flex; align-items: center; gap: 0.65rem; margin-bottom: 1.1rem;
            padding-bottom: 0.75rem; border-bottom: 1px solid var(--border);
        }
        .sec-header .sec-icon {
            width: 34px; height: 34px; border-radius: var(--radius-sm);
            display: flex; align-items: center; justify-content: center;
            flex-shrink: 0; background: var(--accent-soft);
        }
        .sec-header .sec-icon svg { stroke: var(--navy-800); }
        .sec-header .sec-icon.risk { background: var(--danger-bg); }
        .sec-header .sec-icon.risk svg { stroke: var(--danger); }
        .sec-header h2 { font-size: 1.05rem; font-weight: 700; color: var(--ink); margin: 0; }
        .sec-header .sec-desc { font-size: 0.78rem; color: var(--label); margin-left: auto; }

        /* ── Card ── */
        .card {
            background: var(--surface); border: 1px solid var(--border);
            border-radius: var(--radius-md); padding: 1.25rem;
            box-shadow: var(--shadow-sm); margin-bottom: 1rem;
        }
        .card-title {
            font-size: 0.86rem; font-weight: 700; color: var(--ink); margin: 0 0 0.85rem 0;
            display: flex; align-items: center; gap: 0.5rem;
            padding-bottom: 0.6rem; border-bottom: 1px solid var(--border);
        }
        .card-title .bar { width: 3px; height: 13px; border-radius: 2px; display: inline-block; background: var(--accent); }

        /* ── KPI card ── */
        .kpi-card {
            background: var(--surface); border: 1px solid var(--border);
            border-radius: var(--radius-md); padding: 1.1rem 1.15rem;
            box-shadow: var(--shadow-sm); position: relative; overflow: hidden;
            display: flex; flex-direction: column; height: 120px;
        }
        .kpi-card::before { content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px; background: var(--navy-800); }
        .kpi-card.is-risk::before { background: var(--danger); }
        .kpi-label { font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--label); font-weight: 600; margin-bottom: 0.25rem; line-height: 1.3; }
        .kpi-value { font-size: 1.5rem; font-weight: 600; color: var(--ink); line-height: 1.15; letter-spacing: -0.01em; font-family: var(--font-mono); }
        .kpi-card.is-risk .kpi-value { color: var(--danger); }
        .kpi-hint { font-size: 0.7rem; color: var(--label); margin-top: auto; }

        /* ── Risk card ── */
        .risk-card {
            background: var(--surface); border: 1px solid var(--border);
            border-radius: var(--radius-md); padding: 1rem;
            text-align: center; box-shadow: var(--shadow-sm); position: relative; overflow: hidden;
        }
        .risk-card::before { content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px; }
        .risk-card.r-critical::before { background: var(--danger); }
        .risk-card.r-high::before     { background: var(--warning); }
        .risk-card.r-medium::before   { background: #d1a80c; }
        .risk-card.r-low::before      { background: var(--success); }
        .risk-label { font-size: 0.66rem; text-transform: uppercase; letter-spacing: 0.07em; color: var(--label); font-weight: 600; margin-bottom: 0.25rem; }
        .risk-count { font-size: 1.5rem; font-weight: 700; line-height: 1.2; font-family: var(--font-mono); }

        /* ── Download button ── */
        div[data-testid="stDownloadButton"] button {
            background: var(--navy-800) !important; border: none !important;
            border-radius: var(--radius-sm) !important; padding: 0.55rem 1.1rem !important;
            font-weight: 600 !important; font-size: 0.8rem !important; box-shadow: var(--shadow-sm) !important;
            transition: all 0.15s !important;
        }
        html body .block-container div[data-testid="stDownloadButton"] button div[data-testid="stMarkdownContainer"] p,
        html body .block-container div[data-testid="stDownloadButton"] button p,
        html body .block-container div[data-testid="stDownloadButton"] button span,
        html body .block-container div[data-testid="stDownloadButton"] button *,
        .block-container div[data-testid="stDownloadButton"] button p,
        div[data-testid="stDownloadButton"] button,
        div[data-testid="stDownloadButton"] button * {
            color: #ffffff !important;
            -webkit-text-fill-color: #ffffff !important;
        }
        div[data-testid="stDownloadButton"] button:hover {
            background: var(--navy-700) !important;
            box-shadow: 0 4px 12px rgba(15,43,70,0.22) !important;
            transform: translateY(-1px);
        }

        /* ── Guard panel (error saat data belum ada) ── */
        .guard-panel { text-align: center; padding: 4.5rem 2rem; }
        .guard-icon {
            width: 60px; height: 60px; background: var(--danger-bg); border-radius: var(--radius-md);
            display: flex; align-items: center; justify-content: center; margin: 0 auto 1.25rem;
        }
        .guard-title { color: var(--ink); font-size: 1.3rem; font-weight: 700; margin-bottom: 0.5rem; }
        .guard-desc  { color: var(--ink-soft); max-width: 480px; margin: 0 auto 1.5rem; font-size: 0.88rem; line-height: 1.65; }
        .guard-desc code { background: var(--bg); padding: 0.15rem 0.4rem; border-radius: 4px; font-family: var(--font-mono); }
        .guard-steps {
            background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius-md);
            padding: 1.25rem 1.5rem; text-align: left; max-width: 480px; margin: 0 auto;
            font-size: 0.86rem; color: var(--ink-soft); line-height: 1.85;
        }
        .guard-steps strong { color: var(--ink); }
        .guard-steps code { background: var(--accent-soft); padding: 0.12rem 0.35rem; border-radius: 4px; color: var(--navy-700); font-family: var(--font-mono); font-size: 0.82em; }

        /* ── Footer ── */
        .dash-footer { margin-top: 2.5rem; padding: 1.5rem 0; text-align: center; border-top: 1px solid var(--border); }
        .dash-footer-title { font-weight: 700; color: var(--ink-soft); font-size: 0.82rem; }
        .dash-footer-sub   { color: var(--label); font-size: 0.76rem; margin-top: 0.2rem; }
        .dash-footer-note  { margin-top: 0.6rem; font-size: 0.7rem; color: var(--label); max-width: 600px; margin-left: auto; margin-right: auto; line-height: 1.6; }

        /* ── DataFrames & charts ── */
        .stDataFrame { border-radius: var(--radius-md) !important; overflow: hidden; box-shadow: var(--shadow-sm); }
        .js-plotly-plot { border-radius: var(--radius-md) !important; }
        .stAlert { border-radius: var(--radius-sm) !important; }

        /* Force dark text on all general markdown blocks in main content area for high readability */
        .block-container div[data-testid="stMarkdownContainer"] p, 
        .block-container div[data-testid="stMarkdownContainer"] li {
            color: var(--ink) !important;
        }

        /* Force white text on sidebar buttons */
        [data-testid="stSidebar"] button * {
            color: #ffffff !important;
        }

        /* Force high contrast text on table cells inside details cards */
        .card table td:first-child {
            color: var(--label) !important;
        }
        .card table td:last-child {
            color: var(--ink) !important;
        }
    </style>
    """, unsafe_allow_html=True)
