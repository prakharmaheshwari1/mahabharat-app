"""
Single file: run with `streamlit run app.py`
Requirements: pip install -r requirements.txt   (streamlit, plotly)
"""

from __future__ import annotations

import html
from urllib.parse import quote_plus

import plotly.graph_objects as go
import streamlit as st


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Global Cultural Map",
    page_icon="🕉️",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# FLAG PALETTES & CONTRAST HELPERS
# ============================================================

FLAGS = {
    "IND": ["#FF9933", "#FFFFFF", "#138808"],
    "KHM": ["#E00025", "#FFFFFF", "#032EA1"],
    "LAO": ["#CE1126", "#FFFFFF", "#002868"],
    "IDN": ["#E70011", "#FFFFFF"],
    "NPL": ["#DC143C", "#FFFFFF", "#003893"],
    "MYS": ["#CC0001", "#FFFFFF", "#010066", "#FFCC00"],
    "FRA": ["#0055A4", "#FFFFFF", "#EF4135"],
    "GBR": ["#C8102E", "#FFFFFF", "#012169"],
    "NLD": ["#AE1C28", "#FFFFFF", "#21468B"],
    "DEU": ["#DD0000", "#FFCE00", "#000000"],
    "USA": ["#B22234", "#FFFFFF", "#3C3B6E"],
    "CAN": ["#D80621", "#FFFFFF"],
    "AUS": ["#1F3FA8", "#FFFFFF", "#E4002B"],
    "ITA": ["#009246", "#FFFFFF", "#CE2B37"],
    "THA": ["#A51931", "#F4F5F8", "#2D2A4A"],
    "RUS": ["#D52B1E", "#FFFFFF", "#0039A6"],
    "JPN": ["#BC002D", "#FFFFFF"],
    "CHN": ["#DE2910", "#FFDE00"],
    "SGP": ["#EF3340", "#FFFFFF"],
    "POL": ["#DC143C", "#FFFFFF"],
    "CZE": ["#D7141A", "#FFFFFF", "#11457E"],
    "FIN": ["#1C4FA8", "#FFFFFF"],
    "LKA": ["#8D153A", "#FFBE29", "#EB7400", "#00534E"],
    "BRA": ["#009C3B", "#FFDF00", "#002776"],
    "MUS": ["#EA2839", "#FFD500", "#00A551", "#1A206D"],
    "MNG": ["#C4272F", "#F9CF02", "#015197"],
    "KOR": ["#CD2E3A", "#FFFFFF", "#0047A0"],
    "ISR": ["#0038B8", "#FFFFFF"],
    "ZAF": ["#007749", "#FFB612", "#DE3831", "#001489", "#FFFFFF"],
    "TTO": ["#CE1126", "#FFFFFF", "#000000"],
    "IRN": ["#239F40", "#FFFFFF", "#DA0000"],
    "VNM": ["#DA251D", "#FFCD00"],
    "PAK": ["#1B8A4B", "#FFFFFF"],
}

SMALL_COUNTRY_PINS = {
    "SGP": (1.3521, 103.8198),
    "MUS": (-20.3484, 57.5522),
    "TTO": (10.6918, -61.2225),
    "ISR": (31.0461, 34.8516),
    "NLD": (52.1326, 5.2913),
    "LKA": (7.8731, 80.7718),
    "NPL": (28.3949, 84.1240),
    "KHM": (12.5657, 104.9910),
    "LAO": (19.8563, 102.4955),
    "CZE": (49.8175, 15.4730),
}

FALLBACK_PALETTE = ["#D9B56D", "#FFFFFF"]


def palette(iso: str) -> list[str]:
    return FLAGS.get(iso, FALLBACK_PALETTE)


def stripes(colors: list[str], direction: str = "90deg") -> str:
    k = len(colors)
    parts = [f"{c} {i * 100 / k:.2f}% {(i + 1) * 100 / k:.2f}%" for i, c in enumerate(colors)]
    return f"linear-gradient({direction},{','.join(parts)})"


def luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def accent_color(colors: list[str]) -> str:
    bg_lum = luminance("#111A32")
    candidates = [c for c in colors if luminance(c) < 0.90] or colors
    best = max(candidates, key=lambda c: (luminance(c) + 0.05) / (bg_lum + 0.05))
    return best if (luminance(best) + 0.05) / (bg_lum + 0.05) >= 3.2 else "#F1D9A5"


