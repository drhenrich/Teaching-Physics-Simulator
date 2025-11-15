from __future__ import annotations

import streamlit as st

# Übersetzungsfunktionen aus i18n_utils.py importieren
from i18n_utils import get_text, get_language_name
from presets import PRESENTS_BLOCH, PRESENTS_OPT_WAVE, PRESENTS_CT, PRESENTS_MECH

st.set_page_config(
    page_title=get_text("title", "de"),
    page_icon="🧩",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "language" not in st.session_state:
    st.session_state.language = "de"

st.markdown("""
<style>
.main { padding: 2rem; }
h1 { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 1rem; border-radius: 0.5rem; text-align: center; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
h2 { color: #667eea; border-bottom: 2px solid #667eea; padding-bottom: 0.5rem; }
</style>
""", unsafe_allow_html=True)

# HEADER MIT TITEL & SUBTITEL
col1, col2, col3 = st.columns([1,2,1])

with col1:
    st.write("")

with col2:
    title = get_text("title", st.session_state.language) or "Physics Teaching Simulator — Hauptgebiete (Safe Mode)"
    st.markdown(f"# {title}")
    subtitle = get_text("subtitle", st.session_state.language) or "Interaktive Simulation sicherer Physikgebiete"
    st.markdown(f"**{subtitle}**")

with col3:
    lang_choice = st.selectbox(
        "🌍", ["de", "en"],
        format_func=lambda x: get_language_name(x),
        index=0 if st.session_state.language == "de" else 1,
        key="lang_selector"
    )

if lang_choice != st.session_state.language:
    st.session_state.language = lang_choice
    st.rerun()

st.markdown("---")

# ============================================
# TAB-IMPORTS UND ABBRUCHSICHERUNG
# ============================================
try:
    from ui_domain_mech_safe import render_mech_astro_tab
except Exception as e:
    render_mech_astro_tab = None
    mech_err = str(e)

try:
    from ui_domain_optics_combo import render_optics_combo_tab
except Exception as e:
    render_optics_combo_tab = None
    opt_combo_err = str(e)

try:
    from ui_xray_ct import render_xray_ct_tab
except Exception as e:
    render_xray_ct_tab = None
    ct_classic_err = str(e)

try:
    from ui_ct_safe import render_ct_safe_tab
except Exception as e:
    render_ct_safe_tab = None
    ct_safe_err = str(e)

try:
    from ui_domain_mri_bloch_safe import render_mri_bloch_tab
except Exception as e:
    render_mri_bloch_tab = None
    mrib_err = str(e)

try:
    from ui_domain_em_safe import render_em_tab
except Exception as e:
    render_em_tab = None
    em_err = str(e)

try:
    from ui_ultrasound import render_ultrasound_tab
except Exception as e:
    render_ultrasound_tab = None
    ultrasound_err = str(e)

lang = st.session_state.language

# TAB-LABELS
tabs_labels = [
    get_text("mechanics", lang) or "🚀 Mechanik & Astromechanik",
    get_text("optics", lang) or "🔬 Optik (Wellenoptik + Raytracing)",
    get_text("xray_ct_classic", lang) or "🩻 Röntgen/CT (klassisch)",
    get_text("xray_ct_safe", lang) or "🩻 Röntgen/CT (safe)",
    get_text("mri_imaging", lang) or "📱 MRI & Bloch (safe)",
    get_text("electromagnetism", lang) or "⚡ Elektrodynamik & Potential (safe)",
    "🔊 Ultraschall / Akustik"  # Neuer Tab
]

# ============================================
# TABS ERSTELLEN
# ============================================
selected_tabs = st.tabs(tabs_labels)

# ============================================
# TAB 0: MECHANIK
# ============================================
with selected_tabs[0]:
    st.markdown(f"# {tabs_labels[0]}")
    
    if render_mech_astro_tab is None:
        st.error(f"{tabs_labels[0]}: {mech_err}")
    else:
        render_mech_astro_tab()

# ============================================
# TAB 1: OPTIK
# ============================================
with selected_tabs[1]:
    st.markdown(f"# {tabs_labels[1]}")
    
    if render_optics_combo_tab is None:
        st.error(f"{tabs_labels[1]}: {opt_combo_err}")
    else:
        render_optics_combo_tab()

# ============================================
# TAB 2: RÖNTGEN/CT KLASSISCH
# ============================================
with selected_tabs[2]:
    st.markdown(f"# {tabs_labels[2]}")
    
    if render_xray_ct_tab is None:
        st.error(f"{tabs_labels[2]}: {ct_classic_err}")
    else:
        render_xray_ct_tab()

# ============================================
# TAB 3: RÖNTGEN/CT SAFE
# ============================================
with selected_tabs[3]:
    st.markdown(f"# {tabs_labels[3]}")
    
    if render_ct_safe_tab is None:
        st.error(f"{tabs_labels[3]}: {ct_safe_err}")
    else:
        render_ct_safe_tab()

# ============================================
# TAB 4: MRI BLOCH
# ============================================
with selected_tabs[4]:
    st.markdown(f"# {tabs_labels[4]}")
    
    if render_mri_bloch_tab is None:
        st.error(f"{tabs_labels[4]}: {mrib_err}")
    else:
        render_mri_bloch_tab()

# ============================================
# TAB 5: ELEKTRODYNAMIK
# ============================================
with selected_tabs[5]:
    st.markdown(f"# {tabs_labels[5]}")
    
    if render_em_tab is None:
        st.error(f"{tabs_labels[5]}: {em_err}")
    else:
        render_em_tab()

# ============================================
# TAB 6: ULTRASCHALL / AKUSTIK (NEU)
# ============================================
with selected_tabs[6]:
    st.markdown(f"# {tabs_labels[6]}")
    
    if render_ultrasound_tab is None:
        st.error(f"{tabs_labels[6]}: {ultrasound_err}")
    else:
        render_ultrasound_tab()

# ============================================
# SIDEBAR - PRESETS FÜR ALLE MODULE
# ============================================
with st.sidebar:
    st.markdown(f"## {get_text('settings', st.session_state.language) or 'Einstellungen'}")
    st.markdown("---")
    
    # MECHANIK PRESETS (TAB 0)
    with st.expander("🎯 Mechanik-Szenen", expanded=False):
        preset_mech = st.selectbox("Preset wählen##mech", [""] + list(PRESENTS_MECH.keys()))
        colM1, colM2 = st.columns(2)
        
        with colM1:
            if st.button("Laden##mech"):
                if preset_mech:
                    for k, v in PRESENTS_MECH[preset_mech].items():
                        st.session_state[f"m{k}"] = v
                    st.success(f"✅ {preset_mech} geladen")
        
        with colM2:
            if st.button("Reset##mech"):
                default_key = list(PRESENTS_MECH.keys())[0]
                for k, v in PRESENTS_MECH[default_key].items():
                    st.session_state[f"m{k}"] = v
                st.info("🔄 Auf Standard zurückgesetzt")
    
    # OPTIK PRESETS (TAB 1)
    with st.expander("🌊 Optik-Wellenoptik", expanded=False):
        preset_opt = st.selectbox("Preset wählen##opt", [""] + list(PRESENTS_OPT_WAVE.keys()))
        colO1, colO2 = st.columns(2)
        
        with colO1:
            if st.button("Laden##opt"):
                if preset_opt:
                    for k, v in PRESENTS_OPT_WAVE[preset_opt].items():
                        st.session_state[f"o{k}"] = v
                    st.success(f"✅ {preset_opt} geladen")
        
        with colO2:
            if st.button("Reset##opt"):
                default_key = list(PRESENTS_OPT_WAVE.keys())[0]
                for k, v in PRESENTS_OPT_WAVE[default_key].items():
                    st.session_state[f"o{k}"] = v
                st.info("🔄 Auf Standard zurückgesetzt")
    
    # CT KLASSISCH PRESETS (TAB 2)
    with st.expander("🏥 CT-Parameter (Klassisch)", expanded=False):
        preset_ct_c = st.selectbox("Preset wählen##ct_c", [""] + list(PRESENTS_CT.keys()))
        colC1, colC2 = st.columns(2)
        
        with colC1:
            if st.button("Laden##ct_c"):
                if preset_ct_c:
                    for k, v in PRESENTS_CT[preset_ct_c].items():
                        st.session_state[f"cc{k}"] = v
                    st.success(f"✅ {preset_ct_c} geladen")
        
        with colC2:
            if st.button("Reset##ct_c"):
                default_key = list(PRESENTS_CT.keys())[0]
                for k, v in PRESENTS_CT[default_key].items():
                    st.session_state[f"cc{k}"] = v
                st.info("🔄 Auf Standard zurückgesetzt")
    
    # CT SAFE PRESETS (TAB 3)
    with st.expander("🏥 CT-Parameter (Safe)", expanded=False):
        preset_ct_s = st.selectbox("Preset wählen##ct_s", [""] + list(PRESENTS_CT.keys()))
        colC1, colC2 = st.columns(2)
        
        with colC1:
            if st.button("Laden##ct_s"):
                if preset_ct_s:
                    for k, v in PRESENTS_CT[preset_ct_s].items():
                        st.session_state[f"cs{k}"] = v
                    st.success(f"✅ {preset_ct_s} geladen")
        
        with colC2:
            if st.button("Reset##ct_s"):
                default_key = list(PRESENTS_CT.keys())[0]
                for k, v in PRESENTS_CT[default_key].items():
                    st.session_state[f"cs{k}"] = v
                st.info("🔄 Auf Standard zurückgesetzt")
    
    # BLOCH PRESETS (TAB 4)
    with st.expander("🧲 Bloch-Parameter", expanded=False):
        preset_bloch = st.selectbox("Preset wählen##bloch", [""] + list(PRESENTS_BLOCH.keys()))
        colB1, colB2 = st.columns(2)
        
        with colB1:
            if st.button("Laden##bloch"):
                if preset_bloch:
                    for k, v in PRESENTS_BLOCH[preset_bloch].items():
                        st.session_state[f"b{k}"] = v
                    st.success(f"✅ {preset_bloch} geladen")
        
        with colB2:
            if st.button("Reset##bloch"):
                for k, v in PRESENTS_BLOCH["Standard"].items():
                    st.session_state[f"b{k}"] = v
                st.info("🔄 Auf Standard zurückgesetzt")
    
    # ELEKTRODYNAMIK (TAB 5)
    with st.expander("⚡ Elektrodynamik", expanded=False):
        st.info("ℹ️ Dieses Modul hat keine vordefinierten Presets")
    
    # ULTRASCHALL (TAB 6) - NEU
    with st.expander("🔊 Ultraschall", expanded=False):
        st.info("ℹ️ Ultraschall-Module hat szenariobasierte Parameter")
        st.markdown("""
        **Verfügbare Szenarien:**
        - Punktstreuer-PSF
        - Carotis-Phantom
        - Array-Steuerung
        """)
    
    st.markdown("---")

st.markdown("---")

footer_de = "🧩 Physik-Simulator v2.2 | Bilingual Edition | Gebaut mit Streamlit"
footer_en = "🧩 Physics Simulator v2.2 | Bilingual Edition | Built with Streamlit"
footer = footer_de if st.session_state.language == "de" else footer_en

st.markdown(footer)