"""Gita & Mahabharata Across the Globe. Single file: run with `streamlit run app.py`."""
import html as H
import plotly.graph_objects as go
import streamlit as st


st.set_page_config(
    page_title="Gita & Mahabharata Across the Globe",
    page_icon="🕉️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ------------------------------------------------------------------ dataset (33 Countries)
COUNTRIES = {
    "IND": {
        "name": "Republic of India",
        "short": "India",
        "era": "Antiquity – Present",
        "badge": "Origin & UNESCO Heritage",
        "title_en": "Kurukshetra & UNESCO Bhagavadgita Manuscript Collection",
        "summary_en": (
            "The Bhagavad Gita—700 verses across 18 chapters within the Bhishma Parva of the Mahabharata—was spoken "
            "by Lord Krishna to Arjuna on the battlefield of Kurukshetra (present-day Haryana), commemorated at Brahma Sarovar. "
            "In April 2025, UNESCO inscribed the Manuscript Collection of the Bhagavadgita preserved at the Bhandarkar "
            "Oriental Research Institute (BORI), Pune, into its Memory of the World International Register."
        ),
        "title_hi": "कुरुक्षेत्र एवं यूनेस्को भगवद्गीता पांडुलिपि संग्रह",
        "summary_hi": (
            "महाभारत के भीष्म पर्व में निहित 18 अध्यायों और 700 श्लोकों वाली श्रीमद्भगवद्गीता का उपदेश भगवान श्रीकृष्ण ने "
            "हरियाणा के कुरुक्षेत्र में अर्जुन को दिया था। अप्रैल 2025 में यूनेस्को ने पुणे स्थित भंडारकर प्राच्य विद्या संशोधन "
            "संस्थान (BORI) के भगवद्गीता पांडुलिपि संग्रह को मेमोरी ऑफ़ द वर्ल्ड रजिस्टर में सम्मिलित किया।"
        ),
        "highlights": [
            "Brahma Sarovar, Kurukshetra: Sacred site of 'Dharmakshetre Kurukshetre'",
            "BORI Pune: Inscribed in UNESCO Memory of the World Register (April 2025)"
        ]
    },
    "KHM": {
        "name": "Kingdom of Cambodia",
        "short": "Cambodia",
        "era": "7th – 12th Century CE",
        "badge": "Temple Reliefs & Sanskrit Inscriptions",
        "title_en": "Angkor Wat Kurukshetra Reliefs, Veal Kantel & Banteay Srei",
        "summary_en": (
            "Cambodia preserves some of Southeast Asia's earliest and grandest Mahabharata heritage. The 7th-century "
            "Sanskrit Veal Kantel inscription (K. 359) records the donation of a complete Mahabharata manuscript for daily "
            "recitation. At Banteay Srei (c. 967 CE), a sandstone pediment depicts Sunda and Upasunda battling over Tilottama, "
            "while Angkor Wat's 12th-century west gallery features monumental bas-reliefs of the Battle of Kurukshetra."
        ),
        "title_hi": "अंगकोर वाट कुरुक्षेत्र शिल्प, वील कांटेल और बंतेय स्रेई",
        "summary_hi": (
            "7वीं शताब्दी के संस्कृत वील कांटेल अभिलेख में प्रतिदिन नियमित पाठ हेतु संपूर्ण महाभारत के दान का उल्लेख है। "
            "बंतेय स्रेई मंदिर (लगभग 967 ईस्वी) में सुंद-उपसुंद की कथा तथा 12वीं शताब्दी के अंगकोर वाट की पश्चिमी दीवार पर "
            "कुरुक्षेत्र युद्ध और भीष्म पितामह की भव्य नक्काशी उकेरी गई है।"
        ),
        "highlights": [
            "Veal Kantel Inscription (7th c. CE): Earliest record of daily Mahabharata recitation",
            "Angkor Wat (12th c. CE): Monumental Kurukshetra battle bas-reliefs",
            "Banteay Srei (c. 967 CE): Sunda & Upasunda pediment (now at Musée Guimet, Paris)"
        ]
    },
    "LAO": {
        "name": "Lao People's Democratic Republic",
        "short": "Laos",
        "era": "5th – 6th Century CE",
        "badge": "Sacred Geography",
        "title_en": "The Devanika Stele: A New Kurukshetra Near Vat Phou",
        "summary_en": (
            "Discovered at Vat Luang Kau near Vat Phou in southern Laos, the 5th–6th century Sanskrit Devanika Stele "
            "honors King Devanika for establishing a sacred pilgrimage site (tirtha) named Kurukshetra. The inscription "
            "praises the king as equal to Yudhishthira in dharma and Dhananjaya (Arjuna) in battle, linking Lao sacred "
            "geography directly to the Mahabharata."
        ),
        "title_hi": "देवानीका स्तंभलेख: लाओस में एक नया कुरुक्षेत्र",
        "summary_hi": (
            "दक्षिणी लाओस के वाट फू के पास मिले 5वीं-6वीं शताब्दी के संस्कृत देवानीका स्तंभलेख में राजा देवानीका द्वारा "
            "'कुरुक्षेत्र' नामक पवित्र तीर्थ की स्थापना का वर्णन है। इसमें राजा की तुलना धर्म के लिए युधिष्ठिर और वीरता के लिए "
            "धनंजय (अर्जुन) से की गई है।"
        ),
        "highlights": [
            "Vat Luang Kau Stele: Consecration of a new Kurukshetra tirtha in Laos",
            "Royal Ideals: King Devanika compared to Yudhishthira and Arjuna"
        ]
    },
    "IDN": {
        "name": "Republic of Indonesia",
        "short": "Indonesia",
        "era": "7th Century CE – Present",
        "badge": "Living Heritage, Temples & Literature",
        "title_en": "Wayang Kulit, Old Javanese Bhismaparwa & Arjuna Wijaya",
        "summary_en": (
            "Indonesia sustains a deep living Mahabharata tradition across Java and Bali. The Old Javanese Bhismaparwa "
            "incorporates Bhagavad Gita passages on swadharma, while Kakawin Bharatayuddha palm-leaf (lontar) manuscripts, "
            "Kamasan cloth paintings, Wayang Kulit shadow puppetry (UNESCO Intangible Heritage), Dieng Plateau temples, "
            "and Jakarta's 1987 Arjuna Wijaya chariot monument keep the epic central to Indonesian culture."
        ),
        "title_hi": "वायंग कुलित, प्राचीन जावानी भीष्मपर्व और अर्जुन विजय स्मारक",
        "summary_hi": (
            "जावा और बाली में महाभारत की जीवंत परंपरा है। प्राचीन जावानी भीष्मपर्व में स्वधर्म पर आधारित गीता के अंश मिलते हैं। "
            "भारतयुद्ध ताड़पत्र पांडुलिपियाँ, यूनेस्को विरासत वायंग कुलित कठपुतली कला, डिएंग मंदिर समूह और जकार्ता का "
            "अर्जुन विजय रथ स्मारक इसके प्रमुख प्रमाण हैं।"
        ),
        "highlights": [
            "Old Javanese Bhismaparwa: Embeds Krishna–Arjuna Gita dialogue on swadharma",
            "Wayang Kulit & Wayang Beber: UNESCO-recognized storytelling traditions",
            "Dieng Temples (7th–8th c.) & Arjuna Wijaya Monument, Jakarta (1987)"
        ]
    },
    "NPL": {
        "name": "Federal Democratic Republic of Nepal",
        "short": "Nepal",
        "era": "1637 CE – 18th Century",
        "badge": "Temple Friezes & Sanskrit Commentaries",
        "title_en": "Krishna Mandir Frieze (Patan) & Bhaktapur Gita Tika",
        "summary_en": (
            "Built in 1637 by King Siddhinarasimh Malla at Patan Durbar Square, Krishna Mandir features an upper-level "
            "carved stone frieze depicting episodes of the Mahabharata. In Bhaktapur, an 18th-century (Nepal Samvat 904) "
            "168-folio Devanagari manuscript preserves Sridhara Swami's Sanskrit commentary (Bhagvat Gita Tika)."
        ),
        "title_hi": "कृष्ण मंदिर (पाटन) की नक्काशी और भक्तपुर भगवद्गीता टीका",
        "summary_hi": (
            "1637 में राजा सिद्धिनरसिंह मल्ल द्वारा निर्मित पाटन दरबार स्क्वायर के कृष्ण मंदिर की ऊपरी मंज़िल पर महाभारत की "
            "कथाएँ पत्थरों पर उकेरी गई हैं। भक्तपुर की 18वीं शताब्दी की देवनागरी पांडुलिपि में श्रीधर स्वामी की संस्कृत गीता टीका सुरक्षित है।"
        ),
        "highlights": [
            "Krishna Mandir, Patan (1637): Sequential stone narrative panels of the Mahabharata",
            "Bhaktapur Manuscript (NS 904): 168-page Devanagari commentary attributed to Sridhara Swami"
        ]
    },
    "MYS": {
        "name": "Malaysia",
        "short": "Malaysia",
        "era": "Traditional – Present",
        "badge": "Shadow Puppet Theatre",
        "title_en": "Pendawa Lima & Kelantan Wayang Kulit Tradition",
        "summary_en": (
            "In Malaysian traditional shadow theatre (Wayang Kulit Kelantan), Mahabharata episodes are performed as the "
            "Pendawa Lima (Five Pandavas) cycle. Master puppet-maker Tok Awang Lah crafted intricate hide-and-bamboo "
            "figures of Arjuna in Tumpat, Kelantan (preserved in the British Museum)."
        ),
        "title_hi": "पेंडावा लीमा और मलेशियाई छाया-कठपुतली परंपरा",
        "summary_hi": (
            "मलेशिया के पारंपरिक छाया-कठपुतली नाटकों में महाभारत की कथाएँ 'पेंडावा लीमा' (पाँच पांडव) के रूप में मंचित होती हैं। "
            "केलंतान के प्रसिद्ध कलाकार टोक अवांग लाह द्वारा निर्मित अर्जुन की पारंपरिक कठपुतली इसका प्रमुख उदाहरण है।"
        ),
        "highlights": [
            "Pendawa Lima Repertoire: Five Pandavas stories in Malay shadow theatre",
            "Tok Awang Lah's Arjuna Puppet (1950s–60s): Crafted in Tumpat, Kelantan"
        ]
    },
    "FRA": {
        "name": "French Republic",
        "short": "France",
        "era": "1985",
        "badge": "Landmark World Theatre",
        "title_en": "Peter Brook & Jean-Claude Carrière's The Mahabharata",
        "summary_en": (
            "On 7 July 1985 at the 39th Festival d'Avignon (Carrière de Boulbon), director Peter Brook and writer "
            "Jean-Claude Carrière premiered a landmark nine-hour theatrical adaptation of the Mahabharata in three parts—"
            "The Dice Game, Exile in the Forest, and The War—featuring Mallika Sarabhai as Draupadi."
        ),
        "title_hi": "पीटर ब्रुक और जाँ-क्लोद कैरियर का ऐतिहासिक महाभारत नाटक",
        "summary_hi": (
            "7 जुलाई 1985 को एविग्नॉन महोत्सव में निर्देशक पीटर ब्रुक और लेखक जाँ-क्लोद कैरियर ने तीन भागों (द्यूत क्रीड़ा, "
            "वनवास और युद्ध) में महाभारत का विश्वप्रसिद्ध मंचन किया, जिसमें मल्लिका साराभाई ने द्रौपदी की भूमिका निभाई।"
        ),
        "highlights": [
            "Festival d'Avignon (1985): Staged in an open quarry at Carrière de Boulbon",
            "International Cast: Mallika Sarabhai, Vittorio Mezzogiorno, Maurice Bénichou"
        ]
    },
    "GBR": {
        "name": "United Kingdom",
        "short": "United Kingdom",
        "era": "1785 – Present",
        "badge": "First English Gita & Royal Archives",
        "title_en": "Charles Wilkins' 1785 English Gita, Razmnama & Bodleian MSS",
        "summary_en": (
            "In 1785, C. Nourse in London published Charles Wilkins' 'The Bhagvat-Geeta, or Dialogues of Kreeshna and Arjoon'—"
            "the first direct Sanskrit-to-English translation, featuring a preface by Warren Hastings. UK institutions also "
            "preserve Mughal Razmnama miniatures, the illustrated Sharada-script MS. Chandra Shum Shere g.26 (Bodleian "
            "Library, Oxford), and the Raffles Old Javanese Bharatayuddha manuscript (Royal Asiatic Society)."
        ),
        "title_hi": "चार्ल्स विल्किन्स का पहला अंग्रेज़ी अनुवाद (1785) एवं ऑक्सफोर्ड पांडुलिपियाँ",
        "summary_hi": (
            "1785 में लंदन में चार्ल्स विल्किन्स ने संस्कृत से अंग्रेज़ी में भगवद्गीता का पहला अनुवाद प्रकाशित किया। ब्रिटेन में "
            "मुगलकालीन रज़्मनामा चित्र, ऑक्सफोर्ड की सचित्र शारदा पांडुलिपि और रॉयल एशियाटिक सोसाइटी की जावानी भारतयुद्ध पांडुलिपि भी सुरक्षित हैं।"
        ),
        "highlights": [
            "Charles Wilkins (London, 1785): First Sanskrit-to-English translation of the Gita",
            "Bodleian Library, Oxford: Illustrated Sharada Gita manuscript (MS. Chandra Shum Shere g.26)",
            "Royal Asiatic Society & British Museum: Raffles Bharatayuddha & Mughal Razmnama folios"
        ]
    },
    "NLD": {
        "name": "Kingdom of the Netherlands",
        "short": "Netherlands",
        "era": "19th Century – Present",
        "badge": "Museum Heritage",
        "title_en": "Mask of Princess Sikandi at the Rijksmuseum, Amsterdam",
        "summary_en": (
            "The Rijksmuseum in Amsterdam preserves a 19th-century painted wooden Javanese theatre mask representing "
            "Princess Sikandi (Shikhandi), celebrated in Javanese Mahabharata adaptations as a heroic warrior and wife of Arjuna."
        ),
        "title_hi": "रिज्क्सम्यूज़ियम, एम्स्टर्डम में राजकुमारी शिखंडी का जावानी मुखौटा",
        "summary_hi": (
            "एम्स्टर्डम के रिज्क्सम्यूज़ियम में 19वीं शताब्दी का जावानी लकड़ी का रंगीन मुखौटा सुरक्षित है, जो जावानी महाभारत "
            "परंपरा की प्रमुख पात्र राजकुमारी शिखंडी को दर्शाता है।"
        ),
        "highlights": [
            "Rijksmuseum, Amsterdam (AK-RAK-2006-2): 19th-century Javanese wooden performance mask"
        ]
    },
    "DEU": {
        "name": "Federal Republic of Germany",
        "short": "Germany",
        "era": "1823 – 1846",
        "badge": "European Sanskrit Scholarship",
        "title_en": "Schlegel's Sanskrit–Latin Gita (1823) & Spitzer Manuscript",
        "summary_en": (
            "In 1823 in Bonn, German Indologist August Wilhelm von Schlegel published 'Bhagavad-Gita: id est Thespesion Melos', "
            "pairing Devanagari Sanskrit text with a Latin translation (revised by Christian Lassen in 1846). German "
            "collections also house the fragmentary 2nd–3rd century CE Spitzer Manuscript (SHT 810), containing one of the "
            "earliest known parvan lists of the Mahabharata."
        ),
        "title_hi": "श्लेगल का संस्कृत-लैटिन गीता संस्करण (1823) और स्पिट्ज़र पांडुलिपि",
        "summary_hi": (
            "1823 में जर्मन विद्वान ऑगस्ट विल्हेल्म फॉन श्लेगल ने बॉन से देवनागरी संस्कृत पाठ और लैटिन अनुवाद सहित भगवद्गीता "
            "प्रकाशित की। जर्मन संग्रह में तीसरी शताब्दी की स्पिट्ज़र पांडुलिपि भी है, जिसमें महाभारत के पर्वों की प्राचीन सूची मिलती है।"
        ),
        "highlights": [
            "Bonn Edition (1823): First critical Devanagari Sanskrit & Latin Gita by A.W. von Schlegel",
            "Spitzer Manuscript (SHT 810): Early Central Asian palm-leaf witness listing Mahabharata parvans"
        ]
    },
    "USA": {
        "name": "United States of America",
        "short": "United States",
        "era": "1893 – Present",
        "badge": "Global Philosophy & Museum Collections",
        "title_en": "Swami Vivekananda (Chicago, 1893) & Museum Collections",
        "summary_en": (
            "On 11 September 1893, Swami Vivekananda invoked the Bhagavad Gita's message of universal acceptance at the "
            "World's Parliament of Religions in Chicago. Major US museums—including the Metropolitan Museum of Art (New York), "
            "Middlebury College Museum, and the Asian Art Museum (San Francisco)—preserve Mughal Razmnama folios, Kashmiri "
            "Vishvarupa manuscripts, and Balinese Kamasan battle cloths."
        ),
        "title_hi": "स्वामी विवेकानंद (शिकागो, 1893) एवं अमेरिकी संग्रहालय धरोहर",
        "summary_hi": (
            "11 सितंबर 1893 को शिकागो धर्म संसद में स्वामी विवेकानंद ने भगवद्गीता के सार्वभौमिक संदेश को विश्व के समक्ष रखा। "
            "न्यूयॉर्क के मेट्रोपॉलिटन म्यूज़ियम और मिडिलबरी कॉलेज में रज़्मनामा लघुचित्र और विश्वरूप पांडुलिपियाँ सुरक्षित हैं।"
        ),
        "highlights": [
            "Chicago, 1893: Swami Vivekananda quotes the Bhagavad Gita at the Parliament of Religions",
            "Met Museum & Middlebury College: Razmnama paintings, Balinese Bhima carving & Vishvarupa folio"
        ]
    },
    "CAN": {
        "name": "Canada",
        "short": "Canada",
        "era": "c. 1960",
        "badge": "Archival Preservation",
        "title_en": "Angkor Wat Kurukshetra Relief Rubbing at Royal Ontario Museum",
        "summary_en": (
            "The Royal Ontario Museum in Toronto houses a historic c. 1960 paper rubbing (object #961.114.6) documenting "
            "the 12th-century Battle of Kurukshetra relief from Angkor Wat's south-west gallery, preserving fine sculptural "
            "details before surface rubbings were discontinued to protect the stone."
        ),
        "title_hi": "रॉयल ओंटारियो म्यूज़ियम, टोरंटो में अंगकोर वाट कुरुक्षेत्र शिल्प की छाप",
        "summary_hi": (
            "टोरंटो के रॉयल ओंटारियो म्यूज़ियम में लगभग 1960 की एक ऐतिहासिक कागज़ी छाप सुरक्षित है, जो अंगकोर वाट की दीवार "
            "पर उकेरे गए 12वीं शताब्दी के कुरुक्षेत्र युद्ध दृश्य को दर्ज करती है।"
        ),
        "highlights": [
            "Royal Ontario Museum, Toronto (#961.114.6): Archival paper rubbing of Angkor Wat's Kurukshetra relief"
        ]
    },
    "AUS": {
        "name": "Commonwealth of Australia",
        "short": "Australia",
        "era": "1930s – Present",
        "badge": "Balinese & Javanese Collections",
        "title_en": "Death of Abhimanyu (Sydney) & Arjuna Wayang Puppet (Melbourne)",
        "summary_en": (
            "The Australian Museum in Sydney holds Pan Seken's 1930s Balinese temple painting 'The Death of Abhimanyu' "
            "in the Chakravyuha (E74174), while the National Gallery of Victoria in Melbourne houses an intricately painted "
            "Javanese Arjuna Wayang Kulit shadow puppet."
        ),
        "title_hi": "सिडनी में अभिमन्यु वध चित्र और मेलबर्न में अर्जुन वायंग कठपुतली",
        "summary_hi": (
            "सिडनी के ऑस्ट्रेलियन म्यूज़ियम में 1930 के दशक का बालिनी मंदिर चित्र 'अभिमन्यु की मृत्यु' (चक्रव्यूह प्रसंग) तथा "
            "मेलबर्न की नेशनल गैलरी ऑफ़ विक्टोरिया में जावा की पारंपरिक अर्जुन कठपुतली सुरक्षित है।"
        ),
        "highlights": [
            "Australian Museum, Sydney (E74174): Pan Seken's 1930s Balinese painting of Abhimanyu",
            "National Gallery of Victoria, Melbourne: Javanese Wayang Kulit Arjuna figure"
        ]
    },
    "ITA": {
        "name": "Italian Republic",
        "short": "Italy",
        "era": "1980s – Present",
        "badge": "Sacred Oil Paintings",
        "title_en": "Giampaolo Tomassetti's Mahabharata Canvases near Florence",
        "summary_en": (
            "At the Museum of Sacred Art (MOSA) at Villa Vrindavana in the hills near Florence, Italian artist Giampaolo "
            "Tomassetti (Jnananjana Dasa) created over twenty monumental oil paintings depicting the Mahabharata and Gita, "
            "including Krishna and Arjuna on the golden chariot and the cosmic Vishvarupa."
        ),
        "title_hi": "फ़्लोरेंस के पास जियाम्पाओलो तोमासेती की महाभारत तैलचित्र श्रृंखला",
        "summary_hi": (
            "फ़्लोरेंस के निकट विला वृंदावन के म्यूज़ियम ऑफ़ सैक्रेड आर्ट में इतालवी चित्रकार जियाम्पाओलो तोमासेती द्वारा निर्मित "
            "बीस से अधिक विशाल तैलचित्र (स्वर्ण रथ पर कृष्ण-अर्जुन एवं विश्वरूप दर्शन) स्थायी रूप से प्रदर्शित हैं।"
        ),
        "highlights": [
            "Villa Vrindavana, Florence: Permanent gallery of 20+ large-scale Mahabharata oil paintings"
        ]
    },
    "THA": {
        "name": "Kingdom of Thailand",
        "short": "Thailand",
        "era": "19th – 20th Century",
        "badge": "Royal Thai Literature",
        "title_en": "King Vajiravudh (Rama VI) & Thai Mahabharata Adaptations",
        "summary_en": (
            "King Vajiravudh (Rama VI, r. 1910–1925) adapted major Mahabharata episodes into Thai classical verse and drama, "
            "including 'Phra Nala Khamluang' (Nala and Damayanti, 1915–16) and the play 'Savitri'. Later scholar Karuna "
            "Kusalasaya produced a Thai retelling of the Mahabharata and a Thai translation of the Bhagavad Gita."
        ),
        "title_hi": "राजा वजिरावुध (राम षष्ठ) और थाई साहित्य में महाभारत",
        "summary_hi": (
            "थाईलैंड के राजा वजिरावुध (1910–1925) ने महाभारत के नल-दमयंती प्रसंग ('फ्र नल ख़मलुआंग') और 'सावित्री' नाटक को "
            "थाई साहित्य में रूपांतरित किया। बाद में करुणा कुसलासय ने संपूर्ण महाभारत और भगवद्गीता का थाई अनुवाद किया।"
        ),
        "highlights": [
            "King Rama VI (1915–16): Composed 'Phra Nala Khamluang' and 'Savitri' in Thai",
            "Karuna Kusalasaya: Condensed Thai Mahabharata and Bhagavad Gita rendering"
        ]
    },
    "RUS": {
        "name": "Russian Federation",
        "short": "Russia",
        "era": "1788 – 2017",
        "badge": "Complete 18-Parva Academic Translation",
        "title_en": "Novikov's 1788 Moscow Gita & Complete Soviet/Russian Mahabharata",
        "summary_en": (
            "In 1788, N. Novikov's Moscow University Press published the first Russian Bhagavad Gita ('Bagvat-Geta'), "
            "translated by A.A. Petrov. Between 1950 and 2017, the Russian Academy of Sciences (initiated under V.I. Kalyanov) "
            "completed a monumental scholarly Russian translation of all 18 parvas directly from Sanskrit, alongside B.L. "
            "Smirnov's philosophical Gita translation."
        ),
        "title_hi": "नोविकोव का 1788 मॉस्को गीता संस्करण एवं संपूर्ण 18-पर्व रूसी महाभारत",
        "summary_hi": (
            "1788 में मॉस्को विश्वविद्यालय प्रेस से ए.ए. पेत्रोव द्वारा अनूदित पहली रूसी भगवद्गीता प्रकाशित हुई। 1950 से 2017 के बीच "
            "रूसी विज्ञान अकादमी ने मूल संस्कृत से महाभारत के सभी 18 पर्वों का संपूर्ण विद्वत्तापूर्ण अनुवाद पूरा किया।"
        ),
        "highlights": [
            "Moscow, 1788: First Russian Gita printed by N. Novikov's press",
            "Academy of Sciences (1950–2017): Complete 18-book Sanskrit-to-Russian Mahabharata"
        ]
    },
    "JPN": {
        "name": "Japan",
        "short": "Japan",
        "era": "1950 – Present",
        "badge": "Kabuki Theatre & Translations",
        "title_en": "Mahabharata Senki at Kabukiza Theatre & Japanese Gita Editions",
        "summary_en": (
            "In October 2017, Tokyo's historic Kabukiza Theatre staged 'Gokuzuke Indo-den: Mahabharata Senki', directed by "
            "Satoshi Miyagi with Onoe Kikunosuke, celebrating 60 years of the Japan–India cultural agreement. Scholarly "
            "Japanese translations of the Bhagavad Gita were published by Naoshiro Tsuji (1950) and Katsuhiko Uemura (1992)."
        ),
        "title_hi": "काबुकीज़ा थिएटर में 'महाभारत सेंकी' और जापानी गीता अनुवाद",
        "summary_hi": (
            "अक्टूबर 2017 में टोक्यो के काबुकीज़ा थिएटर में भारत-जापान सांस्कृतिक समझौते की 60वीं वर्षगाँठ पर सातोशी मियागी के "
            "निर्देशन में काबुकी नाटक 'महाभारत सेंकी' का मंचन हुआ। नाओशिरो त्सुजी (1950) और कात्सुहिको उएमुरा (1992) ने गीता के जापानी अनुवाद किए।"
        ),
        "highlights": [
            "Kabukiza Theatre, Tokyo (2017): Full Kabuki production 'Mahabharata Senki'",
            "Japanese Translations: Naoshiro Tsuji (1950) & Katsuhiko Uemura (1992)"
        ]
    },
    "CHN": {
        "name": "People's Republic of China",
        "short": "China",
        "era": "1941 – 2006",
        "badge": "Complete 6-Volume Chinese & Tibetan Editions",
        "title_en": "Complete Chinese Mahabharata (CASS, 2005) & Gedun Chophel's Tibetan Gita",
        "summary_en": (
            "Following a 17-year translation project initiated by Jin Kemu and completed by Huang Baosheng, Zhao Guohua, "
            "and Xi Bizhuang at the Chinese Academy of Social Sciences, the first complete six-volume Chinese Mahabharata "
            "was published in December 2005. Earlier, in 1941, Tibetan scholar Gedun Chophel published a Tibetan translation "
            "of Bhagavad Gita Chapter XII."
        ),
        "title_hi": "संपूर्ण छह-खंडीय चीनी महाभारत (2005) और तिब्बती गीता अनुवाद",
        "summary_hi": (
            "जिन केमू और हुआंग बाओशेंग के नेतृत्व में 17 वर्षों के श्रम के बाद दिसंबर 2005 में चीनी सामाजिक विज्ञान अकादमी ने "
            "छह खंडों में संपूर्ण चीनी महाभारत प्रकाशित किया। इससे पूर्व 1941 में तिब्बती विद्वान गेदुन छोफेल ने गीता के 12वें अध्याय का तिब्बती अनुवाद किया था।"
        ),
        "highlights": [
            "Chinese Academy of Social Sciences (2005): Complete 6-volume translation from Sanskrit",
            "Gedun Chophel (1941): Pioneering Tibetan translation of Gita Chapter XII"
        ]
    },
    "SGP": {
        "name": "Republic of Singapore",
        "short": "Singapore",
        "era": "1840 – Present",
        "badge": "Intangible Cultural Heritage",
        "title_en": "Theemithi: Living Mahabharata Fire-Walking Festival",
        "summary_en": (
            "Celebrated annually since 1840 at Singapore's oldest Hindu temple, Sri Mariamman Temple on South Bridge Road, "
            "Theemithi honors Draupadi from the Mahabharata. Listed on Singapore's Intangible Cultural Heritage register, "
            "it spans two and a half months of Mahabharata ritual re-enactments culminating in the sacred fire-walk."
        ),
        "title_hi": "थीमिति: सिंगापुर का जीवंत महाभारत अग्नि-प्रवेश उत्सव",
        "summary_hi": (
            "1840 से सिंगापुर के सबसे प्राचीन श्री मारियम्मन मंदिर में प्रतिवर्ष द्रौपदी के सम्मान में थीमिति उत्सव मनाया जाता है। "
            "सिंगापुर की अमूर्त सांस्कृतिक विरासत में दर्ज इस ढाई महीने के अनुष्ठान में महाभारत के प्रसंगों का मंचन होता है।"
        ),
        "highlights": [
            "Sri Mariamman Temple (Since 1840): 180+ years of continuous Draupadi & Mahabharata rituals"
        ]
    },
    "POL": {
        "name": "Republic of Poland",
        "short": "Poland",
        "era": "1902 – Present",
        "badge": "Literary Translations",
        "title_en": "Polish Translations from Julian Święcicki to Wanda Dynowska",
        "summary_en": (
            "Polish editions of the Bhagavad Gita began in 1902 with Julian Święcicki and Stanisław Michalski-Wieński (1910). "
            "Wanda Dynowska's widely read translation 'Bhagawad Gita: Pieśń Pana' (1947) was followed by direct Sanskrit-to-Polish "
            "translations by Joanna Sachse (1988), Marta Kudelska (1995), and Anna Rucińska (2002)."
        ),
        "title_hi": "पोलिश भाषा में भगवद्गीता के अनुवाद (1902 से अब तक)",
        "summary_hi": (
            "पोलैंड में 1902 से गीता के अनुवाद प्रकाशित हो रहे हैं। वांदा दिनोव्स्का के प्रसिद्ध अनुवाद 'पिएश्न पाना' (1947) के बाद "
            "योआना साक्से (1988) और मार्ता कुदेल्स्का (1995) ने सीधे संस्कृत से पोलिश अनुवाद किए।"
        ),
        "highlights": [
            "Wanda Dynowska (1947): Landmark Polish edition 'Bhagawad Gita: Pieśń Pana'",
            "Sanskrit Indology: Direct translations by Joanna Sachse (1988) & Marta Kudelska (1995)"
        ]
    },
    "CZE": {
        "name": "Czech Republic",
        "short": "Czech Republic",
        "era": "1976",
        "badge": "Direct Sanskrit Translation",
        "title_en": "Filipský & Vacek's Direct Sanskrit Czech Bhagavadgita (1976)",
        "summary_en": (
            "In 1976, Prague publisher Odeon released a 206-page Czech translation of the Bhagavadgita translated directly "
            "from Sanskrit by Czech Indologists Jan Filipský and Jaroslav Vacek."
        ),
        "title_hi": "फ़िलिप्स्की और वात्सेक द्वारा संस्कृत से सीधा चेक गीता अनुवाद (1976)",
        "summary_hi": (
            "1976 में प्राग के प्रकाशक ओदेओन ने चेक इंडोलॉजिस्ट यान फ़िलिप्स्की और यारोस्लाव वात्सेक द्वारा मूल संस्कृत से अनूदित "
            "भगवद्गीता का प्रकाशन किया।"
        ),
        "highlights": [
            "Odeon, Prague (1976): Direct Sanskrit-to-Czech translation by Jan Filipský & Jaroslav Vacek"
        ]
    },
    "FIN": {
        "name": "Republic of Finland",
        "short": "Finland",
        "era": "1910",
        "badge": "Nordic Literary Heritage",
        "title_en": "Nino Runeberg's 'Bhagavad-Gita: Herrens Sång' (Helsinki, 1910)",
        "summary_en": (
            "In 1910, Helsinki publisher G.W. Edlund released 'Bhagavad-Gita: Herrens Sång' (The Song of the Lord), translated "
            "into Swedish (one of Finland's two national languages) by Nino Runeberg—now digitized via Project Runeberg."
        ),
        "title_hi": "हेलसिंकी से प्रकाशित नीनो रूनेबर्ग की 'हेरेन्स सांग' (1910)",
        "summary_hi": (
            "1910 में हेलसिंकी के प्रकाशक जी.डब्ल्यू. एडलुंड ने नीनो रूनेबर्ग द्वारा स्वीडिश भाषा में अनूदित 'भगवद्गीता: हेरेन्स सांग' "
            "प्रकाशित की।"
        ),
        "highlights": [
            "Helsingfors / Helsinki (1910): Early Nordic edition translated by Nino Runeberg"
        ]
    },
    "LKA": {
        "name": "Democratic Socialist Republic of Sri Lanka",
        "short": "Sri Lanka",
        "era": "17th Century – Present",
        "badge": "Sinhala Literature, Tamil Gita & Temple Worship",
        "title_en": "Maha Padarang Jataka, Ramanathan's Tamil Gita & Udappu Festival",
        "summary_en": (
            "In 17th-century Sri Lanka, a Buddhist monk from Kobbekaduwa composed the 1,514-stanza Sinhala 'Maha Padarang "
            "Jataka', retelling the Mahabharata as a Jataka tale. In 1914, Sir Ponnambalam Ramanathan published an influential "
            "Tamil Gita translation and commentary, while annual Draupadi fire-walking festivals thrive at Udappu."
        ),
        "title_hi": "महा पदरंग जातक, सर रामनाथन की तमिल गीता और उदप्पु उत्सव",
        "summary_hi": (
            "17वीं शताब्दी में कैंडी के एक बौद्ध भिक्षु ने महाभारत को सिंहली 'महा पदरंग जातक' के रूप में रचा। 1914 में सर पोन्नम्बलम "
            "रामनाथन ने तमिल गीता टीका प्रकाशित की, और उदप्पु में प्रतिवर्ष द्रौपदी उत्सव मनाया जाता है।"
        ),
        "highlights": [
            "Maha Padarang Jataka (17th c.): 1,514-stanza Sinhala Buddhist retelling of the Mahabharata",
            "Sir P. Ramanathan (1914): Classic Tamil Bhagavad Gita translation & commentary"
        ]
    },
    "BRA": {
        "name": "Federative Republic of Brazil",
        "short": "Brazil",
        "era": "1924 – 1976",
        "badge": "Portuguese Editions",
        "title_en": "Huberto Rohden's 'A Sublime Canção' & Brazilian Gita Editions",
        "summary_en": (
            "Portuguese editions of the Bhagavad Gita in Brazil span esoteric, philosophical, and devotional traditions—from "
            "the first 1924 translation to Brazilian philosopher Huberto Rohden's 'Bhagavad Gita: A Sublime Canção' (1963) "
            "and the 1976 Portuguese 'Bhagavad-gita As It Is'."
        ),
        "title_hi": "ब्राज़ील में पुर्तगाली भगवद्गीता संस्करण (1924–1976)",
        "summary_hi": (
            "ब्राज़ील में 1924 के पहले अनुवाद के बाद दार्शनिक उबेर्तो रोदेन द्वारा अनूदित 'अ सब्लाइम कान्साओ' (1963) और 1976 के "
            "पुर्तगाली संस्करणों ने गीता दर्शन को प्रसारित किया।"
        ),
        "highlights": [
            "Huberto Rohden (1963): Acclaimed Brazilian philosophical Portuguese translation"
        ]
    },
    "MUS": {
        "name": "Republic of Mauritius",
        "short": "Mauritius",
        "era": "1898 – 2024",
        "badge": "Gita Mahotsav & Kreol Morisien Edition",
        "title_en": "International Gita Mahotsav & 'Bhagavad Gita Kouma Li Ete' (2024)",
        "summary_en": (
            "Mauritius hosted the International Gita Jayanti Mahotsav in February 2019 alongside a Gita Rath Yatra and "
            "established a dedicated Bhagavad Gita Centre at Vacoas (2015). On 19 April 2024, Rama Coceal launched "
            "'Bhagavad Gita Kouma Li Ete', the first translation in Kreol Morisien (Mauritian Creole)."
        ),
        "title_hi": "अंतर्राष्ट्रीय गीता महोत्सव और मॉरीशस क्रियोल अनुवाद (2024)",
        "summary_hi": (
            "फ़रवरी 2019 में मॉरीशस ने अंतर्राष्ट्रीय गीता जयंती महोत्सव की मेज़बानी की, और 19 अप्रैल 2024 को रामा कोसील द्वारा "
            "मॉरीशस क्रियोल भाषा में अनूदित 'भगवद्गीता कौमा ली एते' का विमोचन हुआ।"
        ),
        "highlights": [
            "Kreol Morisien Edition (2024): First Mauritian Creole Gita translated by Rama Coceal",
            "International Gita Mahotsav (2019) & Vacoas Gita Centre (2015)"
        ]
    },
    "MNG": {
        "name": "Mongolia",
        "short": "Mongolia",
        "era": "20th – 21st Century",
        "badge": "Mongolian Epic Translation",
        "title_en": "Professor J. Gendendaram's Mongolian Mahabharata",
        "summary_en": (
            "Renowned Mongolian Indologist Professor J. Gendendaram translated the Mahabharata, Ramayana, and ~40 classical "
            "Indian texts into Mongolian over four decades (honored by the Prime Minister of India in December 2021), "
            "complemented by Mongolian-dubbed broadcasts of the Mahabharata."
        ),
        "title_hi": "प्रोफ़ेसर जे. गेंदेन्दराम द्वारा मंगोलियाई भाषा में महाभारत अनुवाद",
        "summary_hi": (
            "मंगोलिया के वरिष्ठ विद्वान प्रोफ़ेसर गेंदेन्दराम ने चार दशकों में महाभारत, रामायण और लगभग 40 प्राचीन भारतीय ग्रंथों का "
            "मंगोलियाई भाषा में अनुवाद किया।"
        ),
        "highlights": [
            "Prof. J. Gendendaram: Translated the Mahabharata and 40+ Sanskrit classics into Mongolian"
        ]
    },
    "KOR": {
        "name": "Republic of Korea",
        "short": "South Korea",
        "era": "Late 20th Century – Present",
        "badge": "Philosophical Commentary",
        "title_en": "Ham Seok-heon's Korean Bhagavad Gita & Commentary",
        "summary_en": (
            "Korean philosopher and thinker Ham Seok-heon produced a landmark 528-page Korean translation and commentary "
            "of the Bhagavad Gita (published in the Hangil Great Books series), inspiring ongoing South Korean scholarship "
            "in Indian philosophy."
        ),
        "title_hi": "हाम सोक-हॉन की कोरियाई भगवद्गीता एवं टीका",
        "summary_hi": (
            "कोरियाई विचारक हाम सोक-हॉन ने अपनी विस्तृत टीका सहित 528 पृष्ठों की कोरियाई भगवद्गीता प्रकाशित की, जिस पर दक्षिण "
            "कोरिया में आज भी दार्शनिक शोध हो रहे हैं।"
        ),
        "highlights": [
            "Ham Seok-heon (Hangil Great Books): 528-page Korean translation with philosophical commentary"
        ]
    },
    "ISR": {
        "name": "State of Israel",
        "short": "Israel",
        "era": "2002",
        "badge": "Hebrew Classical Translation",
        "title_en": "Itamar Theodor's Hebrew Bhagavad Gita (Jerusalem, 2002)",
        "summary_en": (
            "Supported by a national fund for world classics, Carmel Publishers in Jerusalem published Itamar Theodor's "
            "direct Sanskrit-to-Hebrew translation of the Bhagavad Gita in 2002, featuring an 800-year-old South Indian "
            "bronze Krishna from the Wilfrid Israel Museum on its cover."
        ),
        "title_hi": "यरुशलम से प्रकाशित हिब्रू भगवद्गीता (2002)",
        "summary_hi": (
            "2002 में यरुशलम के कार्मेल प्रकाशन ने इतामार थियोडोर द्वारा मूल संस्कृत से हिब्रू में अनूदित भगवद्गीता प्रकाशित की, "
            "जिसके आवरण पर विल्फ़्रिड इज़राइल संग्रहालय की प्राचीन कांस्य कृष्ण प्रतिमा अंकित है।"
        ),
        "highlights": [
            "Carmel Publishers, Jerusalem (2002): Direct Sanskrit-to-Hebrew edition by Itamar Theodor"
        ]
    },
    "ZAF": {
        "name": "Republic of South Africa",
        "short": "South Africa",
        "era": "Early 20th Century",
        "badge": "Mahatma Gandhi & Tolstoy Farm",
        "title_en": "Mahatma Gandhi's Daily Gita Readings at Tolstoy Farm",
        "summary_en": (
            "During his years in Johannesburg and at Tolstoy Farm, Mahatma Gandhi made the Bhagavad Gita central to daily "
            "communal prayers alongside the Bible and Quran, laying the spiritual foundation for his later Gujarati "
            "rendering 'Anasaktiyoga' (1930)."
        ),
        "title_hi": "दक्षिण अफ़्रीका के टॉल्स्टॉय फ़ार्म में महात्मा गांधी का गीता पाठ",
        "summary_hi": (
            "जोहान्सबर्ग और टॉल्स्टॉय फ़ार्म में प्रवास के दौरान महात्मा गांधी प्रतिदिन सामूहिक प्रार्थना में भगवद्गीता का पाठ करते थे, "
            "जिसने बाद में उनके गुजराती अनुवाद 'अनासक्तियोग' (1930) की आधारशिला रखी।"
        ),
        "highlights": [
            "Tolstoy Farm, Johannesburg: Daily interfaith Gita readings led by Mahatma Gandhi"
        ]
    },
    "TTO": {
        "name": "Republic of Trinidad and Tobago",
        "short": "Trinidad & Tobago",
        "era": "1845 – Present",
        "badge": "Caribbean Diaspora & Local Edition",
        "title_en": "Indentured Heritage, Gita Mahotsav & 'A Manual for Life' (2022)",
        "summary_en": (
            "Carried to Trinidad by Indian indentured labourers between 1845 and 1917, the Bhagavad Gita remains vital "
            "through annual Gita Mahotsav celebrations and Sandra Maharajh-Shah's 2022 local illustrated edition "
            "'A Manual for Life: The New Millennium Bhagavad Gita'."
        ),
        "title_hi": "त्रिनिदाद और टोबैगो में प्रवासी भारतीय परंपरा एवं स्थानीय गीता प्रकाशन",
        "summary_hi": (
            "1845 से 1917 के बीच भारतीय प्रवासियों के साथ त्रिनिदाद पहुँची भगवद्गीता आज भी गीता महोत्सवों और 2022 में संद्रा "
            "महाराज-शाह द्वारा प्रकाशित सचित्र संस्करण के माध्यम से जीवंत है।"
        ),
        "highlights": [
            "Diaspora Heritage (1845–1917): Preserved by 147,592 Indian indentured immigrants",
            "A Manual for Life (2022): Locally illustrated Trinidadian Bhagavad Gita edition"
        ]
    },
    "IRN": {
        "name": "Islamic Republic of Iran",
        "short": "Iran & Persian World",
        "era": "1582 – 18th Century",
        "badge": "Persian Razmnama Tradition",
        "title_en": "The Persian Razmnama ('Book of Wars') & Persian Gita MSS",
        "summary_en": (
            "The Mahabharata and Bhagavad Gita entered the Persian literary world through Emperor Akbar's 1582–1586 "
            "translation bureau, producing the Razmnama ('Book of Wars') and 18th-century Persian Bhagavad Gita manuscripts "
            "(such as British Library RSPA 76, attributed to Abu al-Fazl)."
        ),
        "title_hi": "फ़ारसी 'रज़्मनामा' (युद्ध की पुस्तक) और फ़ारसी गीता पांडुलिपियाँ",
        "summary_hi": (
            "1582–1586 के बीच बादशाह अकबर के अनुवाद विभाग में महाभारत का फ़ारसी अनुवाद 'रज़्मनामा' और अबुल फ़ज़ल द्वारा "
            "अनूदित फ़ारसी भगवद्गीता पांडुलिपियाँ तैयार हुईं, जिन्होंने फ़ारसी साहित्य जगत में इस महाकाव्य को पहुँचाया।"
        ),
        "highlights": [
            "Razmnama (1582–1586): Complete Persian abridgement of all 18 Mahabharata parvas",
            "British Library RSPA 76: 18th-century Persian translation of the Bhagavad Gita"
        ]
    },
    "VNM": {
        "name": "Socialist Republic of Vietnam",
        "short": "Vietnam",
        "era": "4th – 15th Century CE",
        "badge": "Kingdom of Champa Inscriptions",
        "title_en": "Mỹ Sơn Steles & Mahabharata Scholarship in Champa",
        "summary_en": (
            "In central Vietnam, the ancient Hindu kingdom of Champa left Sanskrit and Old Cham stone inscriptions at "
            "Mỹ Sơn (such as the 731 CE stele) documenting that Champa kings were deeply versed in the Vedas, Ramayana, "
            "and Mahabharata."
        ),
        "title_hi": "चंपा राज्य के शिलालेख और वियतनाम में महाभारत परंपरा",
        "summary_hi": (
            "मध्य वियतनाम के प्राचीन हिंदू राज्य चंपा में चौथी से 15वीं शताब्दी के संस्कृत और चाम शिलालेख (मृ सोन स्तंभलेख) "
            "प्रमाणित करते हैं कि चंपा के शासक वेदों और महाभारत के गहन ज्ञाता थे।"
        ),
        "highlights": [
            "Mỹ Sơn Temple Complex: Sanskrit & Old Cham steles reflecting epic royal culture"
        ]
    },
    "PAK": {
        "name": "Islamic Republic of Pakistan",
        "short": "Pakistan",
        "era": "6th – 10th Century CE / Epic Tradition",
        "badge": "Sacred Epic Geography",
        "title_en": "Katas Raj Temples & the Yaksha Prashna Tradition",
        "summary_en": (
            "Located in Punjab's Salt Range (Chakwal district), the Katas Raj temple complex (6th–10th centuries) surrounds "
            "a sacred pond where epic tradition holds the Pandavas spent part of their exile and Yudhishthira answered "
            "the Yaksha Prashna of the Mahabharata."
        ),
        "title_hi": "कटासराज मंदिर समूह और पांडवों के यक्ष प्रश्न की परंपरा",
        "summary_hi": (
            "पंजाब की साल्ट रेंज में स्थित छठी से दसवीं शताब्दी का कटासराज मंदिर समूह उस पवित्र सरोवर के चारों ओर बना है, "
            "जहाँ परंपरा के अनुसार वनवास के दौरान युधिष्ठिर ने यक्ष के प्रश्नों के उत्तर दिए थे।"
        ),
        "highlights": [
            "Katas Raj, Chakwal: 6th–10th century temples tied to the Pandavas' exile & Yaksha Prashna"
        ]
    }
}

# ------------------------------------------------------------------ flag palettes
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
ISO2 = {
    "IND": "IN", "KHM": "KH", "LAO": "LA", "IDN": "ID", "NPL": "NP", "MYS": "MY", "FRA": "FR",
    "GBR": "GB", "NLD": "NL", "DEU": "DE", "USA": "US", "CAN": "CA", "AUS": "AU", "ITA": "IT",
    "THA": "TH", "RUS": "RU", "JPN": "JP", "CHN": "CN", "SGP": "SG", "POL": "PL", "CZE": "CZ",
    "FIN": "FI", "LKA": "LK", "BRA": "BR", "MUS": "MU", "MNG": "MN", "KOR": "KR", "ISR": "IL",
    "ZAF": "ZA", "TTO": "TT", "IRN": "IR", "VNM": "VN", "PAK": "PK",
}
FALLBACK = ["#E0A526", "#FFFFFF"]


def palette(iso):
    return FLAGS.get(iso, FALLBACK)


def emoji_flag(iso):
    c = ISO2.get(iso)
    return "".join(chr(0x1F1E6 + ord(ch) - 65) for ch in c) if c else "🕉️"


def stripes(colors, direction="90deg"):
    k = len(colors)
    parts = [f"{c} {i * 100 / k:.2f}% {(i + 1) * 100 / k:.2f}%" for i, c in enumerate(colors)]
    return f"linear-gradient({direction},{','.join(parts)})"


def luminance(hex_):
    h = hex_.lstrip("#")
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def accent(colors):
    """Pick the highest-contrast flag color against the dark indigo plate (#101840)."""
    bg_lum = luminance("#101840")
    candidates = [c for c in colors if luminance(c) < 0.90] or colors
    best = max(candidates, key=lambda c: (luminance(c) + 0.05) / (bg_lum + 0.05))
    return best if (luminance(best) + 0.05) / (bg_lum + 0.05) >= 3.2 else "#F6D365"


def compact(s):
    return "".join(line.strip() for line in s.splitlines())


# ------------------------------------------------------------------ state
ss = st.session_state
ss.setdefault("selected_iso", None)
ss.setdefault("map_nonce", 0)
ISOS = list(COUNTRIES)

# ------------------------------------------------------------------ styling
per_country_css = "".join(
    f".st-key-go_{iso} button{{background:{stripes(palette(iso), '180deg')} left center/6px 100% no-repeat,"
    f"rgba(255,255,255,.045) !important;padding-left:1.1rem !important;}}"
    for iso in ISOS
)

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700;9..144,800&family=Figtree:wght@400;500;600&family=Noto+Serif+Devanagari:wght@400;600&display=swap');

:root{
  --ink:#0A1030; --ink-2:#111A42; --land:#1A2552; --paper:#F3EEE2; --muted:#A8B0D0;
  --line:rgba(243,238,226,.14);
}
.stApp{
  background:
    radial-gradient(1100px 520px at 12% -8%, rgba(70,90,200,.28), transparent 60%),
    radial-gradient(900px 480px at 100% 0%, rgba(214,120,60,.14), transparent 60%),
    var(--ink);
  color:var(--paper);
  font-family:'Figtree',sans-serif;
}
#MainMenu, footer, header{visibility:hidden;}
.block-container{max-width:1360px;padding-top:1.5rem !important;padding-bottom:2.5rem !important;}

/* ---------- masthead ---------- */
.mast{
  display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:1rem;margin-bottom:.9rem;
  animation:mapEntrance .7s cubic-bezier(.16,1,.3,1) both;
}
.mast h1{
  font-family:'Fraunces',serif;font-weight:800;font-size:clamp(2rem,4.4vw,3.5rem);
  line-height:1.04;margin:0;letter-spacing:-.01em;color:var(--paper);
}
.mast p{margin:.55rem 0 0;color:var(--muted);font-size:1.05rem;max-width:50ch;}
.mast .count{
  font-family:'Fraunces',serif;font-size:clamp(2.5rem,5.5vw,4.3rem);font-weight:800;line-height:.9;
  color:var(--paper);text-align:right;
}
.mast .count small{display:block;font-family:'Figtree',sans-serif;font-weight:500;font-size:.95rem;color:var(--muted);margin-top:.3rem;}

/* ---------- map frame & entrance ---------- */
@keyframes mapEntrance{
  0%{opacity:0;transform:perspective(1200px) translateZ(-140px) scale(.94);filter:blur(6px);}
  100%{opacity:1;transform:perspective(1200px) translateZ(0) scale(1);filter:blur(0);}
}
div[data-testid="stPlotlyChart"]{
  border:1px solid var(--line);border-radius:18px;overflow:hidden;
  background:linear-gradient(180deg,#0E1740,#0A1030);
  box-shadow:0 30px 70px rgba(2,4,20,.55);
  animation:mapEntrance .75s cubic-bezier(.16,1,.3,1) both;
}
.browse-title{font-family:'Fraunces',serif;font-size:1.35rem;font-weight:700;margin:1.7rem 0 .2rem;}
.browse-sub{color:var(--muted);margin:0 0 .9rem;font-size:.95rem;}

/* ---------- buttons ---------- */
div.stButton > button{
  width:100%;color:var(--paper);font-family:'Figtree',sans-serif;font-weight:600;font-size:.92rem;
  border:1px solid var(--line);border-radius:10px;padding:.65rem .8rem;text-align:left;
  background:rgba(255,255,255,.045);transition:border-color .18s,background-color .18s,transform .15s;
}
div.stButton > button:hover{border-color:rgba(243,238,226,.55);color:#fff;transform:translateY(-1px);}
div.stButton > button:focus-visible{outline:2px solid #fff;outline-offset:2px;}
div[class*="st-key-nav_"] button{
  text-align:center;border-radius:999px;font-size:1rem;padding:.7rem 1.3rem;
}

/* ---------- 3D anamorphic detail plate ---------- */
@keyframes unfurl{
  from{transform:scaleY(0);}
  to{transform:scaleY(1);}
}
@keyframes anamorphicPlate{
  0%{
    opacity:0;
    transform:perspective(1200px) rotateX(22deg) rotateY(-8deg) translateZ(-220px) scale(.82);
    filter:blur(10px);
  }
  60%{
    opacity:1;
    transform:perspective(1200px) rotateX(-2deg) rotateY(1deg) translateZ(16px) scale(1.01);
    filter:blur(0);
  }
  100%{
    opacity:1;
    transform:perspective(1200px) rotateX(0deg) rotateY(0deg) translateZ(0) scale(1);
    filter:blur(0);
  }
}
@keyframes anamorphicRise{
  0%{
    opacity:0;
    transform:perspective(900px) translateY(28px) rotateX(14deg);
  }
  100%{
    opacity:1;
    transform:perspective(900px) translateY(0) rotateX(0deg);
  }
}

.plate{
  position:relative;display:grid;grid-template-columns:18px 1fr;margin-top:.9rem;
  border:1px solid var(--line);border-radius:18px;overflow:hidden;
  background:linear-gradient(160deg,#141E4C 0%,#0C1236 100%);
  box-shadow:0 34px 80px rgba(2,4,20,.65);
  animation:anamorphicPlate .9s cubic-bezier(.16,1,.3,1) both;
}
.plate-flag{
  background:var(--stripe-v);transform-origin:top;
  animation:unfurl .85s cubic-bezier(.2,.8,.2,1) .1s both;
  box-shadow:inset -1px 0 0 rgba(255,255,255,.18);
}
.plate-main{padding:2.2rem clamp(1.2rem,3.4vw,3rem) 2.4rem;}

.tags{
  display:flex;flex-wrap:wrap;align-items:center;gap:.6rem 1rem;margin-bottom:1rem;
  animation:anamorphicRise .75s ease-out .15s both;
}
.tag{border:1.5px solid var(--accent);color:var(--accent);padding:.28rem .85rem;border-radius:999px;font-weight:600;font-size:.9rem;}
.era{color:var(--muted);font-size:.98rem;}

.name{
  font-family:'Fraunces',serif;font-weight:800;line-height:1.05;margin:0 0 .5rem;
  font-size:clamp(2.1rem,4.8vw,4rem);letter-spacing:-.015em;color:var(--paper);
  display:flex;align-items:center;gap:.9rem;flex-wrap:wrap;
  animation:anamorphicRise .8s cubic-bezier(.16,1,.3,1) .22s both;
}
.name .fe{font-size:.82em;line-height:1;}
.rule{
  height:6px;width:min(240px,50%);border-radius:3px;background:var(--stripe-h);margin:.2rem 0 1.1rem;
  box-shadow:0 0 0 1px rgba(255,255,255,.16);
  animation:anamorphicRise .8s ease-out .28s both;
}
.work{
  font-family:'Fraunces',serif;font-weight:500;font-size:clamp(1.15rem,2vw,1.5rem);
  color:#E6E0D2;margin:0 0 1.6rem;max-width:64ch;line-height:1.35;
  animation:anamorphicRise .8s ease-out .34s both;
}

.texts{
  display:grid;grid-template-columns:1fr 1fr;gap:1.2rem;
  animation:anamorphicRise .85s ease-out .42s both;
}
@media (max-width:860px){.texts{grid-template-columns:1fr;}}
.col{background:rgba(255,255,255,.04);border:1px solid var(--line);border-radius:14px;padding:1.25rem 1.4rem;}
.col h3{margin:0 0 .6rem;font-size:.95rem;font-weight:600;color:var(--accent);text-transform:uppercase;letter-spacing:.06em;}
.col h4{margin:0 0 .6rem;font-family:'Noto Serif Devanagari',serif;font-size:1.08rem;font-weight:600;color:var(--paper);}
.col p{margin:0;font-size:1.04rem;line-height:1.72;color:#ECE6D8;max-width:68ch;}
.col.hi{background:rgba(255,255,255,.065);}
.col.hi p{font-family:'Noto Serif Devanagari',serif;line-height:1.95;font-size:1.03rem;}

.evidence{
  margin-top:1.5rem;padding-top:1.2rem;border-top:1px solid var(--line);
  animation:anamorphicRise .85s ease-out .52s both;
}
.evidence h3{margin:0 0 .75rem;font-family:'Fraunces',serif;font-size:1.25rem;font-weight:700;}
.evidence ul{list-style:none;margin:0;padding:0;display:grid;gap:.55rem;}
.evidence li{position:relative;padding-left:1.4rem;color:#E4DECF;line-height:1.55;font-size:1rem;}
.evidence li::before{
  content:"";position:absolute;left:0;top:.55em;width:.62rem;height:.62rem;border-radius:50%;
  background:var(--accent);box-shadow:0 0 0 3px rgba(255,255,255,.08);
}

@media (prefers-reduced-motion:reduce){
  .plate,.plate-flag,.tags,.name,.rule,.work,.texts,.evidence,.mast,div[data-testid="stPlotlyChart"]{animation:none !important;}
}
</style>
""",
    unsafe_allow_html=True,
)
st.markdown(f"<style>{per_country_css}</style>", unsafe_allow_html=True)


def go_to(iso):
    ss.selected_iso = iso
    st.rerun()


# ------------------------------------------------------------------ VIEW 1: the map
if ss.selected_iso is None:
    st.markdown(
        compact(
            f"""
        <div class="mast">
          <div>
            <h1>The Gita &amp; Mahabharata, around the world</h1>
            <p>Every coloured country wears its own national flag palette. Tap any highlighted region—or pick a country below—to reveal its story.</p>
          </div>
          <div class="count">{len(COUNTRIES)}<small>countries documented</small></div>
        </div>
        """
        ),
        unsafe_allow_html=True,
    )

    fills = [palette(i)[0] for i in ISOS]
    edges = [palette(i)[1] if len(palette(i)) > 1 else palette(i)[0] for i in ISOS]
    n = len(ISOS)
    scale = []
    for k, c in enumerate(fills):
        scale += [[k / n, c], [(k + 1) / n, c]]

    fig = go.Figure(
        go.Choropleth(
            locations=ISOS,
            z=[k + 0.5 for k in range(n)],
            zmin=0,
            zmax=n,
            colorscale=scale,
            showscale=False,
            text=[COUNTRIES[i]["short"] for i in ISOS],
            customdata=[[COUNTRIES[i]["badge"], COUNTRIES[i]["era"]] for i in ISOS],
            hovertemplate="<b>%{text}</b><br>%{customdata[0]}<br>%{customdata[1]}<extra></extra>",
            marker=dict(line=dict(color=edges, width=1.4)),
            hoverlabel=dict(
                bgcolor="#0A1030",
                bordercolor="rgba(243,238,226,0.4)",
                font=dict(color="#F3EEE2", family="Figtree, sans-serif", size=14),
            ),
            selected=dict(marker=dict(opacity=1)),
            unselected=dict(marker=dict(opacity=1)),
        )
    )
    fig.update_layout(
        margin=dict(l=0, r=0, t=0, b=0),
        height=580,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        dragmode="pan",
        geo=dict(
            bgcolor="rgba(0,0,0,0)",
            projection_type="natural earth",
            lataxis_range=[-56, 84],
            showframe=False,
            showcoastlines=False,
            showland=True,
            landcolor="#1A2552",
            showocean=True,
            oceancolor="#0A1030",
            showcountries=True,
            countrycolor="rgba(243,238,226,.12)",
            showlakes=False,
        ),
    )

    event = st.plotly_chart(
        fig,
        use_container_width=True,
        theme=None,
        key=f"map_{ss.map_nonce}",
        on_select="rerun",
        selection_mode="points",
        config={"displayModeBar": False, "scrollZoom": True},
    )
    pts = event.selection.points if event and event.selection else []
    if pts and pts[0].get("location") in COUNTRIES:
        go_to(pts[0]["location"])

    st.markdown(
        '<div class="browse-title">Can’t tap a smaller country on the map?</div>'
        '<div class="browse-sub">Select any of the 33 countries directly below.</div>',
        unsafe_allow_html=True,
    )
    per_row = 6
    for start in range(0, len(ISOS), per_row):
        cols = st.columns(per_row)
        for col, iso in zip(cols, ISOS[start:start + per_row]):
            with col:
                if st.button(f"{emoji_flag(iso)}  {COUNTRIES[iso]['short']}", key=f"go_{iso}"):
                    go_to(iso)

# ------------------------------------------------------------------ VIEW 2: country plate
else:
    iso = ss.selected_iso
    d = COUNTRIES[iso]
    pal = palette(iso)
    idx = ISOS.index(iso)

    left, _, mid, right = st.columns([1.4, 2.5, 1.2, 1.2])
    with left:
        if st.button("←  Back to the map", key="nav_back"):
            ss.selected_iso = None
            ss.map_nonce += 1
            st.rerun()
    with mid:
        if st.button("‹  Previous", key="nav_prev"):
            go_to(ISOS[(idx - 1) % len(ISOS)])
    with right:
        if st.button("Next  ›", key="nav_next"):
            go_to(ISOS[(idx + 1) % len(ISOS)])

    items = "".join(f"<li>{H.escape(x)}</li>" for x in d["highlights"])
    st.markdown(
        compact(
            f"""
        <div class="plate" style="--stripe-v:{stripes(pal, '180deg')};--stripe-h:{stripes(pal)};--accent:{accent(pal)};">
          <div class="plate-flag"></div>
          <div class="plate-main">
            <div class="tags"><span class="tag">{H.escape(d['badge'])}</span><span class="era">{H.escape(d['era'])}</span></div>
            <h1 class="name"><span class="fe">{emoji_flag(iso)}</span>{H.escape(d['name'])}</h1>
            <div class="rule"></div>
            <p class="work">{H.escape(d['title_en'])}</p>
            <div class="texts">
              <div class="col"><h3>The story</h3><p>{H.escape(d['summary_en'])}</p></div>
              <div class="col hi"><h3>हिन्दी में</h3><h4>{H.escape(d['title_hi'])}</h4><p>{H.escape(d['summary_hi'])}</p></div>
            </div>
            <div class="evidence"><h3>Key evidence and artifacts</h3><ul>{items}</ul></div>
          </div>
        </div>
        """
        ),
        unsafe_allow_html=True,
    )
