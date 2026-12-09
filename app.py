
"""
GITA & MAHABHARATA ACROSS THE GLOBE
A cultural exploration of the global influence of the Indian epics.

Run:
    streamlit run app.py

Requirements:
    pip install streamlit plotly pandas
"""

from __future__ import annotations

import html
from urllib.parse import quote_plus

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Gita & Mahabharata Across the Globe",
    page_icon="🕉️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# DESIGN SYSTEM
# ============================================================

COLORS = {
    "background": "#090E20",
    "surface": "#111A32",
    "surface_2": "#172340",
    "gold": "#D9B56D",
    "gold_light": "#F1D9A5",
    "text": "#F4F0E6",
    "muted": "#A5AEC2",
    "border": "rgba(217,181,109,0.20)",
    "map_land": "#192440",
    "map_ocean": "#090E20",
}

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700;800&family=Noto+Serif+Devanagari:wght@400;500;600&display=swap');

    :root {
        --bg: #090E20;
        --surface: #111A32;
        --surface2: #172340;
        --gold: #D9B56D;
        --gold-light: #F1D9A5;
        --text: #F4F0E6;
        --muted: #A5AEC2;
        --border: rgba(217,181,109,.20);
    }

    .stApp {
        background:
            radial-gradient(ellipse at 15% 0%, rgba(66,83,145,.20), transparent 42%),
            radial-gradient(ellipse at 95% 10%, rgba(168,112,45,.10), transparent 35%),
            var(--bg);
        color: var(--text);
        font-family: 'DM Sans', sans-serif;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        background: #0D152A;
        border-right: 1px solid var(--border);
    }

    [data-testid="stSidebar"] * {
        color: var(--text);
    }

    .block-container {
        max-width: 1450px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    h1, h2, h3 {
        font-family: 'Playfair Display', serif !important;
        color: var(--text) !important;
    }

    p, li, label {
        color: var(--text);
    }

    .hero {
        padding: 2.8rem 2.5rem;
        border: 1px solid var(--border);
        border-radius: 22px;
        background:
            linear-gradient(120deg, rgba(25,38,70,.96), rgba(12,20,41,.96));
        margin-bottom: 1.5rem;
        position: relative;
        overflow: hidden;
    }

    .hero:after {
        content: "ॐ";
        position: absolute;
        right: 5%;
        top: 50%;
        transform: translateY(-50%);
        font-size: 11rem;
        color: rgba(217,181,109,.07);
        font-family: serif;
        pointer-events: none;
    }

    .eyebrow {
        color: var(--gold);
        letter-spacing: .22em;
        text-transform: uppercase;
        font-size: .75rem;
        font-weight: 700;
        margin-bottom: .8rem;
    }

    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(2.2rem, 5vw, 4rem);
        line-height: 1.12;
        font-weight: 700;
        color: var(--text);
        max-width: 850px;
        margin: 0;
    }

    .hero-subtitle {
        color: var(--muted);
        font-size: 1.05rem;
        line-height: 1.8;
        max-width: 700px;
        margin-top: 1rem;
    }

    .stat-card {
        background: linear-gradient(145deg, #172340, #10192F);
        border: 1px solid var(--border);
        border-radius: 15px;
        padding: 1.25rem;
        min-height: 110px;
    }

    .stat-number {
        color: var(--gold-light);
        font-family: 'Playfair Display', serif;
        font-size: 2rem;
        font-weight: 700;
    }

    .stat-label {
        color: var(--muted);
        font-size: .85rem;
        margin-top: .2rem;
    }

    .section-label {
        color: var(--gold);
        text-transform: uppercase;
        font-size: .75rem;
        font-weight: 700;
        letter-spacing: .18em;
        margin-bottom: .35rem;
    }

    .section-heading {
        font-family: 'Playfair Display', serif;
        font-size: 1.8rem;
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
        min-height: 160px;
        margin-bottom: .7rem;
    }

    .country-card-title {
        color: var(--gold-light);
        font-family: 'Playfair Display', serif;
        font-size: 1.15rem;
        font-weight: 700;
    }

    .country-card-meta {
        color: var(--muted);
        font-size: .8rem;
        margin-top: .35rem;
    }

    .country-card-description {
        color: #D9DFEA;
        font-size: .9rem;
        line-height: 1.55;
        margin-top: .7rem;
    }

    .detail-panel {
        background: linear-gradient(145deg, #172340, #10192F);
        border: 1px solid var(--border);
        border-radius: 20px;
        padding: 2rem;
        margin-top: 1rem;
        margin-bottom: 1.5rem;
    }

    .detail-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(2rem, 4vw, 3.2rem);
        line-height: 1.15;
        color: var(--gold-light);
        margin: .4rem 0 1rem;
    }

    .detail-meta {
        color: var(--gold);
        font-size: .85rem;
        letter-spacing: .08em;
        text-transform: uppercase;
    }

    .detail-body {
        color: #E3E7EF;
        font-size: 1.02rem;
        line-height: 1.85;
    }

    .evidence-item {
        border-left: 3px solid var(--gold);
        background: rgba(255,255,255,.035);
        padding: .8rem 1rem;
        margin: .65rem 0;
        border-radius: 0 10px 10px 0;
        color: #E3E7EF;
        line-height: 1.65;
    }

    .notice {
        background: rgba(217,181,109,.08);
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 1rem 1.2rem;
        color: #E8D9B9;
        line-height: 1.65;
        margin: 1rem 0;
    }

    .footer {
        text-align: center;
        padding: 2rem 1rem;
        color: var(--muted);
        border-top: 1px solid var(--border);
        margin-top: 3rem;
        font-size: .85rem;
    }

    div.stButton > button {
        background: #172340;
        color: #F4F0E6;
        border: 1px solid rgba(217,181,109,.28);
        border-radius: 10px;
        min-height: 42px;
        font-weight: 600;
        transition: all .2s ease;
    }

    div.stButton > button:hover {
        border-color: #D9B56D;
        color: #F1D9A5;
        background: #202E4D;
    }

    div[data-testid="stPlotlyChart"] {
        border: 1px solid var(--border);
        border-radius: 18px;
        overflow: hidden;
        background: #0B1226;
    }

    input, textarea, [data-baseweb="select"] {
        border-radius: 9px !important;
    }

    @media(max-width: 768px) {
        .hero {
            padding: 1.7rem 1.3rem;
        }
        .hero:after {
            font-size: 6rem;
            right: 2%;
        }
        .detail-panel {
            padding: 1.2rem;
        }
    }

    @media(prefers-reduced-motion: reduce) {
        * {
            animation: none !important;
            transition: none !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# COUNTRY DATABASE
# ============================================================

# These descriptions are intentionally concise.
# Historical details should be expanded only when supported
# by a reliable publication, catalogue, inscription or archive.

COUNTRIES = {
    "IND": {
        "name": "India",
        "official": "Republic of India",
        "flag": "🇮🇳",
        "period": "Ancient tradition – Present",
        "category": "Epic origins",
        "theme": "Kurukshetra and the Bhagavad Gita",
        "en": (
            "India is the setting of the Mahabharata and the traditional "
            "homeland of the Bhagavad Gita. The Gita forms part of the "
            "Bhishma Parva and presents the dialogue between Krishna and "
            "Arjuna before the great battle. Kurukshetra in Haryana is "
            "traditionally associated with this episode. The text has "
            "continued to shape Indian philosophical, devotional and "
            "literary traditions."
        ),
        "hi": (
            "भारत महाभारत की कथा-भूमि और भगवद्गीता की परंपरागत जन्मभूमि है। "
            "गीता महाभारत के भीष्म पर्व का हिस्सा है, जिसमें युद्ध से पहले "
            "श्रीकृष्ण और अर्जुन के बीच संवाद प्रस्तुत किया गया है। हरियाणा "
            "का कुरुक्षेत्र इस प्रसंग से परंपरागत रूप से जुड़ा हुआ है। "
            "गीता ने भारतीय दर्शन, भक्ति और साहित्य को गहराई से प्रभावित किया है।"
        ),
        "evidence": [
            "The Bhagavad Gita is traditionally presented as 18 chapters within the Mahabharata.",
            "Kurukshetra is the traditional setting of the Krishna–Arjuna dialogue.",
            "The Bhandarkar Oriental Research Institute in Pune is an important centre for Mahabharata manuscript scholarship.",
        ],
        "search": "Bhagavad Gita Mahabharata Kurukshetra manuscript collections India",
    },

    "KHM": {
        "name": "Cambodia",
        "official": "Kingdom of Cambodia",
        "flag": "🇰🇭",
        "period": "Ancient – Medieval",
        "category": "Temple heritage",
        "theme": "Mahabharata in Khmer temple art",
        "en": (
            "The Mahabharata became part of the wider Sanskritic cultural "
            "world of ancient Cambodia. Khmer temple art and inscriptions "
            "reflect the adoption and reinterpretation of Indian epic "
            "themes. Angkor-period monuments provide an important setting "
            "for studying how stories from the Indian epics travelled and "
            "were adapted in Southeast Asia."
        ),
        "hi": (
            "प्राचीन कंबोडिया में महाभारत व्यापक संस्कृत सांस्कृतिक परंपरा "
            "का हिस्सा बना। खमेर मंदिरों की कला और अभिलेख भारतीय महाकाव्य "
            "कथाओं के स्थानीय रूपांतरण को समझने में महत्वपूर्ण हैं। "
            "अंगकोर काल के स्मारक दक्षिण-पूर्व एशिया में इन कथाओं के प्रसार "
            "का अध्ययन करने का अवसर देते हैं।"
        ),
        "evidence": [
            "Khmer temple art reflects the adaptation of Indian religious and epic traditions.",
            "Angkor-period monuments are important sources for studying cultural exchange.",
            "Specific relief identifications should be checked against archaeological catalogues.",
        ],
        "search": "Cambodia Mahabharata Khmer inscriptions Angkor temple art",
    },

    "LAO": {
        "name": "Laos",
        "official": "Lao People's Democratic Republic",
        "flag": "🇱🇦",
        "period": "Ancient – Medieval",
        "category": "Sanskrit heritage",
        "theme": "Sanskritic cultural influence",
        "en": (
            "Laos was connected to the wider cultural networks of ancient "
            "mainland Southeast Asia. Sanskrit inscriptions and Hindu "
            "religious influences form part of this history. Claims linking "
            "specific Lao sites directly to Mahabharata locations require "
            "careful examination of the original inscriptions and scholarly "
            "translations."
        ),
        "hi": (
            "लाओस प्राचीन दक्षिण-पूर्व एशिया के व्यापक सांस्कृतिक नेटवर्क "
            "से जुड़ा हुआ था। संस्कृत अभिलेख और हिंदू धार्मिक प्रभाव इस "
            "इतिहास का हिस्सा हैं। किसी विशेष स्थल को महाभारत के स्थान से "
            "सीधे जोड़ने के लिए मूल अभिलेखों और विद्वानों के अनुवाद की "
            "सावधानीपूर्वक जाँच आवश्यक है।"
        ),
        "evidence": [
            "Sanskrit inscriptions are important sources for the history of early Southeast Asian kingdoms.",
            "Specific claims about a Lao Kurukshetra should be verified from the original epigraphic record.",
        ],
        "search": "Laos Sanskrit inscriptions Devanika Vat Phou epigraphy",
    },

    "IDN": {
        "name": "Indonesia",
        "official": "Republic of Indonesia",
        "flag": "🇮🇩",
        "period": "Early historic – Present",
        "category": "Living traditions",
        "theme": "Wayang, Kakawin and Javanese epic culture",
        "en": (
            "Indonesia has one of the world's most distinctive living "
            "Mahabharata traditions. In Java and Bali, the epic has been "
            "adapted through Old Javanese literature, shadow-puppet theatre "
            "and performance traditions. Wayang storytelling often reshapes "
            "characters and episodes to reflect local ideas, values and "
            "social contexts."
        ),
        "hi": (
            "इंडोनेशिया में महाभारत की अत्यंत विशिष्ट जीवंत परंपरा मौजूद है। "
            "जावा और बाली में यह महाकाव्य प्राचीन जावानी साहित्य, छाया "
            "कठपुतली और रंगमंच के माध्यम से विकसित हुआ। वायंग कथाओं में "
            "पात्रों और प्रसंगों को स्थानीय विचारों और सामाजिक संदर्भों "
            "के अनुसार नए रूप दिए गए।"
        ),
        "evidence": [
            "Old Javanese literature preserves adaptations of Mahabharata narratives.",
            "Wayang puppet theatre is recognised by UNESCO as an important cultural tradition.",
            "The Bharatayuddha is a major Javanese literary adaptation of the epic war.",
        ],
        "search": "Indonesia Old Javanese Bharatayuddha Wayang Mahabharata UNESCO",
    },

    "NPL": {
        "name": "Nepal",
        "official": "Federal Democratic Republic of Nepal",
        "flag": "🇳🇵",
        "period": "Medieval – Present",
        "category": "Manuscripts and temples",
        "theme": "Krishna temples and manuscript culture",
        "en": (
            "Nepal preserves a rich Sanskrit and Newar manuscript tradition. "
            "Krishna-related temple architecture and illustrated religious "
            "manuscripts reflect the importance of epic and devotional "
            "literature in the Kathmandu Valley. The Krishna Mandir at "
            "Patan is an important example of the region's religious "
            "architecture."
        ),
        "hi": (
            "नेपाल में संस्कृत और नेवारी पांडुलिपियों की समृद्ध परंपरा "
            "सुरक्षित है। काठमांडू घाटी के कृष्ण मंदिर और सचित्र धार्मिक "
            "ग्रंथ महाकाव्य तथा भक्ति साहित्य के महत्व को दर्शाते हैं। "
            "पाटन का कृष्ण मंदिर इस क्षेत्र की महत्वपूर्ण धार्मिक "
            "वास्तुकला का उदाहरण है।"
        ),
        "evidence": [
            "Krishna Mandir at Patan is an important monument of the Malla period.",
            "Nepal's manuscript collections are valuable sources for Sanskrit and religious studies.",
        ],
        "search": "Nepal Patan Krishna Mandir Sanskrit Bhagavad Gita manuscripts",
    },

    "MYS": {
        "name": "Malaysia",
        "official": "Malaysia",
        "flag": "🇲🇾",
        "period": "Traditional – Present",
        "category": "Performance traditions",
        "theme": "Wayang Kulit and the Pandavas",
        "en": (
            "The Mahabharata entered Malay cultural life through regional "
            "literary and performance traditions. Wayang Kulit Kelantan "
            "has included stories connected with the Pandavas, often "
            "adapted into local storytelling forms. These performances "
            "show how epic narratives can take on distinct regional "
            "identities."
        ),
        "hi": (
            "महाभारत ने क्षेत्रीय साहित्य और प्रदर्शन कलाओं के माध्यम से "
            "मलय संस्कृति में स्थान बनाया। केलंतान की वायंग कुलित परंपरा "
            "में पांडवों से जुड़ी कथाएँ स्थानीय कहानी कहने की शैली में "
            "प्रस्तुत की जाती रही हैं।"
        ),
        "evidence": [
            "Wayang Kulit Kelantan is an important Malaysian shadow-puppet tradition.",
            "Local performances adapt epic characters and narratives to Malay cultural settings.",
        ],
        "search": "Malaysia Wayang Kulit Kelantan Pendawa Lima Mahabharata",
    },

    "FRA": {
        "name": "France",
        "official": "French Republic",
        "flag": "🇫🇷",
        "period": "20th century – Present",
        "category": "Theatre and scholarship",
        "theme": "Peter Brook's Mahabharata",
        "en": (
            "France became an important stage for the international "
            "presentation of the Mahabharata through Peter Brook and "
            "Jean-Claude Carrière's celebrated theatrical adaptation. "
            "First presented at the Avignon Festival in 1985, the production "
            "introduced audiences around the world to a large-scale dramatic "
            "interpretation of the epic."
        ),
        "hi": (
            "पीटर ब्रुक और जाँ-क्लोद कैरियर द्वारा तैयार महाभारत का "
            "नाट्य रूपांतरण फ्रांस में इस महाकाव्य की अंतरराष्ट्रीय "
            "प्रस्तुति का महत्वपूर्ण उदाहरण बना। 1985 के एविग्नॉन "
            "महोत्सव में प्रस्तुत इस नाटक ने विश्वभर के दर्शकों तक "
            "महाभारत की कथा पहुँचाई।"
        ),
        "evidence": [
            "Peter Brook's theatrical Mahabharata was presented at the Avignon Festival in 1985.",
            "The production became an influential international interpretation of the epic.",
        ],
        "search": "Peter Brook Jean Claude Carriere Mahabharata Avignon 1985",
    },

    "GBR": {
        "name": "United Kingdom",
        "official": "United Kingdom",
        "flag": "🇬🇧",
        "period": "18th century – Present",
        "category": "Translation and archives",
        "theme": "The first English Gita translation",
        "en": (
            "The United Kingdom played a major role in introducing the "
            "Bhagavad Gita to English-speaking readers. Charles Wilkins "
            "published an English translation in 1785. British libraries "
            "and collections also preserve manuscripts, translations "
            "and illustrated works connected with the Mahabharata and "
            "its wider reception."
        ),
        "hi": (
            "अंग्रेज़ी भाषी पाठकों तक भगवद्गीता पहुँचाने में ब्रिटेन की "
            "महत्वपूर्ण भूमिका रही। चार्ल्स विल्किन्स ने 1785 में "
            "गीता का अंग्रेज़ी अनुवाद प्रकाशित किया। ब्रिटिश पुस्तकालयों "
            "और संग्रहों में महाभारत से जुड़ी पांडुलिपियाँ, अनुवाद "
            "और चित्रकृतियाँ भी सुरक्षित हैं।"
        ),
        "evidence": [
            "Charles Wilkins published an English translation of the Bhagavad Gita in 1785.",
            "The British Library, Bodleian Library and Royal Asiatic Society hold important South Asian collections.",
        ],
        "search": "Charles Wilkins Bhagavad Gita 1785 British Library Mahabharata manuscripts",
    },

    "NLD": {
        "name": "Netherlands",
        "official": "Kingdom of the Netherlands",
        "flag": "🇳🇱",
        "period": "19th century – Present",
        "category": "Museum collections",
        "theme": "Indonesian performance heritage",
        "en": (
            "Dutch museums preserve important collections connected with "
            "the history of Indonesia and its performing arts. These "
            "collections provide opportunities to study how characters "
            "and stories from the Mahabharata developed in Javanese "
            "theatre, sculpture and material culture."
        ),
        "hi": (
            "नीदरलैंड के संग्रहालयों में इंडोनेशिया के इतिहास और "
            "प्रदर्शन कलाओं से जुड़ी महत्वपूर्ण वस्तुएँ सुरक्षित हैं। "
            "इन संग्रहों के माध्यम से जावानी रंगमंच, मूर्तिकला और "
            "भौतिक संस्कृति में महाभारत के पात्रों और कथाओं के विकास "
            "का अध्ययन किया जा सकता है।"
        ),
        "evidence": [
            "Dutch museum collections document historical links with Indonesia.",
            "Object-level claims should be checked against the relevant museum catalogue.",
        ],
        "search": "Netherlands museum Javanese wayang Mahabharata collection",
    },

    "DEU": {
        "name": "Germany",
        "official": "Federal Republic of Germany",
        "flag": "🇩🇪",
        "period": "19th century – Present",
        "category": "Indology",
        "theme": "Sanskrit scholarship and the Gita",
        "en": (
            "Germany became an important centre of European Sanskrit "
            "scholarship. August Wilhelm von Schlegel published a "
            "Sanskrit–Latin edition of the Bhagavad Gita in 1823. "
            "German universities and collections have contributed "
            "to the philological study of Sanskrit literature and "
            "the Mahabharata."
        ),
        "hi": (
            "जर्मनी यूरोपीय संस्कृत अध्ययन का एक महत्वपूर्ण केंद्र बना। "
            "ऑगस्ट विल्हेल्म फॉन श्लेगल ने 1823 में भगवद्गीता का "
            "संस्कृत-लैटिन संस्करण प्रकाशित किया। जर्मन विश्वविद्यालयों "
            "और संग्रहों ने संस्कृत साहित्य तथा महाभारत के भाषाशास्त्रीय "
            "अध्ययन में योगदान दिया है।"
        ),
        "evidence": [
            "A.W. von Schlegel published a Sanskrit–Latin Gita edition in 1823.",
            "German Indology helped shape the academic study of Sanskrit texts in Europe.",
        ],
        "search": "August Wilhelm von Schlegel Bhagavad Gita 1823 Sanskrit Latin",
    },

    "USA": {
        "name": "United States",
        "official": "United States of America",
        "flag": "🇺🇸",
        "period": "19th century – Present",
        "category": "Philosophy and diaspora",
        "theme": "The Gita in American intellectual life",
        "en": (
            "The Bhagavad Gita became influential in American intellectual "
            "and spiritual circles through translations, lectures and "
            "Indian philosophical movements. Swami Vivekananda's "
            "participation in the 1893 World's Parliament of Religions "
            "in Chicago helped introduce wider audiences to Indian "
            "religious and philosophical ideas."
        ),
        "hi": (
            "अनुवादों, व्याख्यानों और भारतीय दार्शनिक आंदोलनों के माध्यम "
            "से भगवद्गीता ने अमेरिकी बौद्धिक और आध्यात्मिक जगत में "
            "प्रभाव बनाया। 1893 में शिकागो के विश्व धर्म संसद में "
            "स्वामी विवेकानंद की भागीदारी ने भारतीय विचारों को व्यापक "
            "दर्शकों तक पहुँचाया।"
        ),
        "evidence": [
            "Swami Vivekananda addressed the World's Parliament of Religions in Chicago in 1893.",
            "American libraries and universities preserve major Bhagavad Gita translations and studies.",
        ],
        "search": "Bhagavad Gita America Vivekananda Chicago 1893 translations",
    },

    "CAN": {
        "name": "Canada",
        "official": "Canada",
        "flag": "🇨🇦",
        "period": "20th century – Present",
        "category": "Diaspora and education",
        "theme": "The Gita in Canadian communities",
        "en": (
            "The Bhagavad Gita is studied and celebrated in Canadian "
            "Hindu communities, temples and educational settings. "
            "Translations, public lectures and cultural programmes "
            "have helped sustain the text's presence among both "
            "diaspora communities and wider audiences."
        ),
        "hi": (
            "कनाडा के हिंदू समुदायों, मंदिरों और शैक्षणिक संस्थानों "
            "में भगवद्गीता का अध्ययन और पाठ होता है। अनुवाद, सार्वजनिक "
            "व्याख्यान और सांस्कृतिक कार्यक्रम इस ग्रंथ की परंपरा "
            "को जीवित रखते हैं।"
        ),
        "evidence": [
            "Community temples and cultural organisations provide settings for Gita study.",
            "Specific institutional programmes should be verified individually.",
        ],
        "search": "Canada Bhagavad Gita Hindu community university study",
    },

    "AUS": {
        "name": "Australia",
        "official": "Commonwealth of Australia",
        "flag": "🇦🇺",
        "period": "20th century – Present",
        "category": "Diaspora and education",
        "theme": "The Gita in Australian cultural life",
        "en": (
            "Australian Hindu communities have helped establish the "
            "Bhagavad Gita as a part of religious education, public "
            "celebrations and interfaith dialogue. The text is also "
            "available through university libraries and translations."
        ),
        "hi": (
            "ऑस्ट्रेलिया के हिंदू समुदायों ने भगवद्गीता को धार्मिक "
            "शिक्षा, सार्वजनिक उत्सवों और अंतरधार्मिक संवाद का हिस्सा "
            "बनाए रखने में योगदान दिया है। यह ग्रंथ विश्वविद्यालय "
            "पुस्तकालयों और अनुवादों के माध्यम से भी उपलब्ध है।"
        ),
        "evidence": [
            "Australian Hindu organisations organise religious and educational activities.",
            "The Gita is available in public and university library collections.",
        ],
        "search": "Australia Bhagavad Gita Hindu temples university collections",
    },

    "ITA": {
        "name": "Italy",
        "official": "Italian Republic",
        "flag": "🇮🇹",
        "period": "19th century – Present",
        "category": "Comparative philosophy",
        "theme": "Indian epic literature in European scholarship",
        "en": (
            "Italy forms part of the wider European history of Sanskrit "
            "and Indian philosophical studies. The Bhagavad Gita and "
            "Mahabharata have been translated, discussed and studied "
            "within comparative religion, philosophy and literature."
        ),
        "hi": (
            "इटली यूरोप में संस्कृत और भारतीय दर्शन के अध्ययन की "
            "व्यापक परंपरा का हिस्सा है। भगवद्गीता और महाभारत का "
            "अनुवाद तथा अध्ययन तुलनात्मक धर्म, दर्शन और साहित्य "
            "के क्षेत्रों में किया गया है।"
        ),
        "evidence": [
            "Italian scholarship forms part of the European study of Indian religions and philosophy.",
            "Specific translations and editions should be documented individually.",
        ],
        "search": "Italy Bhagavad Gita Sanskrit studies translation",
    },

    "THA": {
        "name": "Thailand",
        "official": "Kingdom of Thailand",
        "flag": "🇹🇭",
        "period": "Ancient – Present",
        "category": "Epic influence",
        "theme": "Indian epic traditions in Thailand",
        "en": (
            "Thailand has a long history of cultural exchange with "
            "India. Hindu and Buddhist ideas influenced Thai royal "
            "culture, literature and visual traditions. The Ramayana "
            "is more prominent in Thai cultural heritage, while the "
            "broader Sanskrit epic world provides an important context "
            "for understanding these connections."
        ),
        "hi": (
            "थाईलैंड का भारत के साथ लंबा सांस्कृतिक आदान-प्रदान रहा है। "
            "हिंदू और बौद्ध विचारों ने थाई राजपरंपरा, साहित्य और "
            "दृश्य कलाओं को प्रभावित किया। थाई सांस्कृतिक विरासत में "
            "रामायण अधिक प्रमुख है, जबकि व्यापक संस्कृत महाकाव्य "
            "परंपरा इन संबंधों को समझने का संदर्भ देती है।"
        ),
        "evidence": [
            "Thai royal and religious culture reflects long-standing Indian cultural connections.",
            "The Ramakien is a major Thai adaptation of the Ramayana.",
        ],
        "search": "Thailand Indian epic influence Sanskrit Mahabharata culture",
    },

    "RUS": {
        "name": "Russia",
        "official": "Russian Federation",
        "flag": "🇷🇺",
        "period": "19th century – Present",
        "category": "Translation and philosophy",
        "theme": "Russian engagement with the Gita",
        "en": (
            "The Bhagavad Gita has been translated and studied in "
            "Russian intellectual and religious circles. Its discussions "
            "of duty, action, knowledge and spiritual discipline have "
            "made it a subject of interest in comparative philosophy "
            "and literature."
        ),
        "hi": (
            "भगवद्गीता का रूसी भाषा में अनुवाद और अध्ययन किया गया है। "
            "कर्तव्य, कर्म, ज्ञान और आध्यात्मिक अनुशासन पर इसके विचारों "
            "ने तुलनात्मक दर्शन और साहित्य में रुचि पैदा की है।"
        ),
        "evidence": [
            "Russian translations and editions of the Bhagavad Gita form part of its international reception.",
            "Specific publication dates and translators should be checked against bibliographic catalogues.",
        ],
        "search": "Russian translation Bhagavad Gita history publication",
    },

    "JPN": {
        "name": "Japan",
        "official": "Japan",
        "flag": "🇯🇵",
        "period": "Modern scholarship – Present",
        "category": "Comparative philosophy",
        "theme": "Indian philosophy in Japanese scholarship",
        "en": (
            "Japan has a significant academic tradition of studying "
            "Indian religions, Sanskrit and Buddhist philosophy. "
            "The Bhagavad Gita and Mahabharata are studied within "
            "broader research into Indian literature, religion and "
            "the movement of ideas across Asia."
        ),
        "hi": (
            "जापान में भारतीय धर्म, संस्कृत और बौद्ध दर्शन के अध्ययन "
            "की महत्वपूर्ण शैक्षणिक परंपरा है। भगवद्गीता और महाभारत "
            "का अध्ययन भारतीय साहित्य, धर्म और एशिया में विचारों "
            "के प्रसार के व्यापक संदर्भ में किया जाता है।"
        ),
        "evidence": [
            "Japanese universities have traditions of Buddhist and Indian religious studies.",
            "Mahabharata scholarship should be distinguished from broader Buddhist and Sanskrit research.",
        ],
        "search": "Japan Sanskrit Mahabharata Bhagavad Gita academic research",
    },

    "CHN": {
        "name": "China",
        "official": "People's Republic of China",
        "flag": "🇨🇳",
        "period": "Modern scholarship – Present",
        "category": "Comparative literature",
        "theme": "Indian epic studies in China",
        "en": (
            "Chinese academic interest in Indian civilisation includes "
            "Sanskrit, Buddhism, Indian philosophy and classical literature. "
            "The Mahabharata and Bhagavad Gita can be studied within "
            "this broader history of intellectual exchange and "
            "comparative literature."
        ),
        "hi": (
            "चीनी अकादमिक जगत में भारतीय सभ्यता के अध्ययन में संस्कृत, "
            "बौद्ध धर्म, भारतीय दर्शन और शास्त्रीय साहित्य शामिल हैं। "
            "महाभारत और भगवद्गीता को इस बौद्धिक आदान-प्रदान और "
            "तुलनात्मक साहित्य के व्यापक संदर्भ में देखा जा सकता है।"
        ),
        "evidence": [
            "Chinese Indological research covers Indian religions, literature and philosophy.",
            "Claims about complete translations should be supported by exact bibliographic records.",
        ],
        "search": "China Mahabharata Bhagavad Gita Chinese translation scholarship",
    },

    "SGP": {
        "name": "Singapore",
        "official": "Republic of Singapore",
        "flag": "🇸🇬",
        "period": "19th century – Present",
        "category": "Diaspora and performance",
        "theme": "The Gita in a multicultural society",
        "en": (
            "Singapore's Indian communities have maintained religious, "
            "literary and cultural traditions connected with the "
            "Bhagavad Gita. Temples, educational groups and public "
            "cultural activities provide settings for the continued "
            "study and presentation of Indian epics."
        ),
        "hi": (
            "सिंगापुर के भारतीय समुदायों ने भगवद्गीता से जुड़ी धार्मिक, "
            "साहित्यिक और सांस्कृतिक परंपराओं को बनाए रखा है। मंदिर, "
            "शैक्षणिक समूह और सार्वजनिक सांस्कृतिक कार्यक्रम भारतीय "
            "महाकाव्यों के अध्ययन और प्रस्तुति के महत्वपूर्ण माध्यम हैं।"
        ),
        "evidence": [
            "Singapore's Indian heritage includes religious and cultural institutions.",
            "Community-level activities should be verified through individual institutional records.",
        ],
        "search": "Singapore Bhagavad Gita Indian heritage Hindu temples",
    },

    "POL": {
        "name": "Poland",
        "official": "Republic of Poland",
        "flag": "🇵🇱",
        "period": "Modern scholarship – Present",
        "category": "Indology",
        "theme": "Indian philosophy in Polish scholarship",
        "en": (
            "Poland has participated in the European academic study "
            "of Indian languages, religions and philosophy. The Gita "
            "and Mahabharata form part of the wider corpus of Indian "
            "classical literature available to scholars and readers "
            "through translations and academic research."
        ),
        "hi": (
            "पोलैंड ने भारतीय भाषाओं, धर्मों और दर्शन के यूरोपीय "
            "शैक्षणिक अध्ययन में योगदान दिया है। गीता और महाभारत "
            "अनुवादों तथा अकादमिक शोध के माध्यम से भारतीय शास्त्रीय "
            "साहित्य के व्यापक अध्ययन का हिस्सा हैं।"
        ),
        "evidence": [
            "European Indology includes scholarship from Poland.",
            "Individual editions and translations require bibliographic verification.",
        ],
        "search": "Poland Indology Bhagavad Gita Sanskrit scholarship",
    },

    "CZE": {
        "name": "Czechia",
        "official": "Czech Republic",
        "flag": "🇨🇿",
        "period": "Modern scholarship – Present",
        "category": "Indology",
        "theme": "Sanskrit studies in Central Europe",
        "en": (
            "Czech academic traditions have contributed to the study "
            "of Sanskrit and Indian religious thought. The Bhagavad "
            "Gita and Mahabharata belong to the classical literature "
            "studied within the wider field of Indology."
        ),
        "hi": (
            "चेक शैक्षणिक परंपरा ने संस्कृत और भारतीय धार्मिक विचारों "
            "के अध्ययन में योगदान दिया है। भगवद्गीता और महाभारत "
            "इंडोलॉजी के व्यापक क्षेत्र में अध्ययन किए जाने वाले "
            "प्रमुख शास्त्रीय ग्रंथ हैं।"
        ),
        "evidence": [
            "Czech Indological scholarship forms part of Central European Sanskrit studies.",
            "Specific translations should be checked against library catalogues.",
        ],
        "search": "Czech Republic Sanskrit Indology Bhagavad Gita",
    },

    "FIN": {
        "name": "Finland",
        "official": "Republic of Finland",
        "flag": "🇫🇮",
        "period": "Modern scholarship – Present",
        "category": "Comparative religion",
        "theme": "Indian religious texts in Finnish scholarship",
        "en": (
            "The Bhagavad Gita is accessible to Finnish readers through "
            "international translations and academic discussions of "
            "Indian philosophy. Finnish research into religion and "
            "comparative thought provides a context for studying "
            "the text's ideas and reception."
        ),
        "hi": (
            "अंतरराष्ट्रीय अनुवादों और भारतीय दर्शन पर अकादमिक चर्चाओं "
            "के माध्यम से भगवद्गीता फिनलैंड के पाठकों तक पहुँची है। "
            "धर्म और तुलनात्मक विचारों पर फिनिश शोध इस ग्रंथ के "
            "विचारों और प्रभाव को समझने का संदर्भ देता है।"
        ),
        "evidence": [
            "The text is available through international translation and research networks.",
            "Specific claims about Finnish-language editions need catalogue verification.",
        ],
        "search": "Finland Bhagavad Gita Finnish translation library",
    },

    "LKA": {
        "name": "Sri Lanka",
        "official": "Democratic Socialist Republic of Sri Lanka",
        "flag": "🇱🇰",
        "period": "Ancient – Present",
        "category": "Shared South Asian traditions",
        "theme": "Epic culture across the Indian Ocean",
        "en": (
            "Sri Lanka shares a long history of cultural and religious "
            "exchange with the Indian subcontinent. The Ramayana has "
            "a particularly visible place in popular traditions, "
            "while the Bhagavad Gita and Mahabharata are part of the "
            "wider South Asian literary and philosophical heritage."
        ),
        "hi": (
            "श्रीलंका का भारतीय उपमहाद्वीप के साथ लंबा सांस्कृतिक और "
            "धार्मिक आदान-प्रदान रहा है। लोकप्रिय परंपराओं में रामायण "
            "का विशेष स्थान है, जबकि भगवद्गीता और महाभारत व्यापक "
            "दक्षिण एशियाई साहित्यिक और दार्शनिक विरासत का हिस्सा हैं।"
        ),
        "evidence": [
            "Sri Lanka has deep historical links with South Asian religious and literary traditions.",
            "Local epic traditions should be distinguished from direct textual evidence of Mahabharata transmission.",
        ],
        "search": "Sri Lanka Mahabharata Bhagavad Gita South Asian literary heritage",
    },

    "BRA": {
        "name": "Brazil",
        "official": "Federative Republic of Brazil",
        "flag": "🇧🇷",
        "period": "20th century – Present",
        "category": "Translation and diaspora",
        "theme": "Indian philosophy in Brazil",
        "en": (
            "The Bhagavad Gita is read in Brazil through Portuguese "
            "translations, yoga communities and comparative philosophy. "
            "Its discussions of action, self-knowledge and spiritual "
            "discipline have reached readers beyond traditional "
            "Hindu communities."
        ),
        "hi": (
            "पुर्तगाली अनुवादों, योग समुदायों और तुलनात्मक दर्शन के "
            "माध्यम से भगवद्गीता ब्राज़ील में पढ़ी जाती है। कर्म, "
            "आत्मज्ञान और आध्यात्मिक अनुशासन पर इसके विचार पारंपरिक "
            "हिंदू समुदायों से बाहर भी पाठकों तक पहुँचे हैं।"
        ),
        "evidence": [
            "Portuguese translations have helped expand access to the Bhagavad Gita.",
            "Local organisations and publication histories should be documented individually.",
        ],
        "search": "Brazil Bhagavad Gita Portuguese translation Hindu communities",
    },

    "MUS": {
        "name": "Mauritius",
        "official": "Republic of Mauritius",
        "flag": "🇲🇺",
        "period": "19th century – Present",
        "category": "Diaspora heritage",
        "theme": "The Gita in Mauritian Indian heritage",
        "en": (
            "Mauritius has a strong Indian diaspora heritage shaped "
            "by migration during the colonial period. Hindu religious "
            "texts, including the Bhagavad Gita, remain part of "
            "community worship, education and cultural identity."
        ),
        "hi": (
            "मॉरीशस की भारतीय प्रवासी विरासत औपनिवेशिक काल के दौरान "
            "हुए प्रवास से गहराई से जुड़ी है। भगवद्गीता सहित हिंदू "
            "धार्मिक ग्रंथ आज भी सामुदायिक पूजा, शिक्षा और सांस्कृतिक "
            "पहचान का हिस्सा हैं।"
        ),
        "evidence": [
            "Mauritius has a significant Indian diaspora heritage.",
            "The Gita remains part of religious and cultural activities in Hindu communities.",
        ],
        "search": "Mauritius Bhagavad Gita Indian diaspora heritage",
    },

    "MNG": {
        "name": "Mongolia",
        "official": "Mongolia",
        "flag": "🇲🇳",
        "period": "Modern comparative research",
        "category": "Comparative traditions",
        "theme": "Asian philosophical connections",
        "en": (
            "Mongolia has a long history of Buddhist intellectual "
            "and cultural traditions. Comparative studies can examine "
            "connections between Indian philosophical ideas and the "
            "wider movement of religious thought across Asia, while "
            "avoiding unsupported claims of direct Mahabharata "
            "transmission."
        ),
        "hi": (
            "मंगोलिया में बौद्ध बौद्धिक और सांस्कृतिक परंपराओं का "
            "लंबा इतिहास है। तुलनात्मक अध्ययन एशिया में धार्मिक "
            "विचारों के प्रसार और भारतीय दार्शनिक विचारों के संबंधों "
            "को समझ सकते हैं, लेकिन महाभारत के सीधे प्रसार के "
            "अप्रमाणित दावों से बचना चाहिए।"
        ),
        "evidence": [
            "Mongolia has a major Buddhist cultural and literary heritage.",
            "Direct Mahabharata transmission should not be assumed without textual evidence.",
        ],
        "search": "Mongolia Indian philosophy Buddhism Sanskrit cultural exchange",
    },

    "KOR": {
        "name": "South Korea",
        "official": "Republic of Korea",
        "flag": "🇰🇷",
        "period": "Modern scholarship – Present",
        "category": "Comparative literature",
        "theme": "Indian epics in Korean academic study",
        "en": (
            "South Korean scholarship engages with Indian religion, "
            "Buddhism and classical literature. The Mahabharata and "
            "Bhagavad Gita can be explored through comparative "
            "literature and the broader history of intellectual "
            "exchange between South and East Asia."
        ),
        "hi": (
            "दक्षिण कोरिया में भारतीय धर्म, बौद्ध धर्म और शास्त्रीय "
            "साहित्य पर अकादमिक अध्ययन होता है। महाभारत और भगवद्गीता "
            "को तुलनात्मक साहित्य तथा दक्षिण और पूर्वी एशिया के "
            "बौद्धिक आदान-प्रदान के व्यापक इतिहास में देखा जा सकता है।"
        ),
        "evidence": [
            "Indian religious and literary studies form part of wider Asian studies.",
            "Specific Korean editions and translations need bibliographic confirmation.",
        ],
        "search": "South Korea Mahabharata Bhagavad Gita Korean translation",
    },

    "ISR": {
        "name": "Israel",
        "official": "State of Israel",
        "flag": "🇮🇱",
        "period": "Modern scholarship – Present",
        "category": "Comparative philosophy",
        "theme": "The Gita and comparative religious thought",
        "en": (
            "The Bhagavad Gita is available in Israel through "
            "international translations, academic study and "
            "contemporary spiritual interest in Indian philosophy. "
            "Comparative approaches provide a way to study its "
            "ethical and philosophical themes."
        ),
        "hi": (
            "अंतरराष्ट्रीय अनुवादों, अकादमिक अध्ययन और भारतीय दर्शन "
            "में आधुनिक रुचि के माध्यम से भगवद्गीता इज़राइल में "
            "उपलब्ध है। तुलनात्मक अध्ययन इसके नैतिक और दार्शनिक "
            "विचारों को समझने का अवसर देते हैं।"
        ),
        "evidence": [
            "International translations make the Gita accessible to readers in Israel.",
            "Specific institutional claims require individual verification.",
        ],
        "search": "Israel Bhagavad Gita Hebrew translation Indian philosophy",
    },

    "ZAF": {
        "name": "South Africa",
        "official": "Republic of South Africa",
        "flag": "🇿🇦",
        "period": "19th century – Present",
        "category": "Diaspora and social thought",
        "theme": "Gandhi and the Bhagavad Gita",
        "en": (
            "South Africa holds a special place in the modern history "
            "of the Bhagavad Gita through Mahatma Gandhi's years there. "
            "Gandhi drew deeply on the Gita's ideas of self-discipline "
            "and non-attachment. Indian diaspora communities also "
            "helped preserve religious and literary traditions."
        ),
        "hi": (
            "भगवद्गीता के आधुनिक इतिहास में दक्षिण अफ्रीका का विशेष "
            "स्थान है। महात्मा गांधी ने अपने दक्षिण अफ्रीका प्रवास "
            "के दौरान गीता के आत्मसंयम और अनासक्ति संबंधी विचारों "
            "से गहरा प्रेरणा-स्रोत प्राप्त किया। भारतीय प्रवासी "
            "समुदायों ने भी धार्मिक और साहित्यिक परंपराओं को सुरक्षित रखा।"
        ),
        "evidence": [
            "Gandhi's South African years were formative in his political and ethical development.",
            "His interpretation of the Gita became central to his philosophy of action and non-attachment.",
        ],
        "search": "Gandhi South Africa Bhagavad Gita Anasaktiyoga history",
    },

    "TTO": {
        "name": "Trinidad and Tobago",
        "official": "Republic of Trinidad and Tobago",
        "flag": "🇹🇹",
        "period": "19th century – Present",
        "category": "Diaspora heritage",
        "theme": "The Gita in Caribbean Indian communities",
        "en": (
            "The Bhagavad Gita travelled to Trinidad and Tobago through "
            "Indian migration during the indenture period. It became "
            "part of religious teaching, community gatherings and "
            "the preservation of Indian cultural identity in the Caribbean."
        ),
        "hi": (
            "भारतीय अनुबंधित श्रमिकों के प्रवास के दौरान भगवद्गीता "
            "त्रिनिदाद और टोबैगो पहुँची। यह धार्मिक शिक्षा, सामुदायिक "
            "आयोजनों और कैरेबियन क्षेत्र में भारतीय सांस्कृतिक पहचान "
            "को सुरक्षित रखने का हिस्सा बनी।"
        ),
        "evidence": [
            "Indian indentured migration shaped Trinidad and Tobago's cultural history.",
            "Hindu religious texts remain important in community and festival traditions.",
        ],
        "search": "Trinidad Tobago Indian indenture Bhagavad Gita history",
    },

    "IRN": {
        "name": "Iran",
        "official": "Islamic Republic of Iran",
        "flag": "🇮🇷",
        "period": "16th century – Present",
        "category": "Persian translation history",
        "theme": "The Mahabharata and the Persian Razmnama",
        "en": (
            "The Persian-speaking world played an important role in "
            "the translation history of the Mahabharata. Under Mughal "
            "emperor Akbar, the epic was translated into Persian as "
            "the Razmnama. Persian literary culture became a significant "
            "medium through which Indian epic narratives reached "
            "new audiences."
        ),
        "hi": (
            "फ़ारसी भाषी संसार ने महाभारत के अनुवाद इतिहास में "
            "महत्वपूर्ण भूमिका निभाई। मुगल सम्राट अकबर के शासनकाल "
            "में इस महाकाव्य का फ़ारसी अनुवाद रज़्मनामा के रूप में "
            "तैयार हुआ। फ़ारसी साहित्यिक संस्कृति के माध्यम से "
            "भारतीय महाकाव्य कथाएँ नए पाठकों तक पहुँचीं।"
        ),
        "evidence": [
            "The Razmnama was produced under Akbar's Mughal translation project.",
            "The Persian translation history should be distinguished from the modern borders of Iran.",
        ],
        "search": "Razmnama Akbar Persian Mahabharata translation manuscript",
    },

    "VNM": {
        "name": "Vietnam",
        "official": "Socialist Republic of Vietnam",
        "flag": "🇻🇳",
        "period": "Ancient – Medieval",
        "category": "Champa heritage",
        "theme": "Sanskrit inscriptions in ancient Champa",
        "en": (
            "The ancient kingdom of Champa, in present-day Vietnam, "
            "was part of the wider Sanskrit cultural world of Southeast "
            "Asia. Its inscriptions and religious monuments reflect "
            "Indian cultural influences. These sources are valuable "
            "for understanding the movement of Hindu ideas and "
            "literary traditions across the region."
        ),
        "hi": (
            "वर्तमान वियतनाम में स्थित प्राचीन चंपा राज्य दक्षिण-पूर्व "
            "एशिया के व्यापक संस्कृत सांस्कृतिक संसार का हिस्सा था। "
            "इसके अभिलेख और धार्मिक स्मारक भारतीय सांस्कृतिक प्रभावों "
            "को दर्शाते हैं। ये स्रोत क्षेत्र में हिंदू विचारों और "
            "साहित्यिक परंपराओं के प्रसार को समझने में सहायक हैं।"
        ),
        "evidence": [
            "Champa inscriptions are important sources for the history of Sanskrit in Southeast Asia.",
            "Mỹ Sơn is a major archaeological and religious complex associated with ancient Champa.",
        ],
        "search": "Vietnam Champa Sanskrit inscriptions My Son Hindu heritage",
    },

    "PAK": {
        "name": "Pakistan",
        "official": "Islamic Republic of Pakistan",
        "flag": "🇵🇰",
        "period": "Ancient tradition – Present",
        "category": "Epic geography",
        "theme": "The Mahabharata and the ancient northwest",
        "en": (
            "The territory of present-day Pakistan formed part of the "
            "historical northwest of the Indian subcontinent. Ancient "
            "sites and regional traditions are relevant to the wider "
            "history of South Asian religions and epic geography. "
            "Specific Mahabharata episodes associated with a site "
            "should be presented as traditional accounts unless "
            "supported by independent historical evidence."
        ),
        "hi": (
            "वर्तमान पाकिस्तान का भूभाग भारतीय उपमहाद्वीप के ऐतिहासिक "
            "उत्तर-पश्चिमी क्षेत्र का हिस्सा रहा है। यहाँ के प्राचीन "
            "स्थल और क्षेत्रीय परंपराएँ दक्षिण एशिया के धार्मिक इतिहास "
            "और महाकाव्य भूगोल को समझने में उपयोगी हैं। किसी विशेष "
            "स्थल को महाभारत के प्रसंग से जोड़ते समय परंपरागत कथा "
            "और ऐतिहासिक प्रमाण के बीच अंतर स्पष्ट रखना चाहिए।"
        ),
        "evidence": [
            "The Salt Range and Katas Raj complex are important historical and religious sites.",
            "Associations with specific Mahabharata episodes should be labelled as tradition unless independently established.",
        ],
        "search": "Pakistan Katas Raj Mahabharata Pandavas historical tradition",
    },
}


# ============================================================
# MAP AND COUNTRY METADATA
# ============================================================

ISO3_TO_ISO2 = {
    "IND": "IN", "KHM": "KH", "LAO": "LA", "IDN": "ID",
    "NPL": "NP", "MYS": "MY", "FRA": "FR", "GBR": "GB",
    "NLD": "NL", "DEU": "DE", "USA": "US", "CAN": "CA",
    "AUS": "AU", "ITA": "IT", "THA": "TH", "RUS": "RU",
    "JPN": "JP", "CHN": "CN", "SGP": "SG", "POL": "PL",
    "CZE": "CZ", "FIN": "FI", "LKA": "LK", "BRA": "BR",
    "MUS": "MU", "MNG": "MN", "KOR": "KR", "ISR": "IL",
    "ZAF": "ZA", "TTO": "TT", "IRN": "IR", "VNM": "VN",
    "PAK": "PK",
}

MAP_COLORS = [
    "#D9B56D", "#B58C4D", "#9C7544", "#E2C58E",
    "#C5A46A", "#F0D9A7", "#A98B59", "#D3B77D",
    "#8E754C", "#E9D2A0",
]

CATEGORY_OPTIONS = [
    "All categories",
    "Epic origins",
    "Temple heritage",
    "Sanskrit heritage",
    "Living traditions",
    "Manuscripts and temples",
    "Performance traditions",
    "Theatre and scholarship",
    "Translation and archives",
    "Museum collections",
    "Indology",
    "Philosophy and diaspora",
    "Diaspora and education",
    "Comparative philosophy",
    "Epic influence",
    "Comparative literature",
    "Diaspora and performance",
    "Shared South Asian traditions",
    "Translation and diaspora",
    "Diaspora heritage",
    "Comparative traditions",
    "Modern scholarship",
    "Diaspora and social thought",
    "Persian translation history",
    "Champa heritage",
    "Epic geography",
]


# ============================================================
# SESSION STATE
# ============================================================

if "selected_iso" not in st.session_state:
    st.session_state.selected_iso = None

if "language" not in st.session_state:
    st.session_state.language = "English"


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def safe_text(value: str) -> str:
    return html.escape(str(value))


def get_country(iso: str) -> dict:
    return COUNTRIES[iso]


def get_description(data: dict) -> str:
    if st.session_state.language == "Hindi":
        return data["hi"]
    return data["en"]


def build_map() -> go.Figure:
    codes = list(COUNTRIES.keys())

    fig = go.Figure(
        go.Choropleth(
            locations=codes,
            z=list(range(len(codes))),
            text=[COUNTRIES[x]["name"] for x in codes],
            customdata=[
                [
                    COUNTRIES[x]["category"],
                    COUNTRIES[x]["period"],
                    COUNTRIES[x]["theme"],
                ]
                for x in codes
            ],
            colorscale=[
                [0.0, "#A9874E"],
                [0.25, "#D9B56D"],
                [0.5, "#E9D5A5"],
                [0.75, "#B58C4D"],
                [1.0, "#D9B56D"],
            ],
            marker_line_color="rgba(255,255,255,0.40)",
            marker_line_width=0.65,
            colorbar=dict(
                title=dict(
                    text="",
                    font=dict(color="#F4F0E6"),
                ),
                tickfont=dict(color="#F4F0E6"),
                outlinewidth=0,
            ),
            hovertemplate=(
                "<b>%{text}</b><br>"
                "%{customdata[0]}<br>"
                "%{customdata[1]}<br>"
                "%{customdata[2]}"
                "<extra></extra>"
            ),
        )
    )

    fig.update_layout(
        height=590,
        margin=dict(l=0, r=0, t=10, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        geo=dict(
            bgcolor="rgba(0,0,0,0)",
            projection_type="natural earth",
            showframe=False,
            showcoastlines=True,
            coastlinecolor="rgba(255,255,255,.12)",
            showland=True,
            landcolor=COLORS["map_land"],
            showocean=True,
            oceancolor=COLORS["map_ocean"],
            showcountries=True,
            countrycolor="rgba(255,255,255,.12)",
            showlakes=False,
        ),
        font=dict(
            family="DM Sans",
            color=COLORS["text"],
        ),
    )

    return fig


def select_country(iso: str):
    if iso in COUNTRIES:
        st.session_state.selected_iso = iso
        st.rerun()


def show_header():
    st.markdown(
        """
        <div class="hero">
            <div class="eyebrow">A global cultural exploration</div>
            <div class="hero-title">
                The Gita & Mahabharata<br>Across the Globe
            </div>
            <div class="hero-subtitle">
                Discover how one of the world's great epics travelled
                across borders, influenced cultures, inspired art and
                became part of a shared human heritage.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_statistics():
    categories = len(set(x["category"] for x in COUNTRIES.values()))

    cols = st.columns(3)

    stats = [
        (str(len(COUNTRIES)), "Countries explored"),
        (str(categories), "Cultural themes"),
        ("2", "Epic texts"),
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


def show_country_card(iso: str):
    data = COUNTRIES[iso]

    st.markdown(
        f"""
        <div class="country-card">
            <div class="country-card-title">
                {data['flag']} {safe_text(data['name'])}
            </div>
            <div class="country-card-meta">
                {safe_text(data['category'])} · {safe_text(data['period'])}
            </div>
            <div class="country-card-description">
                {safe_text(data['theme'])}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button(
        "Explore country →",
        key=f"explore_{iso}",
        use_container_width=True,
    ):
        select_country(iso)


def show_country_detail(iso: str):
    data = get_country(iso)

    # Navigation
    codes = list(COUNTRIES.keys())
    index = codes.index(iso)

    previous_iso = codes[(index - 1) % len(codes)]
    next_iso = codes[(index + 1) % len(codes)]

    nav_left, nav_mid, nav_right = st.columns([1.2, 1, 1])

    with nav_left:
        if st.button("← Back to world map", use_container_width=True):
            st.session_state.selected_iso = None
            st.rerun()

    with nav_mid:
        if st.button("‹ Previous country", use_container_width=True):
            select_country(previous_iso)

    with nav_right:
        if st.button("Next country ›", use_container_width=True):
            select_country(next_iso)

    st.markdown("---")

    st.markdown(
        f"""
        <div class="detail-panel">
            <div class="detail-meta">
                {data['flag']} {safe_text(data['category'])}
            </div>
            <div class="detail-title">
                {safe_text(data['name'])}
            </div>
            <div style="color:#A5AEC2; margin-bottom:1.2rem;">
                {safe_text(data['official'])} · {safe_text(data['period'])}
            </div>
            <div style="font-family:'Playfair Display',serif;
                        color:#D9B56D;font-size:1.35rem;">
                {safe_text(data['theme'])}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.35, 1])

    with left:
        if st.session_state.language == "Hindi":
            st.markdown("### ऐतिहासिक और सांस्कृतिक परिचय")
        else:
            st.markdown("### Historical and cultural overview")

        st.markdown(
            f'<div class="detail-body">{safe_text(get_description(data))}</div>',
            unsafe_allow_html=True,
        )

    with right:
        if st.session_state.language == "Hindi":
            st.markdown("### मुख्य तथ्य")
        else:
            st.markdown("### Key highlights")

        for item in data["evidence"]:
            st.markdown(
                f'<div class="evidence-item">{safe_text(item)}</div>',
                unsafe_allow_html=True,
            )

    st.markdown(
        """
        <div class="notice">
            <strong>Research note:</strong> This overview is an
            introduction, not a complete scholarly catalogue.
            Traditional associations, historical records and
            archaeological evidence are different kinds of sources.
            Verify specific object numbers, dates and inscriptions
            before citing them in academic or public material.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### Continue your research")

    query = quote_plus(data["search"])

    st.markdown(
        f"[Search research material about {safe_text(data['name'])} ↗]"
        f"(https://www.google.com/search?q={query})"
    )

    st.markdown(
        "[Explore the UNESCO World Heritage collection ↗]"
        "(https://whc.unesco.org/)"
    )

    st.markdown(
        "[Explore the British Library collections ↗]"
        "(https://www.bl.uk/collection-guides)"
    )


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    st.markdown(
        """
        <div style="padding:.5rem 0 1rem;">
            <div style="font-size:2rem;color:#D9B56D;">ॐ</div>
            <div style="font-family:'Playfair Display',serif;
                        font-size:1.25rem;color:#F1D9A5;">
                The Epic Atlas
            </div>
            <div style="color:#A5AEC2;font-size:.78rem;">
                Gita & Mahabharata
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### Navigation")

    if st.button("🌍  World Explorer", use_container_width=True):
        st.session_state.selected_iso = None
        st.rerun()

    st.markdown("---")

    st.markdown("### Display language")

    language = st.radio(
        "Choose language",
        ["English", "Hindi"],
        index=0 if st.session_state.language == "English" else 1,
        label_visibility="collapsed",
    )

    st.session_state.language = language

    st.markdown("---")

    st.markdown("### Explore by country")

    country_names = {
        f"{v['flag']} {v['name']}": k
        for k, v in COUNTRIES.items()
    }

    selected_name = st.selectbox(
        "Select a country",
        ["Choose a country"] + sorted(country_names.keys()),
        label_visibility="collapsed",
    )

    if selected_name != "Choose a country":
        selected_code = country_names[selected_name]

        if st.button(
            "Open country",
            use_container_width=True,
        ):
            select_country(selected_code)

    st.markdown("---")

    st.caption("A cultural research and exploration project.")


# ============================================================
# MAIN APPLICATION
# ============================================================

if st.session_state.selected_iso is None:

    show_header()
    show_statistics()

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">Explore the world</div>'
        '<div class="section-heading">A global journey through the epics</div>'
        '<div class="section-description">'
        'Select a highlighted country on the map or explore the directory below.'
        '</div>',
        unsafe_allow_html=True,
    )

    # Map interaction
    map_event = st.plotly_chart(
        build_map(),
        use_container_width=True,
        theme=None,
        key="global_epic_map",
        on_select="rerun",
        selection_mode="points",
        config={
            "displayModeBar": False,
            "scrollZoom": True,
            "responsive": True,
        },
    )

    # Handle map selection safely
    try:
        selected_points = map_event.selection.points

        if selected_points:
            selected_location = selected_points[0].get("location")

            if selected_location in COUNTRIES:
                select_country(selected_location)

    except (AttributeError, TypeError, IndexError):
        pass

    st.markdown("---")

    st.markdown(
        '<div class="section-label">Country directory</div>'
        '<div class="section-heading">Discover individual stories</div>'
        '<div class="section-description">'
        'Search the collection or filter it by cultural theme.'
        '</div>',
        unsafe_allow_html=True,
    )

    filter_col1, filter_col2 = st.columns([2, 1])

    with filter_col1:
        search_term = st.text_input(
            "Search countries",
            placeholder="Search by country, theme or keyword...",
            label_visibility="collapsed",
        )

    with filter_col2:
        selected_category = st.selectbox(
            "Filter by category",
            CATEGORY_OPTIONS,
            label_visibility="collapsed",
        )

    filtered = []

    for iso, data in COUNTRIES.items():

        searchable = " ".join([
            data["name"],
            data["official"],
            data["category"],
            data["theme"],
            data["period"],
            data["en"],
            data["search"],
        ]).lower()

        matches_search = (
            not search_term.strip()
            or search_term.strip().lower() in searchable
        )

        matches_category = (
            selected_category == "All categories"
            or selected_category == data["category"]
        )

        if matches_search and matches_category:
            filtered.append(iso)

    st.caption(
        f"Showing {len(filtered)} of {len(COUNTRIES)} countries"
    )

    if not filtered:
        st.info("No countries match your search. Try another keyword.")

    else:
        # Responsive grid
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
    """
    <div class="footer">
        <div style="font-family:'Playfair Display',serif;
                    color:#D9B56D;font-size:1.2rem;margin-bottom:.4rem;">
            ॐ
        </div>
        <div>
            THE GITA & MAHABHARATA ACROSS THE GLOBE
        </div>
        <div style="margin-top:.4rem;">
            Exploring literature, philosophy, history and cultural exchange.
        </div>
        <div style="margin-top:.8rem;font-size:.75rem;">
            Historical summaries are introductory and should be
            checked against primary sources and scholarly catalogues.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
