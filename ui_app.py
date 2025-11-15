from __future__ import annotations
import streamlit as st

# Übersetzungsfunktionen aus i18n_utils.py importieren
from i18n_utils import get_text, get_language_name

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
h1 { background: linear-gradient(135deg,#667eea 0,#764ba2 100%);
    color:white; padding:1rem; border-radius:0.5rem; text-align:center;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);}
h2 { color:#667eea; border-bottom:2px solid #667eea; padding-bottom:0.5rem;}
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

# SIDEBAR
with st.sidebar:
    st.markdown(f"## {get_text('settings', st.session_state.language)}")
    st.markdown(f"{subtitle}")
    st.markdown("---")
    if st.button(get_text("refresh", st.session_state.language), use_container_width=True):
        st.rerun()
    st.markdown("---")
    with st.expander("ℹ️ " + get_text("about", st.session_state.language)):
        st.write("Physics Simulator v2.1")
        st.write("🌍 Languages: Deutsch | English")
        st.metric("Modules", "6")

# TAB-IMPORTS UND ABBRUCHSICHERUNG
try:
    from ui_domain_mech_safe import render_mech_astro_tab
except Exception as e:
    render_mech_astro_tab = None; mech_err = e

try:
    from ui_domain_optics_combo import render_optics_combo_tab
except Exception as e:
    render_optics_combo_tab = None; opt_combo_err = e

try:
    from ui_xray_ct import render_xray_ct_tab
except Exception as e:
    render_xray_ct_tab = None; ct_classic_err = e

try:
    from ui_ct_safe import render_ct_safe_tab
except Exception as e:
    render_ct_safe_tab = None; ct_safe_err = e

try:
    from ui_domain_mri_bloch_safe import render_mri_bloch_tab
except Exception as e:
    render_mri_bloch_tab = None; mrib_err = e

try:
    from ui_domain_em_safe import render_em_tab
except Exception as e:
    render_em_tab = None; em_err = e

lang = st.session_state.language
# NUTZE DIE KEY-NAMEN, WIE SIE IM TRANSLATIONS-DICT SIND!
tabs_labels = [
    get_text("mechanics", lang) or "Mechanik & Astromechanik",
    get_text("optics", lang) or "Optik (Wellenoptik + Raytracing)",
    get_text("xray_ct_classic", lang) if "xray_ct_classic" in get_text.__code__.co_varnames else "Röntgen/CT (klassisch)",
    get_text("xray_ct_safe", lang) if "xray_ct_safe" in get_text.__code__.co_varnames else "Röntgen/CT (safe)",
    get_text("mri_imaging", lang) or "MRI & Bloch (safe)",
    get_text("electromagnetism", lang) or "Elektrodynamik & Potential (safe)"
]
tabs = st.tabs(tabs_labels)

with tabs[0]:
    st.markdown(f"# {tabs_labels[0]}")
    if render_mech_astro_tab is None:
        st.error(f"{tabs_labels[0]}: {mech_err}")
    else:
        render_mech_astro_tab()

with tabs[1]:
    st.markdown(f"# {tabs_labels[1]}")
    if render_optics_combo_tab is None:
        st.error(f"{tabs_labels[1]}: {opt_combo_err}")
    else:
        render_optics_combo_tab()

with tabs[2]:
    st.markdown(f"# {tabs_labels[2]}")
    if render_xray_ct_tab is None:
        st.error(f"{tabs_labels[2]}: {ct_classic_err}")
    else:
        render_xray_ct_tab()

with tabs[3]:
    st.markdown(f"# {tabs_labels[3]}")
    if render_ct_safe_tab is None:
        st.error(f"{tabs_labels[3]}: {ct_safe_err}")
    else:
        render_ct_safe_tab()

with tabs[4]:
    st.markdown(f"# {tabs_labels[4]}")
    if render_mri_bloch_tab is None:
        st.error(f"{tabs_labels[4]}: {mrib_err}")
    else:
        render_mri_bloch_tab()

with tabs[5]:
    st.markdown(f"# {tabs_labels[5]}")
    if render_em_tab is None:
        st.error(f"{tabs_labels[5]}: {em_err}")
    else:
        render_em_tab()

st.markdown("---")
footer_de = "🧩 Physik-Simulator v2.1 | Bilingual Edition | Gebaut mit Streamlit"
footer_en = "🧩 Physics Simulator v2.1 | Bilingual Edition | Built with Streamlit"
footer = footer_de if st.session_state.language == "de" else footer_en
st.markdown(footer)
