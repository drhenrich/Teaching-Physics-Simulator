
# ============================================================
# ui_domain_em_safe.py — Elektrodynamik & Potential (100% st.image, no deps)
# Exposes: render_em_tab()
# ============================================================
from __future__ import annotations

def render_em_tab():
    import numpy as np
    import streamlit as st

    st.subheader("Elektrodynamik & Potential — Safe Mode")

    es_tab, pot_tab = st.tabs(["Elektrostatik (Punktladungen)", "Potentialfeld (Poisson)"])

    def to_img(A: np.ndarray):
        A = np.nan_to_num(A, nan=0.0, posinf=0.0, neginf=0.0)
        A = A - A.min(); A = A/(A.max()+1e-12)
        return (np.repeat(A[...,None],3,axis=2)*255).astype("uint8")

    # ---------- Elektrostatik ----------
    with es_tab:
        with st.form("em_es"):
            N = st.selectbox("Raster N", [128, 192, 256], index=1, key="esN")
            nQ = st.selectbox("Anzahl Punktladungen", [1,2,3], index=2, key="esnQ")
            q1 = st.slider("q1", -2.0, 2.0, 1.0, 0.1, key="esq1")
            q2 = st.slider("q2", -2.0, 2.0, -1.0, 0.1, key="esq2") if nQ>=2 else 0.0
            q3 = st.slider("q3", -2.0, 2.0, 1.0, 0.1, key="esq3") if nQ>=3 else 0.0
            run = st.form_submit_button("Feld berechnen (safe)")
        if run:
            N=int(N)
            Y,X = np.indices((N,N)); x=(X-N/2)/(N/2); y=(Y-N/2)/(N/2)
            eps = 1e-3
            charges = [(0.3,0.0,q1)]
            if nQ>=2: charges.append((-0.3,0.0,q2))
            if nQ>=3: charges.append((0.0,0.3,q3))
            phi = np.zeros((N,N), dtype=float)
            Ex = np.zeros_like(phi); Ey = np.zeros_like(phi)
            for cx, cy, q in charges:
                rx = x - cx; ry = y - cy; r2 = rx*rx + ry*ry + eps**2; r = np.sqrt(r2)
                phi += q / r
                Ex += q * rx / (r2*r)
                Ey += q * ry / (r2*r)
            st.image(to_img(phi), caption="Potential (normiert)", use_container_width=True)
            Emag = np.sqrt(Ex**2 + Ey**2); st.image(to_img(Emag), caption="|E| (normiert)", use_container_width=True)
        else:
            st.info("Parameter wählen und 'Feld berechnen (safe)' klicken.")

    # ---------- Potentialfeld (Poisson) ----------
    with pot_tab:
        with st.form("em_pot"):
            N = st.selectbox("Raster N (Poisson)", [96, 128, 160], index=1, key="potN")
            iters = st.selectbox("Iterationsschritte", [100, 250, 500, 1000], index=2, key="potIter")
            runP = st.form_submit_button("Poisson lösen (safe)")
        if runP:
            N=int(N); iters=int(iters)
            rho = np.zeros((N,N), dtype=float)
            # Zwei entgegengesetzte Ladungsinseln als Quelle
            rho[N//3, N//3] = +1.0
            rho[2*N//3, 2*N//3] = -1.0
            phi = np.zeros_like(rho)
            # Jacobi-Iteration mit Dirichlet-Rand phi=0
            for _ in range(iters):
                phi = 0.25*(np.roll(phi,1,0)+np.roll(phi,-1,0)+np.roll(phi,1,1)+np.roll(phi,-1,1) - rho)
                phi[0,:]=phi[-1,:]=phi[:,0]=phi[:,-1]=0.0
            st.image(to_img(phi), caption=f"Poisson-Lösung nach {iters} Iterationen (normiert)", use_container_width=True)
        else:
            st.info("Parameter wählen und 'Poisson lösen (safe)' klicken.")
