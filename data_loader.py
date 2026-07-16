"""
data_loader.py — Pembaca semua file data dashboard GRADE.
==========================================================
Edit file ini jika ingin mengubah:
  - Nama file sumber data (CSV, JSON, PNG)
  - Cara data dibaca / diproses sebelum ditampilkan
  - Pengecekan kolom wajib
"""

import json

import pandas as pd
import streamlit as st

from config import DATA_DIR, XAI_DIR


def _resolve_path(filename):
    """Mencari file di XAI_DIR terlebih dahulu, kemudian di DATA_DIR."""
    xai_path = XAI_DIR / filename
    if xai_path.exists():
        return xai_path
    return DATA_DIR / filename


@st.cache_data
def load_metrics():
    """Baca metrics.json — berisi angka akurasi model."""
    path = _resolve_path("metrics.json")
    if not path.exists():
        return None
    with open(path) as f:
        return json.load(f)


@st.cache_data
def load_predictions():
    """Baca prediction_result.csv — satu baris per segmen rel."""
    path = _resolve_path("prediction_result.csv")
    if not path.exists():
        return None
    return pd.read_csv(path)


@st.cache_data
def load_priority():
    """Baca maintenance_priority.csv — segmen diurutkan prioritas pemeliharaan."""
    path = _resolve_path("maintenance_priority.csv")
    if not path.exists():
        return None
    return pd.read_csv(path)


@st.cache_data
def load_feature_importance():
    """Baca feature_importance.csv — faktor yang mempengaruhi prediksi."""
    path = _resolve_path("feature_importance.csv")
    if not path.exists():
        return None
    return pd.read_csv(path)


def load_all():
    """
    Muat semua data sekaligus.
    Return tuple: (metrics, predictions, priority, feature_importance)
    Jika metrics atau predictions tidak ada → return None sebagai tanda error.
    """
    metrics    = load_metrics()
    prediction = load_predictions()
    priority   = load_priority()
    features   = load_feature_importance()
    return metrics, prediction, priority, features

