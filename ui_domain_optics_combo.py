
# ============================================================
# ui_domain_optics_combo.py — Optik (Wellenoptik & Raytracing) — Safe
# Exposes: render_optics_combo_tab()
# ============================================================
from __future__ import annotations

def render_optics_combo_tab():
    import numpy as np
    import streamlit as st

    st.subheader("Optik — Wellenoptik & Raytracing (Safe)")

    wave_tab, ray_tab = st.tabs(["Wellenoptik (safe)", "Raytracing (klassisch)"])

    def to_img(A: np.ndarray):
        A = np.nan_to_num(A, nan=0.0, posinf=0.0, neginf=0.0)
        A = A - A.min(); A = A/(A.max()+1e-12)
        return (np.repeat(A[...,None],3,axis=2)*255).astype("uint8")

    # ---------- Wellenoptik (didaktisch, bildbasiert) ----------
    with wave_tab:
        with st.form("wave_combo_safe"):
            N = st.selectbox("Raster N", [256, 384, 512], index=0, key="woN_combo")
            shape = st.selectbox("Apertur", ["Einzelspalt","Doppelspalt","Gitter"], index=0, key="woShape_combo")
            run = st.form_submit_button("Beugungsmuster berechnen (safe)")
        if run:
            N = int(N)
            x = np.linspace(-1,1,N,endpoint=False)
            X,_ = np.meshgrid(x,x, indexing="xy")
            if shape=="Einzelspalt":
                I = (np.sinc(6*X))**2
            elif shape=="Doppelspalt":
                I = (np.cos(25*X)**2) * (np.sinc(6*X)**2)
            else:
                I = (np.cos(60*X)**2) * (np.sinc(6*X)**2)
            st.image(to_img(I), caption=f"{shape} — didaktisches Fraunhofer-Muster", use_container_width=True)
        else:
            st.info("Parameter wählen und 'Beugungsmuster berechnen (safe)' klicken.")

    # ---------- Raytracing (klassisch, Linsen + Presets) ----------
    with ray_tab:
        try:
            from ui_optics_raytracing import render_optics_raytracing_tab
            render_optics_raytracing_tab()
        except Exception as e:
            st.error(f"Raytracing-UI nicht verfügbar: {e}")
