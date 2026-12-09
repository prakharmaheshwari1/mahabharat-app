import streamlit as st
import plotly.express as px
import pandas as pd

st.set_page_config(
    page_title="Gita & Mahabharata Across the Globe",
    page_icon="🕉️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Complete dataset extracted from your PDF (26 Countries)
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

# Session state for view switching (Map View vs. Anamorphic Detail View)
if "selected_iso" not in st.session_state:
    st.session_state.selected_iso = None

# Custom CSS with 3D Anamorphic Perspective Animations & Royal Parchment/Gold Theme
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;800&family=Plus+Jakarta+Sans:wght@400;500;600&family=Noto+Sans+Devanagari:wght@400;600&display=swap');

/* Dark cosmic background */
.stApp {
    background: radial-gradient(circle at 50% 15%, #1e1610 0%, #0b0908 75%);
    color: #f5efe6;
    font-family: 'Plus Jakarta Sans', 'Noto Sans Devanagari', sans-serif;
}

/* Hide default Streamlit chrome for tablet kiosk feel */
#MainMenu, footer, header {visibility: hidden;}
.block-container {
    padding-top: 1.4rem !important;
    padding-bottom: 1.5rem !important;
    max-width: 1320px;
}

/* Title Styling */
.epic-header {
    text-align: center;
    margin-bottom: 0.4rem;
    animation: mapZoomIn 0.7s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}
.epic-title {
    font-family: 'Cinzel', serif;
    font-size: clamp(1.6rem, 3vw, 2.5rem);
    font-weight: 800;
    background: linear-gradient(90deg, #f6d365 0%, #fda085 50%, #ffd700 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: 1.5px;
    margin-bottom: 0.2rem;
}
.epic-subtitle {
    color: #cbbba0;
    font-size: 0.98rem;
}

/* Map Enter Animation */
@keyframes mapZoomIn {
    0% {
        opacity: 0;
        transform: perspective(1200px) translateZ(-180px) scale(0.92);
        filter: blur(6px);
    }
    100% {
        opacity: 1;
        transform: perspective(1200px) translateZ(0px) scale(1);
        filter: blur(0px);
    }
}

.map-stage {
    animation: mapZoomIn 0.75s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    border-radius: 18px;
    border: 1px solid rgba(255, 215, 0, 0.22);
    background: rgba(18, 14, 11, 0.82);
    padding: 0.5rem;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.75);
}

/* 3D Anamorphic Text Emergence Keyframes */
@keyframes anamorphicEmerge {
    0% {
        opacity: 0;
        transform: perspective(1100px) rotateX(28deg) rotateY(-12deg) translateZ(-260px) scale(0.76);
        letter-spacing: 0.14em;
        filter: blur(12px);
    }
    55% {
        opacity: 0.92;
        transform: perspective(1100px) rotateX(-4deg) rotateY(2deg) translateZ(24px) scale(1.02);
        filter: blur(0px);
    }
    100% {
        opacity: 1;
        transform: perspective(1100px) rotateX(0deg) rotateY(0deg) translateZ(0px) scale(1);
        letter-spacing: normal;
        filter: blur(0px);
    }
}

@keyframes anamorphicTextRise {
    0% {
        opacity: 0;
        transform: perspective(900px) translateY(34px) rotateX(18deg);
    }
    100% {
        opacity: 1;
        transform: perspective(900px) translateY(0px) rotateX(0deg);
    }
}

@keyframes shimmerSweep {
    0% { background-position: -200% center; }
    100% { background-position: 200% center; }
}

/* Anamorphic Detail Card */
.anamorphic-card {
    background: linear-gradient(145deg, rgba(36, 26, 18, 0.96) 0%, rgba(19, 14, 10, 0.98) 100%);
    border: 1px solid rgba(255, 215, 0, 0.42);
    border-radius: 22px;
    padding: 2.2rem 2.4rem;
    margin-top: 0.6rem;
    box-shadow:
        0 30px 80px rgba(0, 0, 0, 0.85),
        inset 0 0 40px rgba(255, 193, 7, 0.08);
    transform-origin: center center;
    animation: anamorphicEmerge 0.95s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}

.card-meta-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.6rem;
    align-items: center;
    margin-bottom: 0.9rem;
    animation: anamorphicTextRise 0.8s ease-out 0.15s both;
}

.gold-pill {
    background: rgba(255, 215, 0, 0.14);
    border: 1px solid rgba(255, 215, 0, 0.45);
    color: #ffd700;
    padding: 0.3rem 0.85rem;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 600;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}

.era-pill {
    background: rgba(220, 88, 42, 0.18);
    border: 1px solid rgba(255, 140, 90, 0.4);
    color: #ffb088;
    padding: 0.3rem 0.85rem;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 600;
}

.country-hero-name {
    font-family: 'Cinzel', serif;
    font-size: clamp(1.9rem, 3.6vw, 3rem);
    font-weight: 800;
    line-height: 1.15;
    margin: 0.2rem 0 0.4rem 0;
    background: linear-gradient(90deg, #fff3c4, #ffd700, #ff9a5a, #fff3c4);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation:
        anamorphicTextRise 0.85s cubic-bezier(0.16, 1, 0.3, 1) 0.2s both,
        shimmerSweep 5s linear infinite;
}

.artifact-heading {
    font-size: 1.25rem;
    font-weight: 600;
    color: #f3dfc1;
    margin-bottom: 1.2rem;
    animation: anamorphicTextRise 0.85s ease-out 0.3s both;
}

.bilingual-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.4rem;
    margin-top: 1rem;
    animation: anamorphicTextRise 0.9s ease-out 0.42s both;
}

@media (max-width: 820px) {
    .bilingual-grid {
        grid-template-columns: 1fr;
    }
}

.lang-box {
    background: rgba(255, 255, 255, 0.03);
    border-left: 3px solid #d4af37;
    border-radius: 12px;
    padding: 1.15rem 1.3rem;
}

.lang-box-hi {
    border-left: 3px solid #ff7b39;
    font-family: 'Noto Sans Devanagari', sans-serif;
}

.lang-label {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: #d4af37;
    font-weight: 700;
    margin-bottom: 0.45rem;
}

.lang-box-hi .lang-label {
    color: #ff9966;
}

.story-body {
    font-size: 1.03rem;
    line-height: 1.7;
    color: #efe6d8;
    margin: 0;
}

.highlights-box {
    margin-top: 1.4rem;
    padding: 1rem 1.3rem;
    border-radius: 14px;
    background: rgba(255, 215, 0, 0.06);
    border: 1px solid rgba(255, 215, 0, 0.22);
    animation: anamorphicTextRise 0.9s ease-out 0.55s both;
}

.highlights-title {
    font-size: 0.82rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: #ffd700;
    font-weight: 700;
    margin-bottom: 0.5rem;
}

.highlight-item {
    color: #e8dcc8;
    font-size: 0.96rem;
    margin: 0.3rem 0;
}

/* Tablet-friendly Back Button */
div.stButton > button {
    background: linear-gradient(135deg, #d4af37 0%, #aa771c 100%);
    color: #120d08;
    font-weight: 700;
    font-size: 1rem;
    border: none;
    border-radius: 999px;
    padding: 0.6rem 1.5rem;
    box-shadow: 0 8px 24px rgba(212, 175, 55, 0.35);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
div.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 28px rgba(255, 215, 0, 0.5);
    color: #000000;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------------------------
# VIEW 1: INTERACTIVE WORLD MAP (Map disappears as soon as a country is tapped)
# -------------------------------------------------------------------------
if st.session_state.selected_iso is None:
    st.markdown("""
    <div class="epic-header">
        <div class="epic-title">🕉️ Presence of the Gita & Mahabharata Across the World</div>
        <div class="epic-subtitle">Tap any highlighted golden region on the map to reveal its historical legacy</div>
    </div>
    """, unsafe_allow_html=True)

    df = pd.DataFrame([
        {
            "iso_alpha": code,
            "Country": info["name"],
            "Era": info["era"],
            "Heritage": info["badge"],
            "Value": 1
        }
        for code, info in COUNTRIES.items()
    ])

    fig = px.choropleth(
        df,
        locations="iso_alpha",
        hover_name="Country",
        hover_data={"iso_alpha": False, "Value": False, "Era": True, "Heritage": True},
        color="Value",
        color_continuous_scale=["#e09f3e", "#ffd166"],
    )

    fig.update_traces(
        marker_line_color="#1a120b",
        marker_line_width=0.9,
        hovertemplate="<b>%{hovertext}</b><br>Era: %{customdata[1]}<br>%{customdata[2]}<extra></extra>"
    )

    fig.update_layout(
        showlegend=False,
        coloraxis_showscale=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=0, t=0, b=0),
        height=560,
        geo=dict(
            bgcolor="rgba(0,0,0,0)",
            showframe=False,
            showcoastlines=True,
            coastlinecolor="rgba(255, 215, 0, 0.25)",
            showland=True,
            landcolor="#241e1a",
            showocean=True,
            oceancolor="#0e0c0a",
            showcountries=True,
            countrycolor="rgba(255, 255, 255, 0.12)",
            projection_type="natural earth"
        )
    )

    st.markdown('<div class="map-stage">', unsafe_allow_html=True)
    event = st.plotly_chart(
        fig,
        use_container_width=True,
        on_select="rerun",
        selection_mode="points",
        config={"displayModeBar": False, "scrollZoom": True}
    )
    st.markdown('</div>', unsafe_allow_html=True)

    # Detect tap/click on any highlighted country -> transition out of map
    selected_points = event.selection.points if event and event.selection else []
    if selected_points:
        clicked_iso = selected_points[0].get("location")
        if clicked_iso in COUNTRIES:
            st.session_state.selected_iso = clicked_iso
            st.rerun()

# -------------------------------------------------------------------------
# VIEW 2: MAP EXITS -> 3D ANAMORPHIC TEXT EMERGES
# -------------------------------------------------------------------------
else:
    iso = st.session_state.selected_iso
    data = COUNTRIES[iso]

    top_left, top_right = st.columns([1, 3])
    with top_left:
        if st.button("← Back to World Map"):
            st.session_state.selected_iso = None
            st.rerun()

    highlights_html = "".join(
        f'<div class="highlight-item">✦ {item}</div>' for item in data["highlights"]
    )

    st.markdown(f"""
    <div class="anamorphic-card">
        <div class="card-meta-row">
            <span class="gold-pill">🕉️ {data['badge']}</span>
            <span class="era-pill">⏳ {data['era']}</span>
        </div>
        <div class="country-hero-name">{data['name']}</div>
        <div class="artifact-heading">{data['title_en']}</div>
        <div class="bilingual-grid">
            <div class="lang-box">
                <div class="lang-label">Historical Record (English)</div>
                <p class="story-body">{data['summary_en']}</p>
            </div>
            <div class="lang-box lang-box-hi">
                <div class="lang-label">ऐतिहासिक विवरण (हिन्दी) — {data['title_hi']}</div>
                <p class="story-body">{data['summary_hi']}</p>
            </div>
        </div>
        <div class="highlights-box">
            <div class="highlights-title">Key Evidence & Artifacts</div>
            {highlights_html}
        </div>
    </div>
    """, unsafe_allow_html=True)
