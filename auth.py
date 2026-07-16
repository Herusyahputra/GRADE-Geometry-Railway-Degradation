"""
auth.py — Halaman login GRADE.
================================
Edit file ini jika ingin mengubah:
  - Tampilan halaman login
  - Logika autentikasi
  - Pesan error login
"""

import streamlit as st
from config import APP_TITLE, APP_SUBTITLE, USERS, KAI_LOGO_SVG


def show_login_page():
    """Tampilkan form login dengan desain premium berlisensi logo KAI."""
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False

    if st.session_state["logged_in"]:
        return True

    # Inject styling premium KAI
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
        }

        .stApp {
            background: radial-gradient(circle at 50% 0%, #eaf1f8 0%, #f1f5f9 45%, #e8edf3 100%) !important;
        }

        /* Sembunyikan chrome bawaan Streamlit di layar login */
        header[data-testid="stHeader"] {
            background: transparent !important;
        }
        #MainMenu, footer {
            visibility: hidden;
        }

        /* Kartu login menyatu (header + form) */
        div[data-testid="stForm"] {
            border: 1px solid #e2e8f0 !important;
            border-top: none !important;
            border-radius: 0 0 18px 18px !important;
            padding: 2.6rem 2.2rem 2.4rem 2.2rem !important;
            background-color: #ffffff !important;
            box-shadow: 0 20px 45px -12px rgba(15, 43, 70, 0.18), 0 2px 8px rgba(15, 43, 70, 0.06) !important;
            margin-top: -1px !important;
            animation: fadeSlideIn 0.5s ease-out;
        }

        @keyframes fadeSlideIn {
            from { opacity: 0; transform: translateY(10px); }
            to   { opacity: 1; transform: translateY(0); }
        }

        div[data-testid="stForm"] label {
            color: #1e293b !important;
            font-weight: 600 !important;
            font-size: 0.8rem !important;
            letter-spacing: 0.01em !important;
            margin-bottom: 0.4rem !important;
            display: inline-block;
        }

        /* Wrapper input (BaseWeb) — border & background sesungguhnya ada di sini */
        div[data-testid="stForm"] div[data-baseweb="input"],
        div[data-testid="stForm"] div[data-baseweb="base-input"] {
            border-radius: 10px !important;
            border: 1.5px solid #d8e0ea !important;
            background-color: #f8fafc !important;
            transition: all 0.2s ease !important;
            overflow: hidden;
        }

        div[data-testid="stForm"] div[data-baseweb="input"]:focus-within {
            border-color: #2d6ca8 !important;
            background-color: #ffffff !important;
            box-shadow: 0 0 0 4px rgba(45, 108, 168, 0.12) !important;
        }

        div[data-testid="stForm"] input,
        div[data-testid="stForm"] input:focus,
        div[data-testid="stForm"] input:active,
        div[data-testid="stForm"] input:not(:placeholder-shown) {
            border: none !important;
            background-color: transparent !important;
            padding: 0.7rem 0.9rem !important;
            color: #0f172a !important;
            -webkit-text-fill-color: #0f172a !important;
            caret-color: #0f172a !important;
            font-size: 0.92rem !important;
            box-shadow: none !important;
        }

        /* Warna teks saat browser melakukan autofill (mis. simpan password) */
        div[data-testid="stForm"] input:-webkit-autofill,
        div[data-testid="stForm"] input:-webkit-autofill:hover,
        div[data-testid="stForm"] input:-webkit-autofill:focus {
            -webkit-text-fill-color: #0f172a !important;
            -webkit-box-shadow: 0 0 0 1000px #f8fafc inset !important;
            transition: background-color 9999s ease-in-out 0s;
        }

        div[data-testid="stForm"] input::placeholder {
            color: #94a3b8 !important;
            -webkit-text-fill-color: #94a3b8 !important;
        }

        /* Tombol mata (show/hide password) — netral, bukan tombol submit */
        div[data-testid="stForm"] div[data-baseweb="input"] button {
            background: transparent !important;
            border: none !important;
            box-shadow: none !important;
            padding: 0.4rem !important;
            margin: 0 !important;
        }
        div[data-testid="stForm"] div[data-baseweb="input"] button:hover {
            background: rgba(45, 108, 168, 0.08) !important;
            transform: none !important;
        }
        div[data-testid="stForm"] div[data-baseweb="input"] button svg {
            fill: #64748b !important;
        }

        /* Spasi antar field */
        div[data-testid="stForm"] div[data-testid="stTextInput"] {
            margin-bottom: 0.35rem !important;
        }

        /* Tombol login (submit) — selektor dipersempit agar tidak kena tombol mata */
        div[data-testid="stFormSubmitButton"] button {
            background: linear-gradient(135deg, #ed6b23 0%, #d95814 100%) !important;
            border: none !important;
            border-radius: 10px !important;
            font-weight: 700 !important;
            letter-spacing: 0.01em !important;
            padding: 0.85rem !important;
            font-size: 0.95rem !important;
            transition: all 0.2s ease !important;
            box-shadow: 0 6px 16px rgba(237, 107, 35, 0.3) !important;
            margin-top: 1rem !important;
        }

        div[data-testid="stFormSubmitButton"] button p,
        div[data-testid="stFormSubmitButton"] button span,
        div[data-testid="stFormSubmitButton"] button div {
            color: #ffffff !important;
            font-weight: 700 !important;
        }

        div[data-testid="stFormSubmitButton"] button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 10px 22px rgba(237, 107, 35, 0.4) !important;
            background: linear-gradient(135deg, #f07e41 0%, #ed6b23 100%) !important;
        }

        div[data-testid="stFormSubmitButton"] button:active {
            transform: translateY(0) !important;
        }

        /* Alert sukses / error yang lebih rapi */
        div[data-testid="stForm"] + div[data-testid="stNotification"],
        div[data-testid="stAlert"] {
            border-radius: 10px !important;
            font-size: 0.85rem !important;
        }
    </style>
    """, unsafe_allow_html=True)

    # ── Halaman login ─────────────────────────────────────────
    _, col, _ = st.columns([1, 1.5, 1])
    with col:
        st.markdown("<br><br>", unsafe_allow_html=True)

        # Header Card Premium KAI
        st.markdown(f"""
        <div style="background: linear-gradient(150deg, #0f2b46 0%, #0a1a2c 55%, #06101d 100%);
                    padding: 3rem 2rem 2.8rem 2rem;
                    border-radius: 18px 18px 0 0;
                    border: 1px solid rgba(255, 255, 255, 0.08);
                    border-bottom: none;
                    text-align: center;
                    position: relative;
                    overflow: hidden;
                    box-shadow: 0 12px 30px rgba(10, 22, 40, 0.18);">
            <div style="position: absolute; top: -60px; right: -60px; width: 180px; height: 180px;
                        background: radial-gradient(circle, rgba(237,107,35,0.18) 0%, transparent 70%);
                        border-radius: 50%;"></div>
            <div style="width: 130px; margin: 0 auto 1.4rem auto; position: relative;">{KAI_LOGO_SVG}</div>
            <div style="color: #ffffff; font-size: 2.3rem; font-weight: 800; letter-spacing: 0.06em; line-height: 1; margin-bottom: 0.5rem; position: relative;">{APP_TITLE}</div>
            <div style="color: #94a3b8; font-size: 0.8rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.1em; position: relative;">{APP_SUBTITLE}</div>
            <div style="width: 42px; height: 3px; background: linear-gradient(90deg, #ed6b23, #f07e41);
                        border-radius: 2px; margin: 0.9rem auto 0.7rem auto; position: relative;"></div>
            <div style="color: #64748b; font-size: 0.76rem; font-weight: 500; position: relative;">
                Sistem Analisis Prediktif Geometri Jalan Rel 
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Form login (menyatu dengan header card)
        with st.form("login_form"):
            username = st.text_input("Username", placeholder="Masukkan username admin")
            password = st.text_input("Password", type="password", placeholder="Masukkan password admin")
            submit = st.form_submit_button("Masuk Ke Dashboard →", use_container_width=True)

            if submit:
                if USERS.get(username) == password:
                    st.session_state["logged_in"] = True
                    st.session_state["username"]  = username
                    st.success("Login berhasil! Mengalihkan...")
                    st.rerun()
                else:
                    st.error("Username atau password salah.")

        # Footer login
        st.markdown("""
        <div style="text-align: center; margin-top: 1.4rem; font-size: 0.75rem; color: #64748b; font-weight: 500;">
            
        </div>
        """, unsafe_allow_html=True)

    st.stop()  # jangan render konten dashboard


def logout_button():
    """Tombol keluar di sidebar."""
    if st.button("Keluar", use_container_width=True, type="secondary"):
        st.session_state["logged_in"] = False
        st.rerun()