# ============================================================
# DESIGN SYSTEM & 3D ANAMORPHIC ANIMATIONS
# ============================================================

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700;800&family=Noto+Serif+Devanagari:wght@400;500;600;700&display=swap');

    :root {
        --bg: #090E20;
        --surface: #111A32;
        --surface2: #172340;
        --gold: #D9B56D;
        --gold-light: #F1D9A5;
        --text: #F4F0E6;
        --muted: #A5AEC2;
        --border: rgba(217,181,109,.22);
        --ease-out: cubic-bezier(.22, 1, .36, 1);
    }

    .stApp {
        background:
            radial-gradient(ellipse at 15% 0%, rgba(66,83,145,.24), transparent 45%),
            radial-gradient(ellipse at 95% 10%, rgba(168,112,45,.12), transparent 38%),
            var(--bg);
        color: var(--text);
        font-family: 'DM Sans', 'Noto Serif Devanagari', sans-serif;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        background: #0D152A;
        border-right: 1px solid var(--border);
    }

    /* Fix for "keyboard_double_arrow_left" text leak in Streamlit sidebar toggle */
    [data-testid="stSidebarCollapseButton"] span,
    [data-testid="collapsedControl"] span,
    [data-testid="stIconMaterial"] {
        font-family: 'Material Symbols Rounded', 'Material Icons', sans-serif !important;
        font-size: 20px !important;
        overflow: hidden !important;
        width: 24px !important;
        display: inline-block !important;
        white-space: nowrap !important;
    }

    .block-container {
        max-width: 1450px;
        padding-top: 1rem;
        padding-bottom: 4rem;
    }

    h1, h2, h3 {
        font-family: 'Playfair Display', 'Noto Serif Devanagari', serif !important;
        color: var(--text) !important;
    }

    p, li, label {
        color: var(--text);
        font-family: 'DM Sans', 'Noto Serif Devanagari', sans-serif;
    }

    .top-hint {
        color: var(--muted);
        font-size: 0.96rem;
        padding-top: 0.35rem;
    }

    @keyframes mapEntrance {
        0% {
            opacity: 0;
            transform: perspective(1200px) translateZ(-120px) scale(0.95);
            filter: blur(5px);
        }
        100% {
            opacity: 1;
            transform: perspective(1200px) translateZ(0) scale(1);
            filter: blur(0);
        }
    }

    div[data-testid="stPlotlyChart"] {
        border: 1px solid var(--border);
        border-radius: 20px;
        overflow: hidden;
        background: #0B1226;
        box-shadow: 0 28px 65px rgba(2, 5, 18, 0.65);
        animation: mapEntrance 0.75s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    .hero {
        padding: 2.2rem 2.4rem;
        border: 1px solid var(--border);
        border-radius: 22px;
        background: linear-gradient(120deg, rgba(25,38,70,.96), rgba(12,20,41,.96));
        margin-top: 1.5rem;
        margin-bottom: 1.4rem;
        position: relative;
        overflow: hidden;
    }

    .hero:after {
        content: "ॐ";
        position: absolute;
        right: 5%;
        top: 50%;
        transform: translateY(-50%);
        font-size: 10rem;
        color: rgba(217,181,109,.07);
        font-family: serif;
        pointer-events: none;
    }

    .hero-subtitle {
        color: var(--text);
        font-size: 1.12rem;
        line-height: 1.85;
        max-width: 780px;
        margin: 0;
    }

    .stat-card {
        background: linear-gradient(145deg, #172340, #10192F);
        border: 1px solid var(--border);
        border-radius: 15px;
        padding: 1.2rem;
        min-height: 105px;
    }

    .stat-number {
        color: var(--gold-light);
        font-family: 'Playfair Display', 'Noto Serif Devanagari', serif;
        font-size: 1.95rem;
        font-weight: 700;
    }

    .stat-label {
        color: var(--muted);
        font-size: .88rem;
        margin-top: .2rem;
    }

    .section-label {
        color: var(--gold);
        text-transform: uppercase;
        font-size: .78rem;
        font-weight: 700;
        letter-spacing: .16em;
        margin-bottom: .35rem;
    }

    .section-heading {
        font-family: 'Playfair Display', 'Noto Serif Devanagari', serif;
        font-size: 1.75rem;
        color: var(--text);
        margin-bottom: .3rem;
    }

    .section-description {
        color: var(--muted);
        margin-bottom: 1rem;
    }

    .country-card {
        background: linear-gradient(145deg, #172340, #10192F);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 1.2rem;
        min-height: 168px;
        margin-bottom: .65rem;
        position: relative;
        overflow: hidden;
    }

    .country-card-stripe {
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 5px;
        background: var(--card-stripe);
    }

    .country-card-title {
        color: var(--gold-light);
        font-family: 'Playfair Display', 'Noto Serif Devanagari', serif;
        font-size: 1.15rem;
        font-weight: 700;
        margin-top: 0.25rem;
    }

    .country-card-meta {
        color: var(--muted);
        font-size: .82rem;
        margin-top: .35rem;
    }

    .country-card-description {
        color: #D9DFEA;
        font-size: .92rem;
        line-height: 1.6;
        margin-top: .65rem;
    }

    @keyframes anamorphicEmerge {
        0% {
            opacity: 0;
            transform: perspective(1200px) rotateX(24deg) rotateY(-8deg) translateZ(-220px) scale(0.82);
            filter: blur(10px);
        }
        60% {
            opacity: 1;
            transform: perspective(1200px) rotateX(-2deg) rotateY(1deg) translateZ(14px) scale(1.01);
            filter: blur(0);
        }
        100% {
            opacity: 1;
            transform: perspective(1200px) rotateX(0deg) rotateY(0deg) translateZ(0) scale(1);
            filter: blur(0);
        }
    }

    @keyframes anamorphicTextRise {
        0% {
            opacity: 0;
            transform: perspective(900px) translateY(26px) rotateX(14deg);
        }
        100% {
            opacity: 1;
            transform: perspective(900px) translateY(0) rotateX(0deg);
        }
    }

    @keyframes flagUnfurl {
        from { transform: scaleY(0); }
        to { transform: scaleY(1); }
    }

    .detail-wrapper {
        display: grid;
        grid-template-columns: 16px 1fr;
        border: 1px solid var(--border);
        border-radius: 22px;
        overflow: hidden;
        background: linear-gradient(145deg, #172340, #0F172D);
        margin-top: 0.8rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 32px 75px rgba(2, 5, 18, 0.72);
        animation: anamorphicEmerge 0.9s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    .detail-flag-bar {
        background: var(--flag-v);
        transform-origin: top;
        animation: flagUnfurl 0.85s cubic-bezier(0.2, 0.8, 0.2, 1) 0.1s both;
    }

    .detail-panel {
        padding: 2rem 2.3rem;
    }

    .detail-meta {
        color: var(--accent);
        font-size: .88rem;
        font-weight: 700;
        letter-spacing: .08em;
        text-transform: uppercase;
        animation: anamorphicTextRise 0.75s ease-out 0.15s both;
    }

    .detail-title {
        font-family: 'Playfair Display', 'Noto Serif Devanagari', serif;
        font-size: clamp(2rem, 4.2vw, 3.3rem);
        line-height: 1.15;
        color: var(--text);
        margin: .45rem 0 .6rem;
        animation: anamorphicTextRise 0.8s ease-out 0.22s both;
    }

    .detail-flag-rule {
        height: 6px;
        width: min(240px, 55%);
        border-radius: 4px;
        background: var(--flag-h);
        margin: 0.3rem 0 1.1rem;
        box-shadow: 0 0 0 1px rgba(255,255,255,0.16);
        animation: anamorphicTextRise 0.8s ease-out 0.28s both;
    }

    .detail-official {
        color: #A5AEC2;
        font-size: 1rem;
        margin-bottom: 1.1rem;
        animation: anamorphicTextRise 0.8s ease-out 0.32s both;
    }

    .detail-theme {
        font-family: 'Playfair Display', 'Noto Serif Devanagari', serif;
        color: var(--accent);
        font-size: 1.38rem;
        font-weight: 600;
        animation: anamorphicTextRise 0.8s ease-out 0.36s both;
    }

    .detail-content-anim {
        animation: anamorphicTextRise 0.85s ease-out 0.44s both;
    }

    .detail-body {
        color: #EAE6DC;
        font-size: 1.05rem;
        line-height: 1.9;
        background: rgba(255,255,255,0.03);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 1.35rem 1.5rem;
    }

    .evidence-item {
        border-left: 4px solid var(--accent);
        background: rgba(255,255,255,.04);
        padding: .85rem 1.05rem;
        margin: .65rem 0;
        border-radius: 0 12px 12px 0;
        color: #EAE6DC;
        line-height: 1.7;
        font-size: 0.98rem;
    }

    .visual-card {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        background: rgba(255,255,255,0.045);
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 0.85rem 1.1rem;
        margin: 0.5rem 0;
        text-decoration: none !important;
        transition: border-color 0.2s ease, transform 0.15s ease;
    }

    .visual-card:hover {
        border-color: var(--gold);
        transform: translateY(-1px);
    }

    .visual-card-title {
        color: var(--gold-light);
        font-weight: 600;
        font-size: 0.96rem;
    }

    .visual-card-sub {
        color: var(--muted);
        font-size: 0.82rem;
    }

    .notice {
        background: rgba(217,181,109,.08);
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 1rem 1.2rem;
        color: #E8D9B9;
        line-height: 1.7;
        margin: 1.2rem 0;
    }

    .footer {
        text-align: center;
        padding: 2rem 1rem;
        color: var(--muted);
        border-top: 1px solid var(--border);
        margin-top: 3rem;
        font-size: .85rem;
    }

    /* ---------- Buttons: always clickable + smooth motion ---------- */
    div[data-testid="stButton"],
    div.stButton {
        position: relative !important;
        z-index: 9999 !important;
        pointer-events: auto !important;
    }

    div.stButton > button {
        position: relative !important;
        z-index: 9999 !important;
        pointer-events: auto !important;
        overflow: hidden !important;
        background: #172340 !important;
        color: #F4F0E6 !important;
        border: 1px solid rgba(217,181,109,.45) !important;
        border-radius: 10px !important;
        min-height: 46px !important;
        font-weight: 600 !important;
        font-family: 'DM Sans', 'Noto Serif Devanagari', sans-serif;
        cursor: pointer !important;
        box-shadow: 0 2px 0 rgba(0,0,0,.25), 0 8px 18px rgba(2,5,18,.35) !important;
        transition:
            transform .28s var(--ease-out),
            box-shadow .28s var(--ease-out),
            border-color .28s ease,
            background-color .28s ease,
            color .28s ease !important;
        will-change: transform;
    }

    /* gold shine that sweeps across on hover */
    div.stButton > button::before {
        content: "";
        position: absolute;
        inset: 0;
        background: linear-gradient(110deg, transparent 30%, rgba(241,217,165,.22) 50%, transparent 70%);
        transform: translateX(-120%);
        transition: transform .7s var(--ease-out);
        pointer-events: none;
    }

    div.stButton > button:hover:not(:disabled) {
        border-color: #FFD700 !important;
        color: #FFFFFF !important;
        background: #24355E !important;
        transform: translateY(-3px);
        box-shadow: 0 2px 0 rgba(0,0,0,.25), 0 14px 28px rgba(2,5,18,.5), 0 0 0 3px rgba(255,215,0,.12) !important;
    }

    div.stButton > button:hover:not(:disabled)::before {
        transform: translateX(120%);
    }

    /* press-down feel on click or tap */
    div.stButton > button:active:not(:disabled) {
        transform: translateY(0) scale(.97);
        transition-duration: .08s !important;
        box-shadow: 0 1px 0 rgba(0,0,0,.25), 0 4px 10px rgba(2,5,18,.4) !important;
    }

    div.stButton > button:focus-visible {
        outline: 2px solid #F1D9A5 !important;
        outline-offset: 3px !important;
    }

    div.stButton > button:disabled {
        opacity: .45 !important;
        cursor: not-allowed !important;
        transform: none !important;
        box-shadow: none !important;
    }
    div.stButton > button:disabled::before { display: none; }

    @media(max-width: 768px) {
        .hero { padding: 1.6rem 1.3rem; }
        .hero:after { font-size: 6rem; right: 2%; }
        .detail-panel { padding: 1.25rem; }
    }

    @media(prefers-reduced-motion: reduce) {
        * {
            animation: none !important;
            transition: none !important;
        }
        div.stButton > button,
        div.stButton > button::before {
            transition: none !important;
        }
        div.stButton > button:hover:not(:disabled),
        div.stButton > button:active:not(:disabled) {
            transform: none !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# COMPLETE 33-COUNTRY DATABASE
# ============================================================

COUNTRIES = {
    "IND": {
        "name": "India",
        "name_hi": "भारत",
        "official": "Republic of India",
        "flag": "🇮🇳",
        "period": "Antiquity – Present",
        "period_hi": "प्राचीन काल – वर्तमान",
        "category": "Epic origins",
        "category_hi": "महाकाव्य का उद्गम",
        "theme": "Kurukshetra & the UNESCO Bhagavadgita Manuscript Collection",
        "theme_hi": "कुरुक्षेत्र एवं यूनेस्को भगवद्गीता पांडुलिपि संग्रह",
        "en": (
            "The Bhagavad Gita—700 verses across 18 chapters within the Bhishma Parva of the Mahabharata—was spoken "
            "by Lord Krishna to Arjuna on the battlefield of Kurukshetra (present-day Haryana), opening with the words "
            "'Dharmakshetre Kurukshetre' and commemorated at Brahma Sarovar. In April 2025, UNESCO inscribed the Manuscript "
            "Collection of the Bhagavadgita preserved at the Bhandarkar Oriental Research Institute (BORI), Pune—including "
            "16th-century Sanskrit palm-leaf manuscripts in Malayalam script—into its Memory of the World International Register."
        ),
        "hi": (
            "महाभारत के भीष्म पर्व में निहित 18 अध्यायों और 700 श्लोकों वाली श्रीमद्भगवद्गीता का उपदेश भगवान श्रीकृष्ण ने "
            "हरियाणा के कुरुक्षेत्र में अर्जुन को दिया था। गीता का पहला श्लोक 'धर्मक्षेत्रे कुरुक्षेत्रे' से आरंभ होता है, जिसका स्मरण "
            "कुरुक्षेत्र के ब्रह्म सरोवर पर भव्य रथ मूर्तिशिल्प में किया गया है। अप्रैल 2025 में यूनेस्को ने पुणे स्थित भंडारकर "
            "प्राच्य विद्या संशोधन संस्थान (BORI) के भगवद्गीता पांडुलिपि संग्रह को मेमोरी ऑफ़ द वर्ल्ड रजिस्टर में सम्मिलित किया।"
        ),
        "evidence": [
            "Brahma Sarovar, Kurukshetra: Sacred pilgrimage site and monumental chariot sculpture of Krishna and Arjuna.",
            "BORI, Pune (April 2025): Bhagavadgita Manuscript Collection inscribed in UNESCO's Memory of the World Register.",
            "Multilingual Scripts: Preserved across India in Devanagari, Malayalam, Sharada, and regional palm-leaf traditions."
        ],
        "evidence_hi": [
            "ब्रह्म सरोवर, कुरुक्षेत्र: 'धर्मक्षेत्रे कुरुक्षेत्रे' की पवित्र भूमि और श्रीकृष्ण-अर्जुन रथ मूर्तिशिल्प।",
            "भंडारकर संस्थान (BORI), पुणे: अप्रैल 2025 में यूनेस्को मेमोरी ऑफ़ द वर्ल्ड रजिस्टर में सम्मिलित।",
            "विविध लिपियाँ: 16वीं शताब्दी की मलयालम लिपि ताड़पत्र पांडुलिपि सहित संपूर्ण भारत में सुरक्षित।"
        ],
        "visuals": [
            ("Brahma Sarovar Chariot Sculpture, Kurukshetra", "Wikimedia Commons Photo Archive"),
            ("Bhandarkar Oriental Research Institute (BORI) Gita MSS", "UNESCO Memory of the World")
        ],
        "search": "Brahma Sarovar Kurukshetra chariot UNESCO Bhagavadgita BORI Pune",
    },

    "KHM": {
        "name": "Cambodia",
        "name_hi": "कंबोडिया",
        "official": "Kingdom of Cambodia",
        "flag": "🇰🇭",
        "period": "7th – 12th Century CE",
        "period_hi": "7वीं – 12वीं शताब्दी ईस्वी",
        "category": "Temple heritage",
        "category_hi": "मंदिर शिल्प एवं अभिलेख",
        "theme": "Angkor Wat Kurukshetra Reliefs, Veal Kantel & Banteay Srei",
        "theme_hi": "अंगकोर वाट कुरुक्षेत्र शिल्प, वील कांटेल और बंतेय स्रेई",
        "en": (
            "Cambodia preserves some of Southeast Asia's earliest and grandest Mahabharata heritage. The 7th-century CE "
            "Sanskrit Veal Kantel stone inscription (K. 359) records the donation of a complete copy of the Mahabharata "
            "and establishes a ritual for its continuous daily recitation. At Banteay Srei (c. 967 CE), a sandstone pediment "
            "(now at Musée Guimet, Paris) depicts Sunda and Upasunda fighting over Tilottama, while Angkor Wat's 12th-century "
            "west gallery features monumental bas-reliefs of the Battle of Kurukshetra, Krishna, Arjuna, and Bhishma on his bed of arrows."
        ),
        "hi": (
            "कंबोडिया में दक्षिण-पूर्व एशिया के सबसे प्राचीन और भव्य महाभारत प्रमाण सुरक्षित हैं। 7वीं शताब्दी ईस्वी के संस्कृत "
            "वील कांटेल अभिलेख (K. 359) में महाभारत की संपूर्ण प्रति दान करने और प्रतिदिन नियमित पाठ की परंपरा का उल्लेख है। "
            "बंतेय स्रेई मंदिर (लगभग 967 ईस्वी) के बलुआ पत्थर के तोरण में अप्सरा तिलोत्तमा के लिए सुंद-उपसुंद युद्ध तथा 12वीं शताब्दी "
            "के अंगकोर वाट की पश्चिमी दीवार पर कुरुक्षेत्र युद्ध और बाणों की शय्या पर लेटे भीष्म पितामह की नक्काशी उकेरी गई है।"
        ),
        "evidence": [
            "Veal Kantel Inscription K. 359 (7th c. CE): Sanskrit plaque recording the donation and daily recitation of a complete Mahabharata.",
            "Angkor Wat West Gallery (12th c. CE): Monumental Khmer bas-relief depicting the Battle of Kurukshetra, Krishna, Arjuna, and Bhishma.",
            "Banteay Srei Pediment (c. 967 CE): Sandstone carving of Sunda and Upasunda battling over Tilottama (Musée Guimet, Paris)."
        ],
        "evidence_hi": [
            "वील कांटेल अभिलेख K. 359 (7वीं शताब्दी): संपूर्ण महाभारत के दान और दैनिक पाठ का संस्कृत शिलालेख।",
            "अंगकोर वाट (12वीं शताब्दी): पश्चिमी दीवार पर कुरुक्षेत्र युद्ध, कृष्ण, अर्जुन और भीष्म की भव्य नक्काशी।",
            "बंतेय स्रेई तोरण (लगभग 967 ईस्वी): सुंद और उपसुंद युद्ध का शिल्प (वर्तमान में गिमे संग्रहालय, पेरिस)।"
        ],
        "visuals": [
            ("Battle of Kurukshetra Bas-Relief, Angkor Wat", "Wikimedia Commons Gallery"),
            ("Banteay Srei Sunda & Upasunda Pediment", "Musée Guimet / Wikimedia Commons")
        ],
        "search": "Angkor Wat Kurukshetra relief Veal Kantel K359 Banteay Srei Mahabharata",
    },

    "LAO": {
        "name": "Laos",
        "name_hi": "लाओस",
        "official": "Lao People's Democratic Republic",
        "flag": "🇱🇦",
        "period": "5th – 6th Century CE",
        "period_hi": "5वीं – 6वीं शताब्दी ईस्वी",
        "category": "Sanskrit heritage",
        "category_hi": "पवित्र भूगोल एवं संस्कृत अभिलेख",
        "theme": "The Devanika Stele: A New Kurukshetra Near Vat Phou",
        "theme_hi": "देवानीका स्तंभलेख: लाओस में एक नया कुरुक्षेत्र",
        "en": (
            "Discovered at Vat Luang Kau near the ancient sanctuary of Vat Phou in southern Laos, the 5th–6th century CE "
            "Sanskrit Devanika Stele honors King Devanika for consecrating a sacred pilgrimage site (tirtha) named Kurukshetra. "
            "The inscription praises King Devanika as equal to Yudhishthira in dharma and Dhananjaya (Arjuna) in battle, "
            "endowing the new Lao tirtha with the spiritual merit of the original Indian Kurukshetra."
        ),
        "hi": (
            "दक्षिणी लाओस के प्राचीन धार्मिक स्थल वाट फू के निकट वाट लुआंग काउ से प्राप्त 5वीं-6वीं शताब्दी ईस्वी के संस्कृत "
            "देवानीका स्तंभलेख में राजा देवानीका द्वारा 'कुरुक्षेत्र' नामक नए पवित्र तीर्थ की स्थापना का वर्णन है। इस अभिलेख में "
            "राजा की तुलना धर्म के पालन में युधिष्ठिर और युद्ध में शत्रुओं को जीतने में धनंजय (अर्जुन) से की गई है।"
        ),
        "evidence": [
            "Devanika Stele, Vat Luang Kau (5th–6th c. CE): Sanskrit inscription founding a new pilgrimage tirtha named Kurukshetra.",
            "Epic Royal Ideals: Compares King Devanika directly to Yudhishthira (dharma) and Dhananjaya/Arjuna (valor)."
        ],
        "evidence_hi": [
            "देवानीका स्तंभलेख, वाट लुआंग काउ (5वीं-6वीं शताब्दी): लाओस में 'कुरुक्षेत्र' तीर्थ की स्थापना का संस्कृत अभिलेख।",
            "महाभारत के आदर्श: राजा देवानीका की तुलना युधिष्ठिर और धनंजय (अर्जुन) से की गई।"
        ],
        "visuals": [
            ("Vat Phou & Champasak Archaeological Heritage", "UNESCO / Wikimedia Commons")
        ],
        "search": "Devanika stele Vat Luang Kau Vat Phou Kurukshetra Laos",
    },

    "IDN": {
        "name": "Indonesia",
        "name_hi": "इंडोनेशिया",
        "official": "Republic of Indonesia",
        "flag": "🇮🇩",
        "period": "7th Century CE – Present",
        "period_hi": "7वीं शताब्दी ईस्वी – वर्तमान",
        "category": "Living traditions",
        "category_hi": "जीवंत नाट्य, मंदिर एवं साहित्य",
        "theme": "Wayang Kulit, Old Javanese Bhismaparwa & Arjuna Wijaya",
        "theme_hi": "वायंग कुलित, प्राचीन जावानी भीष्मपर्व और अर्जुन विजय स्मारक",
        "en": (
            "Indonesia sustains one of the world's richest living Mahabharata traditions across Java and Bali. The Old Javanese "
            "Bhismaparwa preserves Bhagavad Gita dialogues on swadharma, while Kakawin Bharatayuddha palm-leaf (lontar) "
            "manuscripts, Kamasan Balinese temple cloth paintings (Asian Art Museum #2004.96), Wayang Kulit shadow puppetry "
            "and Wayang Beber scroll storytelling (UNESCO Intangible Heritage), the 7th–8th century Dieng Plateau temples "
            "(named Arjuna, Bima, Sikandi, Puntadewa, Sembadra), Prambanan Vishnu Temple reliefs, and I Nyoman Nuarta's "
            "1987 Arjuna Wijaya chariot monument in Jakarta anchor the epic in daily Indonesian life."
        ),
        "hi": (
            "जावा और बाली में महाभारत की अत्यंत समृद्ध जीवंत परंपरा विद्यमान है। प्राचीन जावानी भीष्मपर्व में स्वधर्म पर आधारित "
            "भगवद्गीता के संवाद सुरक्षित हैं। बाली की भारतयुद्ध ताड़पत्र (लोंतार) पांडुलिपियाँ, कामासन मंदिर के युद्ध-पट चित्र, "
            "यूनेस्को विरासत वायंग कुलित कठपुतली और वायंग बेबर चित्र-कथा, 7वीं-8वीं शताब्दी के डिएंग पठार मंदिर (अर्जुन, भीम, "
            "श्रीकंडी, पुंटदेव, सेम्बद्रा), प्रम्बानन विष्णु मंदिर की कृष्ण कथाएँ और जकार्ता का 1987 का अर्जुन विजय रथ स्मारक "
            "इंडोनेशिया की संस्कृति में महाभारत की गहरी जड़ों को दर्शाते हैं।"
        ),
        "evidence": [
            "Old Javanese Bhismaparwa & Lontar MSS: Embeds Krishna–Arjuna Gita teachings on swadharma in Javanese/Balinese script.",
            "Wayang Kulit & Wayang Beber: UNESCO Intangible Cultural Heritage shadow-puppet and painted-scroll storytelling.",
            "Dieng Plateau Temples (7th–8th c.) & Arjuna Wijaya Monument, Jakarta (1987): Monumental architecture and bronze chariot sculpture."
        ],
        "evidence_hi": [
            "प्राचीन जावानी भीष्मपर्व एवं लोंतार पांडुलिपियाँ: स्वधर्म पर कृष्ण-अर्जुन संवाद का जावानी रूपांतरण।",
            "वायंग कुलित एवं वायंग बेबर: यूनेस्को द्वारा मान्यता प्राप्त छाया-कठपुतली और चित्रित पट्ट कथा परंपरा।",
            "डिएंग मंदिर समूह (7वीं-8वीं शताब्दी) एवं अर्जुन विजय स्मारक, जकार्ता (1987)।"
        ],
        "visuals": [
            ("Arjuna Wijaya Chariot Monument, Jakarta", "Wikimedia Commons"),
            ("Arjuna Temple, Dieng Plateau, Central Java", "Wikimedia Commons"),
            ("Wayang Kulit Shadow Puppets, Indonesia", "UNESCO / Wikimedia Commons")
        ],
        "search": "Indonesia Bhismaparwa Bharatayuddha Arjuna Wijaya Jakarta Dieng Wayang",
    },

    "NPL": {
        "name": "Nepal",
        "name_hi": "नेपाल",
        "official": "Federal Democratic Republic of Nepal",
        "flag": "🇳🇵",
        "period": "1637 CE – 18th Century",
        "period_hi": "1637 ईस्वी – 18वीं शताब्दी",
        "category": "Manuscripts and temples",
        "category_hi": "मंदिर शिल्प एवं संस्कृत टीका",
        "theme": "Krishna Mandir Frieze (Patan) & Bhaktapur Gita Tika",
        "theme_hi": "कृष्ण मंदिर (पाटन) की नक्काशी और भक्तपुर भगवद्गीता टीका",
        "en": (
            "Built in 1637 by King Siddhinarasimh Malla in Patan Durbar Square, the stone Krishna Mandir carries sequential "
            "narrative friezes of the Ramayana on its lower level and the Mahabharata on the level above (255 documented "
            "epic scenes). In Bhaktapur, an 18th-century (Nepal Samvat 904) 168-folio Devanagari manuscript copied by "
            "Yoganarayana preserves Sridhara Swami's Sanskrit commentary (Bhagvat Gita Tika, EAP790/21/15)."
        ),
        "hi": (
            "1637 में राजा सिद्धिनरसिंह मल्ल द्वारा पाटन दरबार स्क्वायर में निर्मित कृष्ण मंदिर की पत्थर की दीवारों पर निचली मंज़िल "
            "पर रामायण और ऊपरी मंज़िल पर महाभारत की कथाएँ क्रमबद्ध पैनलों में उकेरी गई हैं। भक्तपुर में नेपाल संवत 904 (18वीं शताब्दी) "
            "में लेखक योगनारायण द्वारा देवनागरी लिपि में प्रतिलिपि की गई 168 पृष्ठों की 'भगवद्गीता टीका' (श्रीधर स्वामी रचित) "
            "नेपाल के अमृत रत्न शाक्य संग्रह में सुरक्षित है।"
        ),
        "evidence": [
            "Krishna Mandir, Patan Durbar Square (1637): Upper-level carved stone frieze depicting Mahabharata episodes.",
            "Bhagvat Gita Tika, Bhaktapur (Nepal Samvat 904): 168-page Devanagari manuscript of Sridhara Swami's Sanskrit commentary."
        ],
        "evidence_hi": [
            "कृष्ण मंदिर, पाटन दरबार स्क्वायर (1637): ऊपरी मंज़िल पर महाभारत की पत्थर पर नक्काशी।",
            "भगवद्गीता टीका, भक्तपुर (नेपाल संवत 904): श्रीधर स्वामी की संस्कृत टीका की 168 पृष्ठों की देवनागरी पांडुलिपि।"
        ],
        "visuals": [
            ("Krishna Mandir, Patan Durbar Square, Nepal", "Wikimedia Commons"),
            ("Bhagvat Gita Tika Manuscript (EAP790/21/15)", "British Library Endangered Archives")
        ],
        "search": "Krishna Mandir Patan Mahabharata frieze Bhaktapur Bhagvat Gita Tika",
    },

    "MYS": {
        "name": "Malaysia",
        "name_hi": "मलेशिया",
        "official": "Malaysia",
        "flag": "🇲🇾",
        "period": "Traditional – Present",
        "period_hi": "पारंपरिक काल – वर्तमान",
        "category": "Performance traditions",
        "category_hi": "छाया-कठपुतली नाट्य परंपरा",
        "theme": "Pendawa Lima & Kelantan Wayang Kulit Tradition",
        "theme_hi": "पेंडावा लीमा और मलेशियाई छाया-कठपुतली परंपरा",
        "en": (
            "In Malaysian traditional shadow theatre (Wayang Kulit Kelantan), Mahabharata episodes are performed under "
            "the Pendawa Lima (Five Pandavas) cycle. Renowned master puppet-maker Tok Awang Lah of Tumpat, Kelantan crafted "
            "intricate carved and painted hide-and-bamboo puppets of Arjuna (now preserved in the British Museum, As1970,02.55)."
        ),
        "hi": (
            "मलेशिया के पारंपरिक छाया-कठपुतली नाटकों (वायंग कुलित केलंतान) में महाभारत की कथाएँ 'पेंडावा लीमा' (पाँच पांडव) "
            "के रूप में प्रस्तुत की जाती हैं। केलंतान राज्य के तुम्पाट में प्रसिद्ध कठपुतली निर्माता टोक अवांग लाह द्वारा चमड़े और "
            "बाँस से बनाई गई अर्जुन की पारंपरिक कठपुतली (ब्रिटिश म्यूज़ियम, As1970,02.55) मलय कला में महाभारत के प्रभाव का प्रमाण है।"
        ),
        "evidence": [
            "Pendawa Lima Cycle: Traditional Malay shadow-puppet repertoire centered on the five Pandava brothers.",
            "Arjuna Puppet by Tok Awang Lah (1950s–60s): Carved hide & bamboo figure from Tumpat, Kelantan (British Museum)."
        ],
        "evidence_hi": [
            "पेंडावा लीमा परंपरा: मलेशियाई छाया-कठपुतली नाटकों में पाँच पांडवों की कथाएँ।",
            "टोक अवांग लाह की अर्जुन कठपुतली (1950–60): तुम्पाट, केलंतान में निर्मित (ब्रिटिश म्यूज़ियम में सुरक्षित)।"
        ],
        "visuals": [
            ("Arjuna Shadow Puppet by Tok Awang Lah (As1970,02.55)", "British Museum Collection")
        ],
        "search": "Tok Awang Lah Arjuna shadow puppet Kelantan Pendawa Lima British Museum",
    },

    "FRA": {
        "name": "France",
        "name_hi": "फ़्रांस",
        "official": "French Republic",
        "flag": "🇫🇷",
        "period": "1985 – Present",
        "period_hi": "1985 – वर्तमान",
        "category": "Theatre and scholarship",
        "category_hi": "विश्व रंगमंच एवं कला संग्रह",
        "theme": "Peter Brook & Jean-Claude Carrière's The Mahabharata (Avignon, 1985)",
        "theme_hi": "पीटर ब्रुक और जाँ-क्लोद कैरियर का ऐतिहासिक महाभारत नाटक (1985)",
        "en": (
            "On 7 July 1985 at the 39th Festival d'Avignon (Carrière de Boulbon open quarry), director Peter Brook and "
            "French writer Jean-Claude Carrière premiered a landmark nine-hour theatrical adaptation of the Mahabharata "
            "in three parts—The Dice Game, Exile in the Forest, and The War—with Mallika Sarabhai as Draupadi, Vittorio "
            "Mezzogiorno as Arjuna, and Maurice Bénichou as Krishna. Paris's Musée Guimet also houses the 10th-century "
            "Banteay Srei Mahabharata pediment."
        ),
        "hi": (
            "7 जुलाई 1985 को 39वें एविग्नॉन महोत्सव में कैरियर द बोबोन की खुली पत्थर खदान में निर्देशक पीटर ब्रुक और फ़्रांसीसी "
            "लेखक जाँ-क्लोद कैरियर ने महाभारत पर आधारित नौ घंटे के ऐतिहासिक नाटक का मंचन किया। तीन भागों—द्यूत क्रीड़ा, वनवास "
            "और युद्ध—में प्रस्तुत इस नाटक में मल्लिका साराभाई ने द्रौपदी, विटोरियो मेज्जोजोर्नी ने अर्जुन और मौरिस बेनिशू ने श्रीकृष्ण "
            "की भूमिका निभाई। पेरिस के गिमे संग्रहालय में बंतेय स्रेई का महाभारत शिल्प भी सुरक्षित है।"
        ),
        "evidence": [
            "39th Festival d'Avignon (7 July 1985): Landmark international stage adaptation by Peter Brook & Jean-Claude Carrière.",
            "Musée Guimet, Paris: Preserves the c. 967 CE Sunda & Upasunda sandstone pediment from Cambodia."
        ],
        "evidence_hi": [
            "39वाँ एविग्नॉन महोत्सव (7 जुलाई 1985): पीटर ब्रुक और जाँ-क्लोद कैरियर की विश्वप्रसिद्ध नाट्य प्रस्तुति।",
            "गिमे संग्रहालय, पेरिस: कंबोडिया के बंतेय स्रेई मंदिर का सुंद-उपसुंद शिल्प सुरक्षित।"
        ],
        "visuals": [
            ("Peter Brook's The Mahabharata (1985/1989)", "Festival d'Avignon Archive")
        ],
        "search": "Peter Brook Jean Claude Carriere Mahabharata Avignon 1985",
    },

    "GBR": {
        "name": "United Kingdom",
        "name_hi": "यूनाइटेड किंगडम (ब्रिटेन)",
        "official": "United Kingdom",
        "flag": "🇬🇧",
        "period": "1785 – Present",
        "period_hi": "1785 – वर्तमान",
        "category": "Translation and archives",
        "category_hi": "प्रथम अंग्रेज़ी अनुवाद एवं पांडुलिपि संग्रह",
        "theme": "Charles Wilkins' 1785 English Gita, Razmnama & Bodleian MSS",
        "theme_hi": "चार्ल्स विल्किन्स का पहला अंग्रेज़ी अनुवाद (1785) एवं ऑक्सफोर्ड पांडुलिपियाँ",
        "en": (
            "In 1785, C. Nourse in London published Charles Wilkins' 'The Bhagvat-Geeta, or Dialogues of Kreeshna and Arjoon'—"
            "the first direct Sanskrit-to-English translation, featuring a preface by Warren Hastings. British institutions "
            "also hold the 1598 Mughal Razmnama painting of Duryodhana and Shalya by Kamal, the illustrated Sharada-script "
            "Pañcaratnagītā (MS. Chandra Shum Shere g.26, donated to Oxford's Bodleian Library in 1909), and the 317-page "
            "Raffles Old Javanese Bharatayuddha manuscript (Royal Asiatic Society, London, digitized in 2025)."
        ),
        "hi": (
            "1785 में लंदन में सी. नॉर्स ने चार्ल्स विल्किन्स द्वारा संस्कृत से अंग्रेज़ी में अनूदित पहली भगवद्गीता ('द भगवत-गीता, "
            "ऑर डायलॉग्स ऑफ कृष्ण एंड अर्जुन') प्रकाशित की, जिसमें वॉरेन हेस्टिंग्स की प्रस्तावना थी। ब्रिटेन के संग्रहालयों में "
            "चित्रकार कमल द्वारा 1598 में निर्मित मुगल रज़्मनामा चित्र (दुर्योधन और शल्य), ऑक्सफोर्ड की बोडलियन लाइब्रेरी की "
            "सचित्र शारदा पांडुलिपि (MS. Chandra Shum Shere g.26) और रॉयल एशियाटिक सोसाइटी की जावानी भारतयुद्ध पांडुलिपि सुरक्षित हैं।"
        ),
        "evidence": [
            "Charles Wilkins (London, 1785): First Sanskrit-to-English translation of the Bhagavad Gita (18 lectures with notes).",
            "Bodleian Library, Oxford (MS. Chandra Shum Shere g.26): Illustrated 110-folio Sharada-script Gita manuscript.",
            "Royal Asiatic Society & British Museum: Raffles Old Javanese Bharatayuddha MS (1830) & 1598 Razmnama miniature."
        ],
        "evidence_hi": [
            "चार्ल्स विल्किन्स (लंदन, 1785): संस्कृत से अंग्रेज़ी में भगवद्गीता का प्रथम मुद्रित अनुवाद।",
            "बोडलियन लाइब्रेरी, ऑक्सफोर्ड: शारदा लिपि की सचित्र पञ्चरत्नगीता पांडुलिपि (110 पृष्ठ)।",
            "रॉयल एशियाटिक सोसाइटी, लंदन: लेडी सोफिया रैफल्स द्वारा दान की गई प्राचीन जावानी भारतयुद्ध पांडुलिपि।"
        ],
        "visuals": [
            ("Title Page of Charles Wilkins' The Bhagvat-Geeta (1785)", "Wikimedia Commons"),
            ("Bodleian Library MS. Chandra Shum Shere g.26", "Digital Bodleian"),
            ("Raffles Javanese Bharatayuddha Manuscript", "Royal Asiatic Society Digital")
        ],
        "search": "Charles Wilkins Bhagvat-Geeta 1785 Bodleian Chandra Shum Shere Raffles Bharatayuddha",
    },

    "NLD": {
        "name": "Netherlands",
        "name_hi": "नीदरलैंड",
        "official": "Kingdom of the Netherlands",
        "flag": "🇳🇱",
        "period": "19th Century – Present",
        "period_hi": "19वीं शताब्दी – वर्तमान",
        "category": "Museum collections",
        "category_hi": "संग्रहालय विरासत",
        "theme": "Mask of Princess Sikandi at the Rijksmuseum, Amsterdam",
        "theme_hi": "रिज्क्सम्यूज़ियम, एम्स्टर्डम में राजकुमारी शिखंडी का जावानी मुखौटा",
        "en": (
            "The Rijksmuseum in Amsterdam preserves a 19th-century painted wooden Javanese theatre mask (inventory "
            "AK-RAK-2006-2, 17 × 15.7 × 9.4 cm) representing Astina / Princess Sikandi (Shikhandi), celebrated in Javanese "
            "Mahabharata theatre traditions as a heroic warrior and wife of Arjuna."
        ),
        "hi": (
            "एम्स्टर्डम के रिज्क्सम्यूज़ियम में 1800 से 1900 के बीच जावा में निर्मित लकड़ी का रंगीन नाट्य मुखौटा (AK-RAK-2006-2) "
            "सुरक्षित है, जो जावानी महाभारत परंपरा की प्रमुख पात्र राजकुमारी शिखंडी (अस्तिना) को दर्शाता है। जावानी परंपरा में "
            "शिखंडी को अर्जुन की पत्नी और वीर योद्धा के रूप में प्रस्तुत किया गया है।"
        ),
        "evidence": [
            "Rijksmuseum, Amsterdam (AK-RAK-2006-2): 19th-century painted wooden Javanese mask of Princess Sikandi."
        ],
        "evidence_hi": [
            "रिज्क्सम्यूज़ियम, एम्स्टर्डम (AK-RAK-2006-2): जावा में निर्मित राजकुमारी शिखंडी का 19वीं शताब्दी का लकड़ी का मुखौटा।"
        ],
        "visuals": [
            ("Mask of Princess Sikandi (AK-RAK-2006-2)", "Rijksmuseum Amsterdam Online")
        ],
        "search": "Rijksmuseum Mask of Astina Princess Sikandi AK-RAK-2006-2",
    },

    "DEU": {
        "name": "Germany",
        "name_hi": "जर्मनी",
        "official": "Federal Republic of Germany",
        "flag": "🇩🇪",
        "period": "1823 – 1846",
        "period_hi": "1823 – 1846",
        "category": "Indology",
        "category_hi": "यूरोपीय संस्कृत अध्ययन",
        "theme": "Schlegel's Sanskrit–Latin Gita (1823) & Spitzer Manuscript (SHT 810)",
        "theme_hi": "श्लेगल का संस्कृत-लैटिन गीता संस्करण (1823) और स्पिट्ज़र पांडुलिपि",
        "en": (
            "In 1823 in Bonn, German Indologist August Wilhelm von Schlegel published 'Bhagavad-Gita: id est Thespesion Melos', "
            "pairing Devanagari Sanskrit text with a critical Latin translation (revised by Christian Lassen in 1846). German "
            "collections also preserve the fragmentary palm-leaf Spitzer Manuscript (SHT 810, discovered at Kizil, Xinjiang, "
            "dated c. 130–250 CE), which records one of the earliest known lists of Mahabharata parvans."
        ),
        "hi": (
            "1823 में जर्मन विद्वान ऑगस्ट विल्हेल्म फॉन श्लेगल ने बॉन से देवनागरी संस्कृत पाठ और लैटिन अनुवाद सहित "
            "'भगवद्गीता: इद एस्त थेस्पेसियन मेलोस' प्रकाशित की, जिसका 1846 में क्रिश्चियन लासेन ने संपादन किया। जर्मन संग्रह "
            "में शिनजियांग के किज़िल से प्राप्त ताड़पत्र स्पिट्ज़र पांडुलिपि (SHT 810, दूसरी-तीसरी शताब्दी ईस्वी) भी सुरक्षित है, "
            "जिसमें महाभारत के प्रमुख पर्वों की सबसे प्रारंभिक सूचियों में से एक दर्ज है।"
        ),
        "evidence": [
            "A.W. von Schlegel (Bonn, 1823): First European critical Devanagari Sanskrit & Latin edition of the Bhagavad Gita.",
            "Spitzer Manuscript (SHT 810, Berlin): Early Central Asian palm-leaf fragment listing the parvans of the Mahabharata."
        ],
        "evidence_hi": [
            "ऑगस्ट विल्हेल्म फॉन श्लेगल (बॉन, 1823): देवनागरी संस्कृत और लैटिन अनुवाद का पहला यूरोपीय संस्करण।",
            "स्पिट्ज़र पांडुलिपि (SHT 810): मध्य एशिया से प्राप्त ताड़पत्र खंड, जिसमें महाभारत के पर्वों की प्राचीन सूची है।"
        ],
        "visuals": [
            ("Title Page of Schlegel's Bhagavad-Gita (Bonn, 1823)", "Wikimedia Commons"),
            ("Spitzer Manuscript SHT 810 Fragment", "IDP / Berlin-Brandenburg Academy")
        ],
        "search": "August Wilhelm von Schlegel Bhagavad-Gita 1823 Spitzer Manuscript SHT 810",
    },

    "USA": {
        "name": "United States",
        "name_hi": "संयुक्त राज्य अमेरिका",
        "official": "United States of America",
        "flag": "🇺🇸",
        "period": "1893 – Present",
        "period_hi": "1893 – वर्तमान",
        "category": "Philosophy and diaspora",
        "category_hi": "वैश्विक दर्शन एवं संग्रहालय धरोहर",
        "theme": "Swami Vivekananda (Chicago, 1893) & Museum Collections",
        "theme_hi": "स्वामी विवेकानंद (शिकागो, 1893) एवं अमेरिकी संग्रहालय धरोहर",
        "en": (
            "On 11 September 1893, Swami Vivekananda quoted the Bhagavad Gita's message of universal spiritual paths in his "
            "address at the World's Parliament of Religions in Chicago. Major US museums preserve remarkable epic artifacts: "
            "the Metropolitan Museum of Art (New York) holds 1616–17 Mughal Razmnama paintings ('Arjuna Battles Raja "
            "Tamradhvaja' #55.121.30 and 'Bhima Defeats Duryodhana' #55.121.32) and a Balinese wooden Bhima kris stand "
            "(#36.25.1276); Middlebury College Museum holds an 18th/19th-century Kashmiri/Punjabi illustrated Vishvarupa Gita "
            "manuscript (#2018.039); and the Asian Art Museum (San Francisco) holds a 19th-century Balinese Kamasan battle cloth (#2004.96)."
        ),
        "hi": (
            "11 सितंबर 1893 को शिकागो के विश्व धर्म संसद में स्वामी विवेकानंद ने भगवद्गीता के सार्वभौमिक संदेश को उद्धृत करते हुए "
            "विश्व दर्शकों के समक्ष भारतीय दर्शन प्रस्तुत किया। प्रमुख अमेरिकी संग्रहालयों में महाभारत और गीता की अमूल्य कलाकृतियाँ "
            "सुरक्षित हैं: न्यूयॉर्क के मेट्रोपॉलिटन म्यूज़ियम ऑफ़ आर्ट में 1616–17 के मुगल रज़्मनामा चित्र ('अर्जुन और राजा ताम्रध्वज का युद्ध' "
            "एवं 'भीम द्वारा दुर्योधन की पराजय') तथा बाली की भीम मूर्ति; मिडिलबरी कॉलेज में कश्मीर/पंजाब की सचित्र विश्वरूप गीता "
            "पांडुलिपि; और सैन फ्रांसिस्को के एशियन आर्ट म्यूज़ियम में बाली का कामासन कुरुक्षेत्र युद्ध-पट सुरक्षित है।"
        ),
        "evidence": [
            "Chicago, 11 Sept 1893: Swami Vivekananda quotes Bhagavad Gita 4.11 at the World's Parliament of Religions.",
            "Metropolitan Museum of Art, NY: 1616–17 Razmnama folios (#55.121.30, #55.121.32) & Balinese Bhima kris stand (#36.25.1276).",
            "Middlebury College (#2018.039) & Asian Art Museum SF (#2004.96): Kashmiri Vishvarupa Gita MS & Balinese Kamasan cloth."
        ],
        "evidence_hi": [
            "शिकागो (11 सितंबर 1893): विश्व धर्म संसद में स्वामी विवेकानंद द्वारा भगवद्गीता का उद्धरण।",
            "मेट्रोपॉलिटन म्यूज़ियम, न्यूयॉर्क: 1616–17 के मुगल रज़्मनामा लघुचित्र और बाली की भीम मूर्ति।",
            "मिडिलबरी कॉलेज एवं एशियन आर्ट म्यूज़ियम: विश्वरूप दर्शन पांडुलिपि तथा बाली का कामासन युद्ध चित्र।"
        ],
        "visuals": [
            ("Swami Vivekananda in Chicago (September 1893)", "Wikimedia Commons"),
            ("Razmnama Folios at The Metropolitan Museum of Art", "Met Museum Open Access"),
            ("Kamasan Mahabharata Battle Cloth (2004.96)", "Asian Art Museum San Francisco")
        ],
        "search": "Swami Vivekananda Chicago 1893 Gita Met Museum Razmnama 55.121.30",
    },

    "CAN": {
        "name": "Canada",
        "name_hi": "कनाडा",
        "official": "Canada",
        "flag": "🇨🇦",
        "period": "c. 1960 – Present",
        "period_hi": "लगभग 1960 – वर्तमान",
        "category": "Museum collections",
        "category_hi": "अभिलेखीय संरक्षण",
        "theme": "Angkor Wat Kurukshetra Relief Rubbing at Royal Ontario Museum",
        "theme_hi": "रॉयल ओंटारियो म्यूज़ियम, टोरंटो में अंगकोर वाट कुरुक्षेत्र शिल्प की छाप",
        "en": (
            "The Royal Ontario Museum in Toronto preserves a historic c. 1960 paper rubbing (object #961.114.6, 56 × 116.5 cm) "
            "recording a section of the 12th-century Battle of Kurukshetra relief from Angkor Wat's south-west gallery, "
            "capturing Arjuna and his charioteer Krishna before surface rubbings were discontinued to protect the carvings."
        ),
        "hi": (
            "टोरंटो के रॉयल ओंटारियो म्यूज़ियम में लगभग 1960 की एक ऐतिहासिक कागज़ी छाप (object #961.114.6, आकार 56 × 116.5 सेमी) "
            "सुरक्षित है, जिसमें अंगकोर वाट की दक्षिणी-पश्चिमी दीवार पर उकेरे गए 12वीं शताब्दी के कुरुक्षेत्र युद्ध दृश्य और "
            "श्रीकृष्ण-अर्जुन के शिल्प को दर्ज किया गया है।"
        ),
        "evidence": [
            "Royal Ontario Museum, Toronto (#961.114.6): c. 1960 paper rubbing of Angkor Wat's 12th-century Kurukshetra relief."
        ],
        "evidence_hi": [
            "रॉयल ओंटारियो म्यूज़ियम, टोरंटो (#961.114.6): अंगकोर वाट के कुरुक्षेत्र युद्ध शिल्प की 1960 की ऐतिहासिक छाप।"
        ],
        "visuals": [
            ("Angkor Wat Kurukshetra Relief Rubbing (#961.114.6)", "Royal Ontario Museum Collection")
        ],
        "search": "Royal Ontario Museum 961.114.6 Angkor Wat Kurukshetra rubbing",
    },

    "AUS": {
        "name": "Australia",
        "name_hi": "ऑस्ट्रेलिया",
        "official": "Commonwealth of Australia",
        "flag": "🇦🇺",
        "period": "1930s – Present",
        "period_hi": "1930 का दशक – वर्तमान",
        "category": "Museum collections",
        "category_hi": "संग्रहालय कला संग्रह",
        "theme": "Death of Abhimanyu (Sydney) & Arjuna Wayang Puppet (Melbourne)",
        "theme_hi": "सिडनी में अभिमन्यु वध चित्र और मेलबर्न में अर्जुन वायंग कठपुतली",
        "en": (
            "The Australian Museum in Sydney houses 'The Death of Abhimanyu' (accession E74174), a 1930s Balinese temple "
            "painting by artist Pan Seken depicting Arjuna's son Abhimanyu surrounded by Kaurava warriors inside the "
            "Chakravyuha formation. In Melbourne, the National Gallery of Victoria holds an intricately painted Javanese "
            "parchment-and-horn Arjuna Wayang Kulit puppet (acquired in 2021)."
        ),
        "hi": (
            "सिडनी के ऑस्ट्रेलियन म्यूज़ियम में कलाकार पान सेकेन द्वारा 1930 के दशक में बनाया गया बालिनी मंदिर चित्र "
            "'अभिमन्यु की मृत्यु' (E74174) सुरक्षित है, जिसमें चक्रव्यूह के भीतर कौरव योद्धाओं से घिरे अभिमन्यु को दर्शाया गया है। "
            "मेलबर्न की नेशनल गैलरी ऑफ़ विक्टोरिया में जावा की पारंपरिक अर्जुन वायंग कुलित कठपुतली प्रदर्शित है।"
        ),
        "evidence": [
            "Australian Museum, Sydney (E74174): 1930s Balinese painting 'The Death of Abhimanyu' by Pan Seken.",
            "National Gallery of Victoria, Melbourne (2021): Javanese Wayang Kulit Arjuna puppet in parchment, horn, and gold paint."
        ],
        "evidence_hi": [
            "ऑस्ट्रेलियन म्यूज़ियम, सिडनी (E74174): पान सेकेन का 1930 का बालिनी चित्र 'अभिमन्यु की मृत्यु' (चक्रव्यूह प्रसंग)।",
            "नेशनल गैलरी ऑफ़ विक्टोरिया, मेलबर्न: जावा की पारंपरिक अर्जुन वायंग कुलित कठपुतली।"
        ],
        "visuals": [
            ("The Death of Abhimanyu by Pan Seken (E74174)", "Australian Museum Sydney"),
            ("Arjuna Javanese Wayang Kulit Puppet", "National Gallery of Victoria")
        ],
        "search": "Australian Museum E74174 Pan Seken Death of Abhimanyu NGV Arjuna wayang",
    },

    "ITA": {
        "name": "Italy",
        "name_hi": "इटली",
        "official": "Italian Republic",
        "flag": "🇮🇹",
        "period": "1980s – Present",
        "period_hi": "1980 का दशक – वर्तमान",
        "category": "Comparative philosophy",
        "category_hi": "पवित्र कला एवं चित्रकला",
        "theme": "Giampaolo Tomassetti's Mahabharata Canvases near Florence",
        "theme_hi": "फ़्लोरेंस के पास जियाम्पाओलो तोमासेती की महाभारत तैलचित्र श्रृंखला",
        "en": (
            "At the Museum of Sacred Art (MOSA) at Villa Vrindavana in the hills near Florence, Italian artist Giampaolo "
            "Tomassetti (born in Terni in 1955; known as Jnananjana Dasa) permanently exhibits over twenty monumental oil "
            "paintings on the Mahabharata—including Krishna and Arjuna on the golden chariot and the cosmic Vishvarupa "
            "revealed in Chapter 11 of the Bhagavad Gita."
        ),
        "hi": (
            "फ़्लोरेंस के निकट की पहाड़ियों में स्थित विला वृंदावन के म्यूज़ियम ऑफ़ सैक्रेड आर्ट (MOSA) में इतालवी चित्रकार "
            "जियाम्पाओलो तोमासेती (जन्म 1955, तेर्नी) द्वारा लगभग एक दशक के अध्ययन के बाद निर्मित बीस से अधिक विशाल "
            "तैलचित्र स्थायी रूप से प्रदर्शित हैं, जिनमें स्वर्ण रथ पर श्रीकृष्ण-अर्जुन और गीता के 11वें अध्याय का विश्वरूप दर्शन शामिल है।"
        ),
        "evidence": [
            "Museum of Sacred Art (MOSA), Villa Vrindavana, Florence: Permanent gallery of 22+ large-scale Mahabharata oil paintings."
        ],
        "evidence_hi": [
            "म्यूज़ियम ऑफ़ सैक्रेड आर्ट, विला वृंदावन (फ़्लोरेंस): जियाम्पाओलो तोमासेती के 22+ विशाल महाभारत तैलचित्र।"
        ],
        "visuals": [
            ("Giampaolo Tomassetti Mahabharata Gallery", "Villa Vrindavana / MOSA Florence")
        ],
        "search": "Giampaolo Tomassetti Mahabharata paintings Villa Vrindavana Florence",
    },

    "THA": {
        "name": "Thailand",
        "name_hi": "थाईलैंड",
        "official": "Kingdom of Thailand",
        "flag": "🇹🇭",
        "period": "19th – 20th Century",
        "period_hi": "19वीं – 20वीं शताब्दी",
        "category": "Epic influence",
        "category_hi": "शाही थाई साहित्य",
        "theme": "King Vajiravudh (Rama VI) & Thai Mahabharata Adaptations",
        "theme_hi": "राजा वजिरावुध (राम षष्ठ) और थाई साहित्य में महाभारत",
        "en": (
            "Alongside Thailand's national epic Ramakien, King Vajiravudh (Rama VI, r. 1910–1925), a noted poet and "
            "playwright, adapted two major Mahabharata episodes into Thai classical literature: 'Phra Nala Khamluang' "
            "(Nala and Damayanti, published in Bangkok in 1915–16) and the play 'Savitri'. Later Thai scholar Karuna "
            "Kusalasaya produced a condensed Thai Mahabharata and a Thai rendering of the Bhagavad Gita."
        ),
        "hi": (
            "थाईलैंड के राष्ट्रीय महाकाव्य रामकियेन के साथ-साथ कवि और नाटककार राजा वजिरावुध (राम षष्ठ, शासनकाल 1910–1925) "
            "ने महाभारत के दो प्रमुख आख्यानों को थाई साहित्य में रूपांतरित किया: नल-दमयंती की कथा ('फ्र नल ख़मलुआंग', बैंकॉक, "
            "1915–16) और नाटक 'सावित्री'। बाद में विद्वान करुणा कुसलासय ने संपूर्ण महाभारत का संक्षिप्त थाई पुनर्कथन और "
            "भगवद्गीता का थाई अनुवाद प्रस्तुत किया।"
        ),
        "evidence": [
            "King Vajiravudh / Rama VI (1915–16): Composed 'Phra Nala Khamluang' and the drama 'Savitri' in Bangkok.",
            "Karuna Kusalasaya & Prince Paramanujit: Later Thai Mahabharata retellings and Bhagavad Gita translation."
        ],
        "evidence_hi": [
            "राजा वजिरावुध / राम षष्ठ (1915–16): बैंकॉक में 'फ्र नल ख़मलुआंग' और 'सावित्री' नाटक की रचना।",
            "करुणा कुसलासय: थाई भाषा में महाभारत का संक्षिप्त संस्करण और भगवद्गीता का अनुवाद।"
        ],
        "visuals": [
            ("King Vajiravudh (Rama VI) Literary Works", "National Library of Thailand / Wikimedia")
        ],
        "search": "King Vajiravudh Phra Nala Khamluang Savitri Mahabharata Thailand",
    },

    "RUS": {
        "name": "Russia",
        "name_hi": "रूस",
        "official": "Russian Federation",
        "flag": "🇷🇺",
        "period": "1788 – 2017",
        "period_hi": "1788 – 2017",
        "category": "Translation and philosophy",
        "category_hi": "संपूर्ण 18-पर्व अकादमिक अनुवाद",
        "theme": "Novikov's 1788 Moscow Gita & Complete 18-Parva Academy Mahabharata",
        "theme_hi": "नोविकोव का 1788 मॉस्को गीता संस्करण एवं संपूर्ण 18-पर्व रूसी महाभारत",
        "en": (
            "In 1788, N. Novikov's Moscow University Press published the first Russian Bhagavad Gita ('Bagvat-Geta, or "
            "Conversations of Krishna with Arjuna'), translated by A.A. Petrov from Charles Wilkins' English edition. "
            "Between 1950 and 2017, the Soviet/Russian Academy of Sciences (initiated under V.I. Kalyanov) completed a "
            "monumental scholarly Russian translation of all 18 parvas directly from Sanskrit, alongside B.L. Smirnov's "
            "philosophical Gita translation (1960; revised Moscow 2007)."
        ),
        "hi": (
            "1788 में मॉस्को विश्वविद्यालय प्रेस (एन. नोविकोव) से ए.ए. पेत्रोव द्वारा अनूदित पहली रूसी भगवद्गीता ('बगुअत-गेता, "
            "या कृष्ण और अर्जुन की बातचीत') प्रकाशित हुई। 1950 से 2017 के बीच रूसी विज्ञान अकादमी (वी.आई. कल्यानोव के संपादन "
            "में आरंभ) ने मूल संस्कृत से महाभारत के सभी 18 पर्वों का संपूर्ण विद्वत्तापूर्ण रूसी अनुवाद पूरा किया, साथ ही बी.एल. "
            "स्मिर्नोव ने गीता का दार्शनिक अनुवाद एवं टीका प्रस्तुत की।"
        ),
        "evidence": [
            "Moscow University Press (1788): First Russian Gita translated by A.A. Petrov and printed by N. Novikov.",
            "Russian Academy of Sciences (1950–2017): Complete 18-parva academic Russian translation directly from Sanskrit."
        ],
        "evidence_hi": [
            "मॉस्को विश्वविद्यालय प्रेस (1788): ए.ए. पेत्रोव द्वारा अनूदित और एन. नोविकोव द्वारा मुद्रित पहली रूसी गीता।",
            "रूसी विज्ञान अकादमी (1950–2017): मूल संस्कृत से महाभारत के सभी 18 पर्वों का संपूर्ण अकादमिक अनुवाद।"
        ],
        "visuals": [
            ("Title Page of Bagvat-Geta (Moscow, 1788)", "Wikimedia Commons")
        ],
        "search": "Bagvat-Geta Moscow 1788 Novikov Petrov Russian Academy Mahabharata Kalyanov",
    },

    "JPN": {
        "name": "Japan",
        "name_hi": "जापान",
        "official": "Japan",
        "flag": "🇯🇵",
        "period": "1950 – Present",
        "period_hi": "1950 – वर्तमान",
        "category": "Comparative philosophy",
        "category_hi": "काबुकी रंगमंच एवं अनुवाद",
        "theme": "Mahabharata Senki at Kabukiza Theatre & Japanese Gita Editions",
        "theme_hi": "काबुकीज़ा थिएटर में 'महाभारत सेंकी' और जापानी गीता अनुवाद",
        "en": (
            "In October 2017, Tokyo's historic Kabukiza Theatre staged 'Gokuzuke Indo-den: Mahabharata Senki' (The War "
            "Chronicles of the Mahabharata), produced by Shochiku and directed by Satoshi Miyagi with Onoe Kikugoro and "
            "Onoe Kikunosuke, marking the 60th anniversary of the 1957 Japan–India cultural agreement. Scholarly Japanese "
            "translations of the Bhagavad Gita include Naoshiro Tsuji (1950) and Katsuhiko Uemura (Iwanami Bunko, 1992)."
        ),
        "hi": (
            "अक्टूबर 2017 में टोक्यो के ऐतिहासिक काबुकीज़ा थिएटर में भारत-जापान सांस्कृतिक समझौते (1957) की 60वीं वर्षगाँठ पर "
            "सातोशी मियागी के निर्देशन और ओनोए किकुगोरो व ओनोए किकुनोसुके के अभिनय में काबुकी नाटक 'गोकुजुके इंदो-देन: महाभारत "
            "सेंकी' का मंचन हुआ। जापानी भाषा में नाओशिरो त्सुजी (1950) और कात्सुहिको उएमुरा (1992) ने भगवद्गीता के प्रमुख अनुवाद किए।"
        ),
        "evidence": [
            "Kabukiza Theatre, Tokyo (Oct 2017): Full-scale Kabuki production 'Mahabharata Senki' directed by Satoshi Miyagi.",
            "Japanese Gita Translations: Naoshiro Tsuji (1950) and Katsuhiko Uemura (Iwanami Bunko, 1992)."
        ],
        "evidence_hi": [
            "काबुकीज़ा थिएटर, टोक्यो (अक्टूबर 2017): सातोशी मियागी निर्देशित काबुकी नाटक 'महाभारत सेंकी'।",
            "जापानी गीता अनुवाद: नाओशिरो त्सुजी (1950) और कात्सुहिको उएमुरा (1992) के विद्वत्तापूर्ण अनुवाद।"
        ],
        "visuals": [
            ("Kabukiza Theatre, Ginza, Tokyo", "Wikimedia Commons")
        ],
        "search": "Mahabharata Senki Kabukiza Tokyo 2017 Satoshi Miyagi Naoshiro Tsuji Gita",
    },

    "CHN": {
        "name": "China",
        "name_hi": "चीन",
        "official": "People's Republic of China",
        "flag": "🇨🇳",
        "period": "1941 – 2006",
        "period_hi": "1941 – 2006",
        "category": "Comparative literature",
        "category_hi": "संपूर्ण 6-खंडीय चीनी एवं तिब्बती संस्करण",
        "theme": "Complete Chinese Mahabharata (CASS, 2005) & Gedun Chophel's Tibetan Gita",
        "theme_hi": "संपूर्ण छह-खंडीय चीनी महाभारत (2005) और तिब्बती गीता अनुवाद",
        "en": (
            "Following a 17-year translation project initiated in the late 1980s by Sanskritist Jin Kemu and completed by "
            "Huang Baosheng, Zhao Guohua, and Xi Bizhuang at the Chinese Academy of Social Sciences, the first complete "
            "six-volume Chinese Mahabharata was published in December 2005 (presented in Beijing in April 2006). Earlier, "
            "in 1941, renowned Tibetan writer Gedun Chophel published a Tibetan translation of Bhagavad Gita Chapter XII."
        ),
        "hi": (
            "संस्कृत विद्वान जिन केमू के नेतृत्व में 1980 के दशक के अंत में शुरू हुई 17 वर्षों की परियोजना के बाद दिसंबर 2005 में "
            "चीनी सामाजिक विज्ञान अकादमी (हुआंग बाओशेंग, झाओ गुओहुआ, शी बीझुआंग) ने छह खंडों में पहला संपूर्ण चीनी महाभारत "
            "प्रकाशित किया। इससे पूर्व 1941 में प्रसिद्ध तिब्बती लेखक गेदुन छोफेल ने भगवद्गीता के 12वें अध्याय का तिब्बती अनुवाद "
            "प्रकाशित किया था।"
        ),
        "evidence": [
            "Chinese Academy of Social Sciences (Dec 2005): First complete 6-volume Chinese Mahabharata translated from Sanskrit.",
            "Gedun Chophel (1941): Pioneering Tibetan translation of Bhagavad Gita Chapter XII (Bhakti-yoga)."
        ],
        "evidence_hi": [
            "चीनी सामाजिक विज्ञान अकादमी (दिसंबर 2005): मूल संस्कृत से 6 खंडों में पहला संपूर्ण चीनी महाभारत।",
            "गेदुन छोफेल (1941): भगवद्गीता के 12वें अध्याय का ऐतिहासिक तिब्बती अनुवाद।"
        ],
        "visuals": [
            ("Gedun Chophel & Tibetan Translation Archive", "Wikimedia Commons")
        ],
        "search": "Chinese Mahabharata 2005 Huang Baosheng Jin Kemu Gedun Chophel Tibetan Gita",
    },

    "SGP": {
        "name": "Singapore",
        "name_hi": "सिंगापुर",
        "official": "Republic of Singapore",
        "flag": "🇸🇬",
        "period": "1840 – Present",
        "period_hi": "1840 – वर्तमान",
        "category": "Diaspora and performance",
        "category_hi": "अमूर्त सांस्कृतिक विरासत",
        "theme": "Theemithi: Living Mahabharata Fire-Walking Festival",
        "theme_hi": "थीमिति: सिंगापुर का जीवंत महाभारत अग्नि-प्रवेश उत्सव",
        "en": (
            "Celebrated annually since 1840 at Singapore's oldest Hindu temple, Sri Mariamman Temple on South Bridge Road, "
            "Theemithi honors Draupadi from the Mahabharata. Inscribed on Singapore's Intangible Cultural Heritage register, "
            "it comprises a two-and-a-half-month cycle of Mahabharata ritual re-enactments culminating in the sacred fire-walk "
            "every October or November."
        ),
        "hi": (
            "1840 से सिंगापुर के सबसे प्राचीन हिंदू मंदिर—साउथ ब्रिज रोड स्थित श्री मारियम्मन मंदिर—में प्रतिवर्ष महाभारत की "
            "नायिका द्रौपदी के सम्मान में 'थीमिति' (अग्नि-प्रवेश उत्सव) मनाया जाता है। सिंगापुर की अमूर्त सांस्कृतिक विरासत में "
            "दर्ज यह लगभग ढाई महीने की अनुष्ठान-श्रृंखला है, जिसमें महाभारत के प्रसंगों का मंचन होता है और समापन अक्टूबर-नवंबर "
            "में पवित्र अग्नि-प्रवेश के साथ होता है।"
        ),
        "evidence": [
            "Sri Mariamman Temple, Singapore (Since 1840): Over 180 years of continuous Draupadi & Mahabharata rituals.",
            "Singapore Intangible Cultural Heritage: Two-and-a-half-month cycle of Mahabharata re-enactments and fire-walking."
        ],
        "evidence_hi": [
            "श्री मारियम्मन मंदिर, सिंगापुर (1840 से): 180 से अधिक वर्षों से निरंतर द्रौपदी और महाभारत अनुष्ठान।",
            "सिंगापुर अमूर्त सांस्कृतिक विरासत: ढाई महीने तक चलने वाला महाभारत मंचन और अग्नि-प्रवेश उत्सव।"
        ],
        "visuals": [
            ("Sri Mariamman Temple Gopuram, Singapore", "Wikimedia Commons")
        ],
        "search": "Theemithi Sri Mariamman Temple Singapore Draupadi Mahabharata",
    },

    "POL": {
        "name": "Poland",
        "name_hi": "पोलैंड",
        "official": "Republic of Poland",
        "flag": "🇵🇱",
        "period": "1902 – Present",
        "period_hi": "1902 – वर्तमान",
        "category": "Indology",
        "category_hi": "साहित्यिक एवं संस्कृत अनुवाद",
        "theme": "Polish Translations from Julian Święcicki to Wanda Dynowska",
        "theme_hi": "पोलिश भाषा में भगवद्गीता के अनुवाद (1902 से अब तक)",
        "en": (
            "Polish editions of the Bhagavad Gita began in 1902 with Julian Święcicki's translation of cantos 1–3 and "
            "Stanisław Michalski-Wieński's 1910 Warsaw edition. Wanda Dynowska's influential translation 'Bhagawad Gita: "
            "Pieśń Pana' (1947, reprinted 1956–57 and 1972) was followed by direct Sanskrit-to-Polish scholarly translations "
            "by Joanna Sachse (Wrocław, 1988), Marta Kudelska (Kraków, 1995), and Anna Rucińska (2002)."
        ),
        "hi": (
            "पोलिश भाषा में भगवद्गीता का प्रकाशन 1902 में यूलियन स्वीएत्सिकी और 1910 में स्तानिस्वाव मिखाल्स्की-विएन्स्की के "
            "संस्करणों से आरंभ हुआ। वांदा दिनोव्स्का के प्रसिद्ध अनुवाद 'भगवद्गीता: पिएश्न पाना' (1947) के बाद इंडोलॉजिस्ट "
            "योआना साक्से (व्रोकला, 1988), मार्ता कुदेल्स्का (क्राकोव, 1995) और आन्ना रुचिंस्का (2002) ने सीधे संस्कृत से "
            "पोलिश अनुवाद प्रकाशित किए।"
        ),
        "evidence": [
            "Wanda Dynowska (1947): Landmark Polish translation 'Bhagawad Gita: Pieśń Pana' (Biblioteka Polsko-Indyjska).",
            "Direct Sanskrit Indology: Scholarly translations by Joanna Sachse (1988) and Marta Kudelska (1995)."
        ],
        "evidence_hi": [
            "वांदा दिनोव्स्का (1947): प्रसिद्ध पोलिश अनुवाद 'भगवद्गीता: पिएश्न पाना'।",
            "सीधे संस्कृत से अनुवाद: योआना साक्से (1988) और मार्ता कुदेल्स्का (1995) के विद्वत्तापूर्ण संस्करण।"
        ],
        "visuals": [
            ("Wanda Dynowska Polish Gita Edition (1957)", "Biblioteka Polsko-Indyjska Archive")
        ],
        "search": "Wanda Dynowska Bhagawad Gita Piesn Pana Joanna Sachse Marta Kudelska",
    },

    "CZE": {
        "name": "Czechia",
        "name_hi": "चेक गणराज्य",
        "official": "Czech Republic",
        "flag": "🇨🇿",
        "period": "1976 – Present",
        "period_hi": "1976 – वर्तमान",
        "category": "Indology",
        "category_hi": "संस्कृत से सीधा अनुवाद",
        "theme": "Filipský & Vacek's Direct Sanskrit Czech Bhagavadgita (1976)",
        "theme_hi": "फ़िलिप्स्की और वात्सेक द्वारा संस्कृत से सीधा चेक गीता अनुवाद (1976)",
        "en": (
            "In 1976, Prague publisher Odeon released a 206-page Czech translation of the Bhagavadgita translated directly "
            "from the original Sanskrit by Czech Indologists Jan Filipský and Jaroslav Vacek, catalogued across Czech and "
            "Slovak national libraries."
        ),
        "hi": (
            "1976 में प्राग के प्रकाशक ओदेओन ने चेक इंडोलॉजिस्ट यान फ़िलिप्स्की और यारोस्लाव वात्सेक द्वारा मूल संस्कृत से "
            "सीधे अनूदित 206 पृष्ठों की चेक 'भगवद्गीता' प्रकाशित की, जो चेक और स्लोवाक राष्ट्रीय पुस्तकालयों में प्रथम संस्करण "
            "के रूप में दर्ज है।"
        ),
        "evidence": [
            "Odeon, Prague (1976): 206-page Czech translation directly from Sanskrit by Jan Filipský and Jaroslav Vacek."
        ],
        "evidence_hi": [
            "ओदेओन, प्राग (1976): यान फ़िलिप्स्की और यारोस्लाव वात्सेक द्वारा मूल संस्कृत से अनूदित 206 पृष्ठों का चेक संस्करण।"
        ],
        "visuals": [
            ("Bhagavadgíta (Odeon, Prague, 1976)", "National Library of the Czech Republic")
        ],
        "search": "Jan Filipsky Jaroslav Vacek Bhagavadgita Odeon Prague 1976",
    },

    "FIN": {
        "name": "Finland",
        "name_hi": "फ़िनलैंड",
        "official": "Republic of Finland",
        "flag": "🇫🇮",
        "period": "1910 – Present",
        "period_hi": "1910 – वर्तमान",
        "category": "Comparative religion",
        "category_hi": "नॉर्डिक साहित्यिक विरासत",
        "theme": "Nino Runeberg's 'Bhagavad-Gita: Herrens Sång' (Helsinki, 1910)",
        "theme_hi": "हेलसिंकी से प्रकाशित नीनो रूनेबर्ग की 'हेरेन्स सांग' (1910)",
        "en": (
            "In 1910, Helsinki publisher G.W. Edlund published 'Bhagavad-Gita: Herrens Sång' (Bhagavad Gita: The Song of "
            "the Lord), translated into Swedish (one of Finland's two national languages) by Nino Runeberg—now preserved "
            "digitally by Project Runeberg and Project Gutenberg (eBook #48854)."
        ),
        "hi": (
            "1910 में हेलसिंकी (हेलसिंगफ़ोर्स) के प्रकाशक जी.डब्ल्यू. एडलुंड ने फ़िनलैंड की दो राष्ट्रीय भाषाओं में से एक स्वीडिश "
            "में नीनो रूनेबर्ग द्वारा अनूदित 'भगवद्गीता: हेरेन्स सांग' (प्रभु का गीत) प्रकाशित की, जिसे प्रोजेक्ट रूनेबर्ग और "
            "प्रोजेक्ट गुटेनबर्ग (ई-बुक #48854) द्वारा डिजिटल रूप में संरक्षित किया गया है।"
        ),
        "evidence": [
            "G.W. Edlund, Helsingfors / Helsinki (1910): 'Bhagavad-Gita: Herrens Sång' translated by Nino Runeberg (Gutenberg #48854)."
        ],
        "evidence_hi": [
            "जी.डब्ल्यू. एडलुंड, हेलसिंकी (1910): नीनो रूनेबर्ग द्वारा अनूदित 'भगवद्गीता: हेरेन्स सांग'।"
        ],
        "visuals": [
            ("Bhagavad-Gita: Herrens Sång (Helsingfors, 1910)", "Project Runeberg / Gutenberg #48854")
        ],
        "search": "Nino Runeberg Bhagavad-Gita Herrens Sang Helsingfors 1910",
    },

    "LKA": {
        "name": "Sri Lanka",
        "name_hi": "श्रीलंका",
        "official": "Democratic Socialist Republic of Sri Lanka",
        "flag": "🇱🇰",
        "period": "17th Century – Present",
        "period_hi": "17वीं शताब्दी – वर्तमान",
        "category": "Shared South Asian traditions",
        "category_hi": "सिंहली साहित्य, तमिल गीता एवं मंदिर परंपरा",
        "theme": "Maha Padarang Jataka, Ramanathan's Tamil Gita & Udappu Festival",
        "theme_hi": "महा पदरंग जातक, सर रामनाथन की तमिल गीता और उदप्पु उत्सव",
        "en": (
            "In 17th-century Sri Lanka, a Buddhist monk from Kobbekaduwa (Kandy district) composed the 1,514-stanza Sinhala "
            "'Maha Padarang Jataka' from a Tamil source, retelling the Mahabharata as a Buddhist Jataka tale. In 1914, "
            "Sir Ponnambalam Ramanathan published a landmark 532-page Tamil Bhagavad Gita translation and commentary "
            "(reprinted in 2017), while annual Draupadi fire-walking festivals continue at Udappu north of Colombo."
        ),
        "hi": (
            "17वीं शताब्दी में कैंडी ज़िले के कोब्बेकडुवा के एक बौद्ध भिक्षु ने तमिल स्रोत से 1,514 पद्यों की सिंहली रचना "
            "'महा पदरंग जातक' की रचना की, जिसमें महाभारत को जातक कथा के रूप में प्रस्तुत किया गया है। 1914 में सीलोन के "
            "सर पोन्नम्बलम रामनाथन ने तमिल भगवद्गीता का अनुवाद एवं भाष्य प्रकाशित किया (2017 में पुनः मुद्रित), और कोलंबो के "
            "उत्तर में उदप्पु में प्रतिवर्ष द्रौपदी अग्नि-प्रवेश उत्सव मनाया जाता है।"
        ),
        "evidence": [
            "Maha Padarang Jataka (17th c.): 1,514-stanza Sinhala Buddhist retelling of the Mahabharata from Kandy.",
            "Sir Ponnambalam Ramanathan (1914): Classic 532-page Tamil Bhagavad Gita translation and commentary.",
            "Udappu Draupadi Festival: Living annual fire-walking tradition honoring Draupadi."
        ],
        "evidence_hi": [
            "महा पदरंग जातक (17वीं शताब्दी): कैंडी में रचित महाभारत का 1,514 पद्यों का सिंहली बौद्ध रूपांतरण।",
            "सर पोन्नम्बलम रामनाथन (1914): तमिल भाषा में भगवद्गीता का प्रसिद्ध अनुवाद एवं टीका।",
            "उदप्पु द्रौपदी उत्सव: श्रीलंका में द्रौपदी उपासना और अग्नि-प्रवेश की जीवंत परंपरा।"
        ],
        "visuals": [
            ("Sir Ponnambalam Ramanathan Tamil Gita Edition", "Wikimedia Commons")
        ],
        "search": "Maha Padarang Jataka Sir Ponnambalam Ramanathan Tamil Bhagavad Gita Udappu",
    },

    "BRA": {
        "name": "Brazil",
        "name_hi": "ब्राज़ील",
        "official": "Federative Republic of Brazil",
        "flag": "🇧🇷",
        "period": "1924 – 1976",
        "period_hi": "1924 – 1976",
        "category": "Translation and diaspora",
        "category_hi": "पुर्तगाली संस्करण एवं दर्शन",
        "theme": "Huberto Rohden's 'A Sublime Canção' & Brazilian Gita Editions",
        "theme_hi": "ब्राज़ील में पुर्तगाली भगवद्गीता संस्करण (1924–1976)",
        "en": (
            "Portuguese translations of the Bhagavad Gita in Brazil span esoteric, philosophical, and devotional movements: "
            "beginning with the first Brazilian Portuguese edition in 1924, followed by Brazilian philosopher Huberto Rohden's "
            "influential 1963 translation 'Bhagavad Gita: A Sublime Canção' (Livraria Freitas Bastos), and the 1976 Portuguese "
            "'Bhagavad-gita As It Is' issued in a 20,000-copy printing."
        ),
        "hi": (
            "ब्राज़ील में पुर्तगाली भाषा में भगवद्गीता के प्रकाशन ने गूढ़वादी, दार्शनिक और भक्ति परंपराओं को जोड़ा: 1924 में "
            "पहले पुर्तगाली अनुवाद के बाद ब्राज़ीलियाई दार्शनिक और लेखक उबेर्तो रोदेन ने 1963 में 'भगवद्गीता: अ सब्लाइम कान्साओ' "
            "प्रकाशित की, और 1976 में भक्तिवेदांत बुक ट्रस्ट ने 20,000 प्रतियों में पुर्तगाली संस्करण जारी किया।"
        ),
        "evidence": [
            "Brazilian Portuguese Editions (1924, 1963, 1976): Including philosopher Huberto Rohden's 'A Sublime Canção'."
        ],
        "evidence_hi": [
            "पुर्तगाली संस्करण (1924, 1963, 1976): दार्शनिक उबेर्तो रोदेन के अनुवाद 'अ सब्लाइम कान्साओ' सहित।"
        ],
        "visuals": [
            ("Bhagavad Gita Portuguese Edition (Huberto Rohden)", "Brazilian Literary Archive")
        ],
        "search": "Huberto Rohden Bhagavad Gita A Sublime Cancao Brazil Portuguese",
    },

    "MUS": {
        "name": "Mauritius",
        "name_hi": "मॉरीशस",
        "official": "Republic of Mauritius",
        "flag": "🇲🇺",
        "period": "1898 – 2024",
        "period_hi": "1898 – 2024",
        "category": "Diaspora heritage",
        "category_hi": "गीता महोत्सव एवं क्रियोल अनुवाद",
        "theme": "International Gita Mahotsav & 'Bhagavad Gita Kouma Li Ete' (2024)",
        "theme_hi": "अंतर्राष्ट्रीय गीता महोत्सव और मॉरीशस क्रियोल अनुवाद (2024)",
        "en": (
            "Building on a Hindu heritage stretching back to 1898 pilgrimages to Grand Bassin, Mauritius inaugurated ISKCON's "
            "Bhagavad Gita Centre at Bonne-Terre, Vacoas in 2015 and hosted the International Gita Jayanti Mahotsav and "
            "Rath Yatra in February 2019. On 19 April 2024, Rama Coceal launched 'Bhagavad Gita Kouma Li Ete', the first "
            "translation in Kreol Morisien (Mauritian Creole)."
        ),
        "hi": (
            "1898 में पवित्र सरोवर ग्रैंड बासिन की तीर्थयात्राओं से जुड़ी हिंदू विरासत को आगे बढ़ाते हुए मॉरीशस में 2015 में वाकोआ "
            "के बोन-तेर में भगवद्गीता केंद्र का उद्घाटन हुआ और फ़रवरी 2019 में अंतर्राष्ट्रीय गीता जयंती महोत्सव एवं रथ यात्रा "
            "आयोजित की गई। 19 अप्रैल 2024 को रामा कोसील द्वारा मॉरीशस की क्रियोल भाषा (कु रेओल मोरीसियेन) में अनूदित "
            "'भगवद्गीता कौमा ली एते' का ऐतिहासिक लोकार्पण हुआ।"
        ),
        "evidence": [
            "Bhagavad Gita Kouma Li Ete (19 April 2024): First Mauritian Creole translation, rendered by Rama Coceal.",
            "International Gita Jayanti Mahotsav (Feb 2019) & Vacoas Gita Centre (2015): State-supported cultural celebrations."
        ],
        "evidence_hi": [
            "भगवद्गीता कौमा ली एते (19 अप्रैल 2024): रामा कोसील द्वारा मॉरीशस क्रियोल भाषा में पहला अनुवाद।",
            "अंतर्राष्ट्रीय गीता जयंती महोत्सव (फ़रवरी 2019) एवं वाकोआ भगवद्गीता केंद्र (2015)।"
        ],
        "visuals": [
            ("Grand Bassin (Ganga Talao), Mauritius", "Wikimedia Commons")
        ],
        "search": "Bhagavad Gita Kouma Li Ete Rama Coceal Mauritius Gita Mahotsav 2019",
    },

    "MNG": {
        "name": "Mongolia",
        "name_hi": "मंगोलिया",
        "official": "Mongolia",
        "flag": "🇲🇳",
        "period": "20th – 21st Century",
        "period_hi": "20वीं – 21वीं शताब्दी",
        "category": "Comparative traditions",
        "category_hi": "मंगोलियाई महाकाव्य अनुवाद",
        "theme": "Professor J. Gendendaram's Mongolian Mahabharata",
        "theme_hi": "प्रोफ़ेसर जे. गेंदेन्दराम द्वारा मंगोलियाई भाषा में महाभारत अनुवाद",
        "en": (
            "Recorded by the Embassy of India in Ulaanbaatar and honored by the Prime Minister of India in December 2021, "
            "senior Mongolian scholar Professor J. Gendendaram translated the Mahabharata, Ramayana, works of Kalidasa, "
            "and ~40 classical Indian texts into Mongolian over four decades, alongside Mongolian-dubbed Mahabharata broadcasts."
        ),
        "hi": (
            "उलानबातर स्थित भारतीय दूतावास के अभिलेखों के अनुसार 93 वर्ष से अधिक आयु के वरिष्ठ मंगोलियाई विद्वान प्रोफ़ेसर जे. "
            "गेंदेन्दराम ने चार दशकों में महाभारत, रामायण, कालिदास की कृतियों और लगभग 40 प्राचीन भारतीय ग्रंथों का मंगोलियाई "
            "भाषा में अनुवाद किया, जिनका उल्लेख दिसंबर 2021 में भारत के प्रधानमंत्री ने भी किया। मंगोलियाई भाषा में डब किए गए "
            "महाभारत धारावाहिक का प्रसारण भी हुआ।"
        ),
        "evidence": [
            "Prof. J. Gendendaram (Ulaanbaatar): Translated the Mahabharata, Ramayana, and ~40 Indian classics into Mongolian."
        ],
        "evidence_hi": [
            "प्रोफ़ेसर जे. गेंदेन्दराम (उलानबातर): चार दशकों में महाभारत, रामायण और 40+ भारतीय ग्रंथों का मंगोलियाई अनुवाद।"
        ],
        "visuals": [
            ("Professor J. Gendendaram with Mongolian Epic Translations", "Embassy of India Ulaanbaatar")
        ],
        "search": "Professor Gendendaram Mongolian Mahabharata translation Ulaanbaatar",
    },

    "KOR": {
        "name": "South Korea",
        "name_hi": "दक्षिण कोरिया",
        "official": "Republic of Korea",
        "flag": "🇰🇷",
        "period": "Late 20th Century – Present",
        "period_hi": "20वीं शताब्दी का उत्तरार्ध – वर्तमान",
        "category": "Comparative literature",
        "category_hi": "दार्शनिक भाष्य एवं अध्ययन",
        "theme": "Ham Seok-heon's Korean Bhagavad Gita & Commentary",
        "theme_hi": "हाम सोक-हॉन की कोरियाई भगवद्गीता एवं टीका",
        "en": (
            "Korean thinker and philosopher Ham Seok-heon translated the Bhagavad Gita into Korean with his own extensive "
            "commentary, published by Hangilsa in the Hangil Great Books series as a 528-page volume that continues to be "
            "examined in Korean journals of Indian philosophy and comparative religion."
        ),
        "hi": (
            "प्रसिद्ध कोरियाई विचारक हाम सोक-हॉन ने भगवद्गीता का कोरियाई भाषा में अनुवाद अपनी विस्तृत टीका सहित किया। "
            "हांगिलसा प्रकाशन की 'हांगिल ग्रेट बुक्स' श्रृंखला में 528 पृष्ठों के खंड के रूप में प्रकाशित इस कृति पर दक्षिण कोरिया "
            "के भारतीय दर्शन शोध पत्रों में निरंतर अध्ययन हो रहा है।"
        ),
        "evidence": [
            "Ham Seok-heon (Hangilsa / Hangil Great Books): 528-page Korean translation and philosophical commentary on the Gita."
        ],
        "evidence_hi": [
            "हाम सोक-हॉन (हांगिल ग्रेट बुक्स): अपनी दार्शनिक टीका सहित 528 पृष्ठों की कोरियाई भगवद्गीता।"
        ],
        "visuals": [
            ("Ham Seok-heon Korean Bhagavad Gita (Hangilsa)", "Hangil Great Books Archive")
        ],
        "search": "Ham Seok-heon Korean Bhagavad Gita Hangilsa commentary",
    },

    "ISR": {
        "name": "Israel",
        "name_hi": "इज़राइल",
        "official": "State of Israel",
        "flag": "🇮🇱",
        "period": "2002 – Present",
        "period_hi": "2002 – वर्तमान",
        "category": "Comparative philosophy",
        "category_hi": "हिब्रू शास्त्रीय अनुवाद",
        "theme": "Itamar Theodor's Hebrew Bhagavad Gita (Jerusalem, 2002)",
        "theme_hi": "यरुशलम से प्रकाशित हिब्रू भगवद्गीता (2002)",
        "en": (
            "Supported by a national fund for bringing world classics into Hebrew, Carmel Publishers in Jerusalem published "
            "Itamar Theodor's direct Sanskrit-to-Hebrew translation of the Bhagavad Gita in 2002. Its cover features an "
            "800-year-old South Indian bronze Krishna playing the flute from the Wilfrid Israel Museum of Asian Art."
        ),
        "hi": (
            "विश्व के शास्त्रीय ग्रंथों को हिब्रू भाषा में लाने की सरकारी निधि के सहयोग से 2002 में यरुशलम के कार्मेल प्रकाशन ने "
            "इतामार थियोडोर द्वारा मूल संस्कृत से हिब्रू में अनूदित भगवद्गीता प्रकाशित की। इसके आवरण पर एशियाई कला के विल्फ़्रिड "
            "इज़राइल संग्रहालय की लगभग 800 वर्ष पुरानी दक्षिण भारतीय कांस्य कृष्ण प्रतिमा अंकित है।"
        ),
        "evidence": [
            "Carmel Publishers, Jerusalem (2002): Direct Sanskrit-to-Hebrew translation by Itamar Theodor.",
            "Wilfrid Israel Museum: Houses the 800-year-old South Indian bronze flute-playing Krishna featured on the edition."
        ],
        "evidence_hi": [
            "कार्मेल प्रकाशन, यरुशलम (2002): इतामार थियोडोर द्वारा मूल संस्कृत से हिब्रू में अनूदित भगवद्गीता।",
            "विल्फ़्रिड इज़राइल संग्रहालय: आवरण पर अंकित 800 वर्ष पुरानी दक्षिण भारतीय कांस्य कृष्ण मूर्ति का संग्रह।"
        ],
        "visuals": [
            ("Hebrew Bhagavad Gita (Itamar Theodor, Jerusalem, 2002)", "Carmel Publishers / Wilfrid Israel Museum")
        ],
        "search": "Itamar Theodor Hebrew Bhagavad Gita Carmel Publishers Jerusalem 2002",
    },

    "ZAF": {
        "name": "South Africa",
        "name_hi": "दक्षिण अफ़्रीका",
        "official": "Republic of South Africa",
        "flag": "🇿🇦",
        "period": "Early 20th Century – Present",
        "period_hi": "20वीं शताब्दी का आरंभ – वर्तमान",
        "category": "Diaspora and social thought",
        "category_hi": "महात्मा गांधी एवं टॉल्स्टॉय फ़ार्म",
        "theme": "Mahatma Gandhi's Daily Gita Readings at Tolstoy Farm",
        "theme_hi": "दक्षिण अफ़्रीका के टॉल्स्टॉय फ़ार्म में महात्मा गांधी का गीता पाठ",
        "en": (
            "During his years in Johannesburg and at Tolstoy Farm (c. 1910–1914), Mahatma Gandhi made the Bhagavad Gita "
            "central to daily interfaith communal readings alongside the Bible and the Quran—forming the ethical foundation "
            "for his later Gujarati rendering 'Anasaktiyoga' (published on 12 March 1930, the day of the Dandi March)."
        ),
        "hi": (
            "दक्षिण अफ़्रीका में जोहान्सबर्ग और टॉल्स्टॉय फ़ार्म में प्रवास के दौरान महात्मा गांधी ने भगवद्गीता को अपने समुदाय के "
            "साझा आध्यात्मिक जीवन का केंद्र बनाया। वहाँ वे प्रतिदिन बाइबिल और क़ुरान के साथ गीता के श्लोकों का पाठ करते थे, "
            "जिसने आगे चलकर 12 मार्च 1930 (दांडी यात्रा के दिन) प्रकाशित उनके गुजराती अनुवाद 'अनासक्तियोग' की नींव रखी।"
        ),
        "evidence": [
            "Tolstoy Farm, Johannesburg (c. 1912): Daily interfaith readings from the Bhagavad Gita led by Mahatma Gandhi.",
            "Anasaktiyoga (1930): Gandhi's Gujarati Gita commentary rooted in his South African years of practice."
        ],
        "evidence_hi": [
            "टॉल्स्टॉय फ़ार्म, जोहान्सबर्ग: महात्मा गांधी के नेतृत्व में प्रतिदिन सर्वधर्म प्रार्थना एवं गीता पाठ।",
            "अनासक्तियोग (1930): दक्षिण अफ़्रीका के अनुभवों पर आधारित गांधीजी का गुजराती गीता भाष्य।"
        ],
        "visuals": [
            ("Mahatma Gandhi & Residents at Tolstoy Farm (1912)", "Wikimedia Commons")
        ],
        "search": "Gandhi Tolstoy Farm Bhagavad Gita South Africa Anasaktiyoga",
    },

    "TTO": {
        "name": "Trinidad and Tobago",
        "name_hi": "त्रिनिदाद और टोबैगो",
        "official": "Republic of Trinidad and Tobago",
        "flag": "🇹🇹",
        "period": "1845 – Present",
        "period_hi": "1845 – वर्तमान",
        "category": "Diaspora heritage",
        "category_hi": "प्रवासी भारतीय विरासत एवं प्रकाशन",
        "theme": "Indentured Heritage, Gita Mahotsav & 'A Manual for Life' (2022)",
        "theme_hi": "त्रिनिदाद और टोबैगो में प्रवासी भारतीय परंपरा एवं स्थानीय गीता प्रकाशन",
        "en": (
            "Carried to Trinidad by 147,592 Indian indentured labourers between 1845 and 1917, the Bhagavad Gita remained "
            "a pillar of Indo-Caribbean spiritual life. In 2012 SWAHA International launched the International Gita Forum "
            "in Trinidad, and in June 2022 author Sandra Maharajh-Shah launched 'A Manual for Life: The New Millennium "
            "Bhagavad Gita', illustrated with photographs of Trinidad and Tobago's landscapes, flora, and fauna."
        ),
        "hi": (
            "1845 से 1917 के बीच चीनी बागानों में काम करने आए 1,47,592 भारतीय प्रवासियों के साथ भगवद्गीता त्रिनिदाद पहुँची। "
            "2012 में स्वाहा इंटरनेशनल ने त्रिनिदाद में इंटरनेशनल गीता फ़ोरम की शुरुआत की, और जून 2022 में लेखा एवं प्रकाशक "
            "संद्रा महाराज-शाह ने त्रिनिदाद और टोबैगो के प्राकृतिक दृश्यों से सुसज्जित 'ए मैनुअल फ़ॉर लाइफ़: द न्यू मिलेनियम "
            "भगवद्गीता' का प्रकाशन किया, साथ ही चार्लीविले में भव्य गीता महोत्सव आयोजित होते हैं।"
        ),
        "evidence": [
            "National Archives of Trinidad & Tobago (1845–1917): Preserved by 147,592 Indian indentured immigrants.",
            "A Manual for Life (June 2022): Locally illustrated Trinidadian Bhagavad Gita edition by Sandra Maharajh-Shah."
        ],
        "evidence_hi": [
            "राष्ट्रीय अभिलेखागार, त्रिनिदाद (1845–1917): 1,47,592 भारतीय प्रवासियों द्वारा संरक्षित गीता परंपरा।",
            "ए मैनुअल फ़ॉर लाइफ़ (जून 2022): संद्रा महाराज-शाह द्वारा स्थानीय चित्रों सहित प्रकाशित त्रिनिदादी संस्करण।"
        ],
        "visuals": [
            ("Hindu Temple Architecture in Trinidad and Tobago", "Wikimedia Commons")
        ],
        "search": "Trinidad and Tobago Bhagavad Gita Sandra Maharajh-Shah Manual for Life Gita Mahotsav",
    },

    "IRN": {
        "name": "Iran",
        "name_hi": "ईरान (फ़ारसी जगत)",
        "official": "Islamic Republic of Iran",
        "flag": "🇮🇷",
        "period": "1582 – 18th Century",
        "period_hi": "1582 – 18वीं शताब्दी",
        "category": "Persian translation history",
        "category_hi": "फ़ारसी रज़्मनामा परंपरा",
        "theme": "The Persian Razmnama ('Book of Wars') & Persian Gita MSS",
        "theme_hi": "फ़ारसी 'रज़्मनामा' (युद्ध की पुस्तक) और फ़ारसी गीता पांडुलिपियाँ",
        "en": (
            "The Mahabharata and Bhagavad Gita entered the Persian literary world through Emperor Akbar's Maktabkhana "
            "translation bureau (1582–1586), producing the Razmnama ('Book of Wars'), a complete Persian abridgement of "
            "all 18 parvas, alongside 18th-century Persian Bhagavad Gita manuscripts (such as British Library RSPA 76, "
            "34 folios attributed to Abu al-Fazl and presented to the Royal Society by Sir William Jones in 1792)."
        ),
        "hi": (
            "1582 से 1586 के बीच बादशाह अकबर के अनुवाद विभाग में महाभारत के सभी 18 पर्वों का फ़ारसी अनुवाद 'रज़्मनामा' "
            "(युद्ध की पुस्तक) तैयार किया गया, जिसने फ़ारसी भाषी जगत में इस महाकाव्य को पहुँचाया। ब्रिटिश लाइब्रेरी में "
            "18वीं शताब्दी की फ़ारसी भगवद्गीता पांडुलिपि (RSPA 76, अबुल फ़ज़ल से संबंधित, जिसे 1792 में सर विलियम जोन्स ने "
            "भेंट किया) तथा फ़ारसी महाभारत पांडुलिपि (Or 5746) सुरक्षित हैं।"
        ),
        "evidence": [
            "Razmnama (1582–1586): Complete 18-book Persian translation and illustrated tradition of the Mahabharata.",
            "British Library RSPA 76 & Or 5746: 18th-century Persian Bhagavad Gita and Mahabharata manuscripts."
        ],
        "evidence_hi": [
            "रज़्मनामा (1582–1586): महाभारत के अठारहों पर्वों का फ़ारसी अनुवाद एवं सचित्र परंपरा।",
            "ब्रिटिश लाइब्रेरी RSPA 76 एवं Or 5746: 18वीं शताब्दी की फ़ारसी भगवद्गीता और महाभारत पांडुलिपियाँ।"
        ],
        "visuals": [
            ("Razmnama Illustrated Folio (1598–1617)", "Met Museum / Free Library of Philadelphia")
        ],
        "search": "Razmnama Persian Mahabharata British Library RSPA 76 Bhagavad Gita",
    },

    "VNM": {
        "name": "Vietnam",
        "name_hi": "वियतनाम",
        "official": "Socialist Republic of Vietnam",
        "flag": "🇻🇳",
        "period": "4th – 15th Century CE",
        "period_hi": "4थी – 15वीं शताब्दी ईस्वी",
        "category": "Champa heritage",
        "category_hi": "चंपा राज्य के शिलालेख",
        "theme": "Mỹ Sơn Steles & Mahabharata Scholarship in Ancient Champa",
        "theme_hi": "चंपा राज्य के शिलालेख और वियतनाम में महाभारत परंपरा",
        "en": (
            "In central Vietnam, the ancient Hindu kingdom of Champa (4th–15th centuries CE) left Sanskrit and Old Cham "
            "stone inscriptions at Mỹ Sơn and across the region (such as the 731 CE stele in the National Museum of "
            "Vietnamese History, Hanoi), documenting that Champa rulers were deeply versed in the Vedas, Ramayana, and Mahabharata."
        ),
        "hi": (
            "मध्य वियतनाम के प्राचीन हिंदू राज्य चंपा (चौथी से 15वीं शताब्दी ईस्वी) में मृ सोन (Mỹ Sơn) और अन्य स्थलों पर "
            "संस्कृत तथा पुरानी चाम भाषा के शिलालेख (जैसे हनोई के राष्ट्रीय इतिहास संग्रहालय में सुरक्षित 731 ईस्वी का स्तंभलेख) "
            "मिलते हैं, जो प्रमाणित करते हैं कि चंपा के शासक वेदों, रामायण और महाभारत के गहन ज्ञाता थे।"
        ),
        "evidence": [
            "Mỹ Sơn Temple Complex & Steles (from 4th c. CE): Sanskrit & Old Cham inscriptions attesting royal knowledge of the Mahabharata."
        ],
        "evidence_hi": [
            "मृ सोन मंदिर समूह एवं शिलालेख (चौथी शताब्दी से): चंपा शासकों द्वारा महाभारत और वेदों के अध्ययन का प्रमाण।"
        ],
        "visuals": [
            ("Mỹ Sơn Sanctuary & Cham Sanskrit Steles", "UNESCO / Wikimedia Commons")
        ],
        "search": "Champa Sanskrit inscriptions My Son Vietnam Mahabharata",
    },

    "PAK": {
        "name": "Pakistan",
        "name_hi": "पाकिस्तान",
        "official": "Islamic Republic of Pakistan",
        "flag": "🇵🇰",
        "period": "6th – 10th Century CE / Epic Tradition",
        "period_hi": "6ठी – 10वीं शताब्दी ईस्वी / महाकाव्य परंपरा",
        "category": "Epic geography",
        "category_hi": "महाकाव्य का पवित्र भूगोल",
        "theme": "Katas Raj Temples & the Yaksha Prashna Tradition",
        "theme_hi": "कटासराज मंदिर समूह और पांडवों के यक्ष प्रश्न की परंपरा",
        "en": (
            "Located in Punjab's Salt Range (Chakwal district), the Katas Raj Hindu temple complex (including the 6th-century "
            "Satghara group and 10th-century Odi Shahi main temple) surrounds the sacred Katas pond, where living epic "
            "tradition holds the Pandava brothers spent part of their exile and Yudhishthira answered the Yaksha Prashna."
        ),
        "hi": (
            "पंजाब के चकवाल ज़िले की साल्ट रेंज में स्थित कटासराज मंदिर समूह (छठी शताब्दी के सतघरा मंदिर एवं दसवीं शताब्दी "
            "का मुख्य मंदिर) उस पवित्र कटास सरोवर के चारों ओर निर्मित है, जहाँ जीवंत परंपरा के अनुसार पांडव भाइयों ने अपने "
            "वनवास का समय बिताया था और युधिष्ठिर ने महाभारत के प्रसिद्ध 'यक्ष प्रश्न' के उत्तर दिए थे।"
        ),
        "evidence": [
            "Katas Raj Complex, Chakwal (6th–10th c. CE): Sacred pool and temple group traditionally linked to the Pandavas' exile and Yaksha Prashna."
        ],
        "evidence_hi": [
            "कटासराज मंदिर समूह, चकवाल (छठी–दसवीं शताब्दी): पांडवों के वनवास और युधिष्ठिर के यक्ष प्रश्न से जुड़ा पवित्र तीर्थ।"
        ],
        "visuals": [
            ("Katas Raj Temples & Sacred Pond, Punjab", "Wikimedia Commons")
        ],
        "search": "Katas Raj Temples Chakwal Pandavas Yaksha Prashna Mahabharata",
    },
}

COUNTRY_CODES = list(COUNTRIES.keys())


# ============================================================
# SESSION STATE & CENTRALIZED CONTROLLERS
# ============================================================

st.session_state.setdefault("selected_iso", None)
st.session_state.setdefault("language", "English")
st.session_state.setdefault("map_nonce", 0)
st.session_state.setdefault("dir_search", "")
st.session_state.setdefault("dir_cat_idx", 0)
st.session_state.setdefault("sidebar_iso", "")


def select_country(iso: str | None) -> None:
    """Single source of truth for opening a country detail view."""
    if iso and iso in COUNTRIES:
        st.session_state.selected_iso = iso
        st.session_state.sidebar_iso = iso


def reset_to_map() -> None:
    """Return to the map view and bump map_nonce so old selections never replay."""
    st.session_state.selected_iso = None
    st.session_state.map_nonce += 1


def on_language_change(widget_key: str) -> None:
    choice = st.session_state.get(widget_key, "English")
    st.session_state.language = "Hindi" if choice == "हिन्दी" else "English"


def on_category_change(options: list[str]) -> None:
    chosen = st.session_state.get("dir_category_select")
    if chosen in options:
        st.session_state.dir_cat_idx = options.index(chosen)
    else:
        st.session_state.dir_cat_idx = 0


def on_sidebar_select_change(label_to_iso: dict[str, str]) -> None:
    chosen_label = st.session_state.get("sidebar_country_select", "")
    st.session_state.sidebar_iso = label_to_iso.get(chosen_label, "")


def is_hindi() -> bool:
    return st.session_state.language == "Hindi"


def t(en_text: str, hi_text: str) -> str:
    return hi_text if is_hindi() else en_text


def safe_text(value: str) -> str:
    return html.escape(str(value))


# ============================================================
# CACHED DATA & MAP BUILDER
# ============================================================

@st.cache_data(show_spinner=False)
def get_search_index() -> dict[str, str]:
    """Pre-compute lowercase searchable text per country once."""
    index: dict[str, str] = {}
    for iso, data in COUNTRIES.items():
        index[iso] = " ".join([
            iso,
            data["name"],
            data["name_hi"],
            data["official"],
            data["category"],
            data["category_hi"],
            data["period"],
            data["period_hi"],
            data["theme"],
            data["theme_hi"],
            data["en"],
            data["hi"],
            " ".join(data["evidence"]),
            " ".join(data["evidence_hi"]),
        ]).lower()
    return index


@st.cache_data(show_spinner=False)
def build_flag_map(lang: str) -> go.Figure:
    """Cache the Plotly choropleth + small-country pin figure per language."""
    hindi = lang == "Hindi"
    n = len(COUNTRY_CODES)

    fills = [palette(code)[0] for code in COUNTRY_CODES]
    edges = [palette(code)[1] if len(palette(code)) > 1 else "#FFFFFF" for code in COUNTRY_CODES]

    discrete_scale = []
    for idx, color in enumerate(fills):
        discrete_scale.append([idx / n, color])
        discrete_scale.append([(idx + 1) / n, color])

    names = [COUNTRIES[c]["name_hi"] if hindi else COUNTRIES[c]["name"] for c in COUNTRY_CODES]
    cats = [COUNTRIES[c]["category_hi"] if hindi else COUNTRIES[c]["category"] for c in COUNTRY_CODES]
    periods = [COUNTRIES[c]["period_hi"] if hindi else COUNTRIES[c]["period"] for c in COUNTRY_CODES]
    themes = [COUNTRIES[c]["theme_hi"] if hindi else COUNTRIES[c]["theme"] for c in COUNTRY_CODES]

    fig = go.Figure()

    # Layer 1: Flag-colored country polygons
    fig.add_trace(
        go.Choropleth(
            locations=COUNTRY_CODES,
            z=[i + 0.5 for i in range(n)],
            zmin=0,
            zmax=n,
            text=names,
            customdata=list(zip(COUNTRY_CODES, cats, periods, themes)),
            colorscale=discrete_scale,
            showscale=False,
            marker=dict(
                line=dict(color=edges, width=1.15),
            ),
            hoverlabel=dict(
                bgcolor="#0B1226",
                bordercolor="rgba(217,181,109,0.55)",
                font=dict(color="#F4F0E6", family="DM Sans, Noto Serif Devanagari, sans-serif", size=14),
            ),
            hovertemplate=(
                "<b>%{text}</b><br>"
                "%{customdata[1]} · %{customdata[2]}<br>"
                "%{customdata[3]}"
                "<extra></extra>"
            ),
            selected=dict(marker=dict(opacity=1)),
            unselected=dict(marker=dict(opacity=1)),
        )
    )

    # Layer 2: Touch-friendly glowing pins for small/island nations
    pin_codes = [c for c in SMALL_COUNTRY_PINS if c in COUNTRIES]
    pin_lats = [SMALL_COUNTRY_PINS[c][0] for c in pin_codes]
    pin_lons = [SMALL_COUNTRY_PINS[c][1] for c in pin_codes]
    pin_names = [COUNTRIES[c]["name_hi"] if hindi else COUNTRIES[c]["name"] for c in pin_codes]
    pin_colors = [palette(c)[0] for c in pin_codes]
    pin_borders = [palette(c)[1] if len(palette(c)) > 1 else "#FFFFFF" for c in pin_codes]
    pin_custom = [
        [
            c,
            COUNTRIES[c]["category_hi"] if hindi else COUNTRIES[c]["category"],
            COUNTRIES[c]["period_hi"] if hindi else COUNTRIES[c]["period"],
            COUNTRIES[c]["theme_hi"] if hindi else COUNTRIES[c]["theme"],
        ]
        for c in pin_codes
    ]

    fig.add_trace(
        go.Scattergeo(
            lat=pin_lats,
            lon=pin_lons,
            mode="markers",
            text=pin_names,
            customdata=pin_custom,
            marker=dict(
                size=14,
                color=pin_colors,
                line=dict(width=2, color=pin_borders),
                symbol="circle",
            ),
            hoverlabel=dict(
                bgcolor="#0B1226",
                bordercolor="rgba(217,181,109,0.55)",
                font=dict(color="#F4F0E6", family="DM Sans, Noto Serif Devanagari, sans-serif", size=14),
            ),
            hovertemplate=(
                "<b>%{text}</b><br>"
                "%{customdata[1]} · %{customdata[2]}<br>"
                "%{customdata[3]}"
                "<extra></extra>"
            ),
            showlegend=False,
        )
    )

    fig.update_layout(
        height=590,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        dragmode="pan",
        geo=dict(
            bgcolor="rgba(0,0,0,0)",
            projection_type="natural earth",
            lataxis_range=[-56, 84],
            showframe=False,
            showcoastlines=True,
            coastlinecolor="rgba(255,255,255,.14)",
            showland=True,
            landcolor="#192440",
            showocean=True,
            oceancolor="#090E20",
            showcountries=True,
            countrycolor="rgba(255,255,255,.12)",
            showlakes=False,
        ),
    )
    return fig


def extract_clicked_iso(map_event) -> str | None:
    """Safely extract a valid ISO3 country code from Plotly selection events."""
    if not map_event:
        return None
    try:
        selection = getattr(map_event, "selection", None)
        points = getattr(selection, "points", None) if selection else None
        if not points:
            return None
        pt = points[0]
        if not isinstance(pt, dict):
            return None

        # 1. Direct Choropleth location
        loc = pt.get("location")
        if isinstance(loc, str) and loc in COUNTRIES:
            return loc

        # 2. Customdata fallback (works for both Choropleth and Scattergeo pins)
        cdata = pt.get("customdata")
        if isinstance(cdata, (list, tuple)) and cdata and cdata[0] in COUNTRIES:
            return cdata[0]

        # 3. Point index fallback by curveNumber
        curve = pt.get("curveNumber", 0)
        idx = pt.get("pointIndex")
        if isinstance(idx, int):
            if curve == 0 and 0 <= idx < len(COUNTRY_CODES):
                return COUNTRY_CODES[idx]
            pin_codes = [c for c in SMALL_COUNTRY_PINS if c in COUNTRIES]
            if curve == 1 and 0 <= idx < len(pin_codes):
                return pin_codes[idx]
    except Exception:
        return None
    return None


# ============================================================
# UI COMPONENTS
# ============================================================

def show_top_language_bar() -> None:
    col_hint, col_lang = st.columns([3.2, 1.1])
    with col_hint:
        hint_txt = t(
            "Tap any flag-colored country or pin on the map to explore its heritage.",
            "विरासत देखने के लिए मानचित्र पर अपने राष्ट्रीय ध्वज के रंग में दर्शाए गए किसी भी देश या बिंदु को स्पर्श करें।",
        )
        st.markdown(f'<div class="top-hint">{hint_txt}</div>', unsafe_allow_html=True)
    with col_lang:
        st.radio(
            "Language",
            ["English", "हिन्दी"],
            index=1 if is_hindi() else 0,
            horizontal=True,
            label_visibility="collapsed",
            key="top_lang_switch",
            on_change=on_language_change,
            args=("top_lang_switch",),
        )


def show_header_and_stats() -> None:
    st.markdown(
        f"""
        <div class="hero">
            <p class="hero-subtitle">
                {t(
                    "Discover how the Bhagavad Gita and Mahabharata travelled across continents—through ancient stone inscriptions, temple bas-reliefs, palm-leaf manuscripts, shadow puppetry, world theatre, and landmark translations.",
                    "जानिए कैसे श्रीमद्भगवद्गीता और महाभारत प्राचीन शिलालेखों, मंदिर की नक्काशियों, ताड़पत्र पांडुलिपियों, छाया-कठपुतली कला, विश्व रंगमंच और ऐतिहासिक अनुवादों के माध्यम से विश्व की साझा सांस्कृतिक विरासत बने।"
                )}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    categories = len(set(x["category"] for x in COUNTRIES.values()))
    cols = st.columns(3)
    stats = [
        (str(len(COUNTRIES)), t("Countries & regions documented", "प्रलेखित देश और क्षेत्र")),
        (str(categories), t("Cultural & literary themes", "सांस्कृतिक और साहित्यिक विषय")),
        ("2", t("Timeless epic texts (Gita & Mahabharata)", "शाश्वत ग्रंथ (गीता एवं महाभारत)")),
    ]
    for col, (number, label) in zip(cols, stats):
        with col:
            st.markdown(
                f"""
                <div class="stat-card">
                    <div class="stat-number">{number}</div>
                    <div class="stat-label">{label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def show_country_card(iso: str) -> None:
    data = COUNTRIES[iso]
    pal = palette(iso)
    c_name = data["name_hi"] if is_hindi() else data["name"]
    c_cat = data["category_hi"] if is_hindi() else data["category"]
    c_per = data["period_hi"] if is_hindi() else data["period"]
    c_thm = data["theme_hi"] if is_hindi() else data["theme"]

    st.markdown(
        f"""
        <div class="country-card" style="--card-stripe:{stripes(pal)};">
            <div class="country-card-stripe"></div>
            <div class="country-card-title">{data['flag']} {safe_text(c_name)}</div>
            <div class="country-card-meta">{safe_text(c_cat)} · {safe_text(c_per)}</div>
            <div class="country-card-description">{safe_text(c_thm)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.button(
        t("Explore country →", "विस्तार से देखें →"),
        key=f"explore_{iso}",
        use_container_width=True,
        on_click=select_country,
        args=(iso,),
    )


def show_country_detail(iso: str) -> None:
    if iso not in COUNTRIES:
        st.warning(t("Selected country could not be found. Returning to the world map.", "चयनित देश नहीं मिला। मानचित्र पर लौट रहे हैं।"))
        reset_to_map()
        st.rerun()
        return

    data = COUNTRIES[iso]
    pal = palette(iso)
    acc = accent_color(pal)

    index = COUNTRY_CODES.index(iso)
    previous_iso = COUNTRY_CODES[(index - 1) % len(COUNTRY_CODES)]
    next_iso = COUNTRY_CODES[(index + 1) % len(COUNTRY_CODES)]

    nav_left, nav_mid, nav_right, nav_lang = st.columns([1.3, 1.1, 1.1, 1.1])

    with nav_left:
        st.button(
            t("← Back to world map", "← विश्व मानचित्र पर लौटें"),
            key=f"btn_back_{iso}",
            use_container_width=True,
            on_click=reset_to_map,
        )

    with nav_mid:
        st.button(
            t("‹ Previous country", "‹ पिछला देश"),
            key=f"btn_prev_{iso}",
            use_container_width=True,
            on_click=select_country,
            args=(previous_iso,),
        )

    with nav_right:
        st.button(
            t("Next country ›", "अगला देश ›"),
            key=f"btn_next_{iso}",
            use_container_width=True,
            on_click=select_country,
            args=(next_iso,),
        )

    with nav_lang:
        st.radio(
            "Language",
            ["English", "हिन्दी"],
            index=1 if is_hindi() else 0,
            horizontal=True,
            label_visibility="collapsed",
            key=f"detail_lang_switch_{iso}",
            on_change=on_language_change,
            args=(f"detail_lang_switch_{iso}",),
        )

    c_name = data["name_hi"] if is_hindi() else data["name"]
    c_cat = data["category_hi"] if is_hindi() else data["category"]
    c_per = data["period_hi"] if is_hindi() else data["period"]
    c_thm = data["theme_hi"] if is_hindi() else data["theme"]
    c_desc = data["hi"] if is_hindi() else data["en"]
    c_ev = data["evidence_hi"] if is_hindi() else data["evidence"]

    st.markdown(
        f"""
        <div class="detail-wrapper" style="--flag-v:{stripes(pal, '180deg')}; --flag-h:{stripes(pal)}; --accent:{acc};">
            <div class="detail-flag-bar"></div>
            <div class="detail-panel">
                <div class="detail-meta">{data['flag']} {safe_text(c_cat)} · ({index + 1}/{len(COUNTRY_CODES)})</div>
                <div class="detail-title">{safe_text(c_name)}</div>
                <div class="detail-flag-rule"></div>
                <div class="detail-official">{safe_text(data['official'])} · {safe_text(c_per)}</div>
                <div class="detail-theme">{safe_text(c_thm)}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="detail-content-anim">', unsafe_allow_html=True)
    left, right = st.columns([1.35, 1])

    with left:
        st.markdown(
            f"### {t('Historical and cultural overview', 'ऐतिहासिक और सांस्कृतिक परिचय')}"
        )
        st.markdown(
            f'<div class="detail-body">{safe_text(c_desc)}</div>',
            unsafe_allow_html=True,
        )

    with right:
        st.markdown(f"### {t('Key evidence & artifacts', 'मुख्य प्रमाण एवं कलाकृतियाँ')}")
        for item in c_ev:
            st.markdown(
                f'<div class="evidence-item" style="--accent:{acc};">{safe_text(item)}</div>',
                unsafe_allow_html=True,
            )

        st.markdown(f"### {t('Artifact & manuscript visuals', 'कलाकृति एवं पांडुलिपि चित्र देखें')}")
        for v_title, v_source in data.get("visuals", []):
            img_query = quote_plus(f"{v_title} {data['name']}")
            st.markdown(
                f"""
                <a class="visual-card" href="https://www.google.com/search?tbm=isch&q={img_query}" target="_blank" rel="noopener">
                    <div>
                        <div class="visual-card-title">🖼️ {safe_text(v_title)}</div>
                        <div class="visual-card-sub">{safe_text(v_source)}</div>
                    </div>
                    <div style="color:#D9B56D;font-weight:700;">↗</div>
                </a>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        f"""
        <div class="notice">
            <strong>{t("Archival & Research Note:", "अभिलेखीय एवं शोध टिप्पणी:")}</strong>
            {t(
                "Entries summarize documented inscriptions, museum objects, performance traditions, and published translations across 33 nations. Use the visual archive links above or scholarly catalogues to inspect high-resolution museum plates.",
                "यहाँ प्रस्तुत विवरण 33 देशों में फैले शिलालेखों, संग्रहालय कलाकृतियों, नाट्य परंपराओं और प्रकाशित अनुवादों का सार प्रस्तुत करते हैं।"
            )}
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)


# ============================================================
# SIDEBAR (NO APP NAME, RELIABLE CALLBACKS)
# ============================================================

with st.sidebar:
    st.markdown(
        """
        <div style="padding:.25rem 0 .75rem;">
            <div style="font-size:2.2rem;color:#D9B56D;line-height:1;">ॐ</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.button(
        t("🌍  World Map", "🌍  विश्व मानचित्र"),
        key="sidebar_world_map_btn",
        use_container_width=True,
        disabled=(st.session_state.selected_iso is None),
        on_click=reset_to_map,
    )

    st.markdown("---")
    st.markdown(f"### {t('Explore by country', 'देश के अनुसार चुनें')}")

    label_to_iso = {
        f"{v['flag']} {v['name_hi'] if is_hindi() else v['name']}": k
        for k, v in COUNTRIES.items()
    }
    sorted_labels = sorted(label_to_iso.keys())
    placeholder_opt = t("Choose a country", "कोई देश चुनें")
    select_options = [placeholder_opt] + sorted_labels

    # Keep sidebar selectbox synced with active selection
    default_sb_idx = 0
    active_sb_iso = st.session_state.sidebar_iso or st.session_state.selected_iso or ""
    if active_sb_iso in COUNTRIES:
        active_label = f"{COUNTRIES[active_sb_iso]['flag']} {COUNTRIES[active_sb_iso]['name_hi'] if is_hindi() else COUNTRIES[active_sb_iso]['name']}"
        if active_label in select_options:
            default_sb_idx = select_options.index(active_label)

    chosen_sb_label = st.selectbox(
        "Select a country",
        select_options,
        index=default_sb_idx,
        key="sidebar_country_select",
        label_visibility="collapsed",
        on_change=on_sidebar_select_change,
        args=(label_to_iso,),
    )

    target_iso = label_to_iso.get(chosen_sb_label, "")
    already_open = bool(target_iso and target_iso == st.session_state.selected_iso)

    st.button(
        t("Already viewing", "वर्तमान में खुला है") if already_open else t("Open country", "देश खोलें"),
        key="sidebar_open_country_btn",
        use_container_width=True,
        disabled=(not target_iso or already_open),
        on_click=select_country,
        args=(target_iso,),
    )


# ============================================================
# MAIN APPLICATION
# ============================================================

if st.session_state.selected_iso is None:
    show_top_language_bar()

    map_event = st.plotly_chart(
        build_flag_map(st.session_state.language),
        use_container_width=True,
        theme=None,
        key=f"global_epic_map_{st.session_state.map_nonce}",
        on_select="rerun",
        selection_mode="points",
        config={
            "displayModeBar": False,
            "scrollZoom": True,
            "responsive": True,
        },
    )

    clicked_iso = extract_clicked_iso(map_event)
    if clicked_iso:
        with st.spinner(t("Loading country record...", "देश का विवरण लोड हो रहा है...")):
            select_country(clicked_iso)
            st.rerun()

    show_header_and_stats()

    st.markdown("---")

    st.markdown(
        f'<div class="section-label">{t("COUNTRY DIRECTORY", "देश निर्देशिका")}</div>'
        f'<div class="section-heading">{t("Discover all 33 countries", "सभी 33 देशों की विरासत देखें")}</div>'
        f'<div class="section-description">{t("Search by country, artifact, scholar, or filter by theme.", "देश, कलाकृति, विद्वान या विषय के अनुसार खोजें।")}</div>',
        unsafe_allow_html=True,
    )

    filter_col1, filter_col2 = st.columns([2, 1])

    with filter_col1:
        search_term = st.text_input(
            "Search countries",
            placeholder=t("Search country, Angkor, Wilkins, Wayang, Kurukshetra...", "खोजें: कंबोडिया, अंगकोर, विल्किन्स, वायंग, कुरुक्षेत्र..."),
            key="dir_search",
            label_visibility="collapsed",
        )

    all_cat_label = t("All categories", "सभी श्रेणियाँ")
    # Preserve deterministic category ordering across English & Hindi switches
    base_categories = sorted(list(set(v["category"] for v in COUNTRIES.values())))
    en_to_hi_cat = {v["category"]: v["category_hi"] for v in COUNTRIES.values()}
    display_categories = [all_cat_label] + [
        en_to_hi_cat[c] if is_hindi() else c for c in base_categories
    ]

    safe_cat_idx = st.session_state.dir_cat_idx
    if safe_cat_idx < 0 or safe_cat_idx >= len(display_categories):
        safe_cat_idx = 0
        st.session_state.dir_cat_idx = 0

    with filter_col2:
        st.selectbox(
            "Filter by category",
            display_categories,
            index=safe_cat_idx,
            key="dir_category_select",
            label_visibility="collapsed",
            on_change=on_category_change,
            args=(display_categories,),
        )

    active_base_cat = None if safe_cat_idx == 0 else base_categories[safe_cat_idx - 1]
    search_index = get_search_index()
    query_str = search_term.strip().lower()

    filtered = [
        iso
        for iso, data in COUNTRIES.items()
        if (not query_str or query_str in search_index[iso])
        and (active_base_cat is None or data["category"] == active_base_cat)
    ]

    st.caption(
        t(f"Showing {len(filtered)} of {len(COUNTRIES)} countries", f"{len(COUNTRIES)} में से {len(filtered)} देश दिखाए जा रहे हैं")
    )

    if not filtered:
        st.info(t("No countries match your search. Try clearing the search box or category filter.", "आपकी खोज से कोई देश मेल नहीं खाता। कृपया खोज शब्द या श्रेणी बदलें।"))
    else:
        for start in range(0, len(filtered), 3):
            row_codes = filtered[start:start + 3]
            columns = st.columns(3)
            for col, iso in zip(columns, row_codes):
                with col:
                    show_country_card(iso)

else:
    show_country_detail(st.session_state.selected_iso)


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    f"""
    <div class="footer">
        <div style="font-family:'Playfair Display',serif;color:#D9B56D;font-size:1.3rem;margin-bottom:.4rem;">ॐ</div>
        <div>
            {t("Exploring literature, philosophy, art, inscriptions, and cultural exchange across 33 nations.", "33 देशों में साहित्य, दर्शन, कला, शिलालेख और सांस्कृतिक आदान-प्रदान का अन्वेषण।")}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
