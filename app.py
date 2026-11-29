"""Main Streamlit application for Customer Lifecycle Intelligence."""

from __future__ import annotations

from datetime import datetime

import streamlit as st

from pages import (
    anomaly_detection,
    churn_prediction,
    clv,
    overview,
    segmentation,
    shap_explainability,
    survival_analysis,
)
from utils.data_loader import check_project_health, clear_all_caches
from utils.theme import inject_theme_css

st.set_page_config(
    page_title="Customer Lifecycle Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

PAGES = {
    "Dashboard Overview": overview.render,
    "Customer Segmentation": segmentation.render,
    "Churn Prediction": churn_prediction.render,
    "Survival Analysis": survival_analysis.render,
    "Customer Lifetime Value": clv.render,
    "Anomaly Detection": anomaly_detection.render,
    "SHAP Explainability": shap_explainability.render,
}

if "theme_mode" not in st.session_state:
    st.session_state["theme_mode"] = "Light"
if "last_refreshed" not in st.session_state:
    st.session_state["last_refreshed"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with st.sidebar:
    st.title("📊 CL Intelligence")
    st.caption("Customer Lifecycle Intelligence Using Advanced Machine Learning")
    st.divider()

    selected_page = st.radio("NAVIGATION", list(PAGES.keys()))

    st.divider()

    theme_choice = st.radio(
        "APPEARANCE",
        ["Light", "Dark"],
        index=0 if st.session_state["theme_mode"] == "Light" else 1,
        horizontal=True,
    )
    st.session_state["theme_mode"] = theme_choice

    if st.button("🔄 Refresh Data", width="stretch"):
        clear_all_caches()
        st.session_state["last_refreshed"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.rerun()

    st.caption(f"Last loaded: {st.session_state['last_refreshed']}")

    with st.expander("Data & Model Health"):
        health = check_project_health()
        ok_count = sum(1 for item in health if item.valid)
        st.caption(f"{ok_count}/{len(health)} artifacts verified")
        for item in health:
            icon = "✅" if item.valid else "❌"
            st.caption(f"{icon} {item.label}")

    st.divider()
    st.caption("All metrics loaded dynamically from local Colab outputs and saved models.")

inject_theme_css(st.session_state["theme_mode"])

st.markdown('<div class="main-title">Customer Lifecycle Intelligence</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">'
    "Interactive machine learning platform for segmentation, churn prediction, survival dynamics, "
    "lifetime value, anomaly detection, and explainable AI."
    "</div>",
    unsafe_allow_html=True,
)

PAGES[selected_page](st.session_state["theme_mode"])
