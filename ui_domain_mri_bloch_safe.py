
# ============================================================
# ui_domain_mri_bloch_safe.py — MRI & Bloch (100% st.image, no deps)
# Exposes: render_mri_bloch_tab()
# ============================================================
from __future__ import annotations

def render_mri_bloch_tab():
    import numpy as np
    import streamlit as st

    st.subheader("MRI & Bloch — Safe Mode")

    mri_tab, bloch_tab = st.tabs(["MRI (safe)", "Bloch (safe)"])

    def to_img(A: np.ndarray):
        A = np.nan_to_num(A, nan=0.0, posinf=0.0, neginf=0.0)
        A = A - A.min(); A = A/(A.max()+1e-12)
        return (np.repeat(A[...,None],3,axis=2)*255).astype("uint8")

    with mri_tab:
        with st.form("mri_safe"):
            N = st.selectbox("Matrix N", [96, 128, 160], index=1, key="mriN")
            noise = st.slider("k-Space Rauschen", 0.0, 0.1, 0.0, 0.005, key="mriNoise")
            run = st.form_submit_button("Simulieren (safe)")
        if run:
            N=int(N)
            img = np.zeros((N,N), dtype=float)
            Y,X = np.indices((N,N)); x=(X-N/2)/(N/2); y=(Y-N/2)/(N/2); r=np.sqrt(x**2+y**2)
            img[r<0.9] = 1.0; img[(x+0.3)**2+(y+0.2)**2<0.1**2]=0.5; img[(x-0.25)**2+(y-0.25)**2<0.15**2]=1.5
            k = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(img)))
            if noise>0:
                k = k + (np.random.normal(0,noise,k.shape) + 1j*np.random.normal(0,noise,k.shape))/np.sqrt(2)
            rec = np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(k))); rec = np.abs(rec); rec/=rec.max()+1e-12
            st.image(to_img(rec), caption="MRI Rekonstruktion (safe)", use_container_width=True)
            kmag = np.log10(1+np.abs(k)); kmag/=kmag.max()+1e-12
            st.image(to_img(kmag), caption="k-Space |K| (log)", use_container_width=True)
        else:
            st.info("Parameter wählen und 'Simulieren (safe)' klicken.")

    with bloch_tab:
        with st.form("bloch_safe"):
            T1 = st.number_input("T1 [ms]", min_value=100.0, max_value=3000.0, value=1000.0, step=50.0, key="bT1")
            T2 = st.number_input("T2 [ms]", min_value=10.0, max_value=500.0, value=80.0, step=5.0, key="bT2")
            TR = st.number_input("TR [ms]", min_value=50.0, max_value=4000.0, value=800.0, step=25.0, key="bTR")
            TE = st.number_input("TE [ms]", min_value=5.0, max_value=200.0, value=20.0, step=5.0, key="bTE")
            runB = st.form_submit_button("Bloch berechnen (safe)")
        if runB:
            t = np.linspace(0, TR/1000.0, 400)
            M0 = 1.0
            Mz = M0*(1-np.exp(-t/(T1/1000.0)))
            Mxy = M0*(1-np.exp(-TR/1000.0/(T1/1000.0))) * np.exp(-TE/1000.0/(T2/1000.0))
            import matplotlib.pyplot as plt
            fig = plt.figure(figsize=(5,2.5)); ax=fig.add_subplot(111)
            ax.plot(t*1000.0, Mz); ax.set_xlabel("t [ms]"); ax.set_ylabel("Mz (norm.)"); ax.set_title("Mz(t) — safe")
            st.pyplot(fig)
            st.metric("Mxy @ TE", f"{float(Mxy):.3f}")
        else:
            st.info("Parameter wählen und 'Bloch berechnen (safe)' klicken.")
