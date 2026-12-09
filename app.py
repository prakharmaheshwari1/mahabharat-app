"""
Gita & Mahabharata Across the Globe  (redesigned UI)

Setup: take the big `COUNTRIES = { ... }` dictionary from your old file and save it,
unchanged, as `gita_data.py` next to this file. Then run:  streamlit run app.py
"""
import html as H
import plotly.graph_objects as go
import streamlit as st

from gita_data import COUNTRIES

st.set_page_config(
    page_title="Gita & Mahabharata Across the Globe",
    page_icon="🕉️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ------------------------------------------------------------------ flag palettes
# Each list = the country's flag colours. [0] fills the country on the map,
# [1] is its outline, and the whole list becomes the flag stripe on the detail page.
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
    """Brightest-but-colourful flag colour that stays readable on the dark page."""
    for c in colors:
        if 0.18 < luminance(c) < 0.85:
            return c
    return "#F3EEE2"


def compact(s):
    """Strip indentation so Markdown never treats the HTML as a code block."""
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
.block-container{max-width:1360px;padding-top:1.6rem !important;padding-bottom:2.5rem !important;}

/* ---------- masthead ---------- */
.mast{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:1rem;margin-bottom:.9rem;}
.mast h1{
  font-family:'Fraunces',serif;font-weight:800;font-size:clamp(2rem,4.4vw,3.6rem);
  line-height:1.02;margin:0;letter-spacing:-.01em;color:var(--paper);
}
.mast p{margin:.55rem 0 0;color:var(--muted);font-size:1.05rem;max-width:46ch;}
.mast .count{
  font-family:'Fraunces',serif;font-size:clamp(2.6rem,6vw,4.6rem);font-weight:800;line-height:.9;
  color:var(--paper);text-align:right;
}
.mast .count small{display:block;font-family:'Figtree',sans-serif;font-weight:500;font-size:.95rem;color:var(--muted);margin-top:.3rem;}

/* ---------- map frame ---------- */
div[data-testid="stPlotlyChart"]{
  border:1px solid var(--line);border-radius:18px;overflow:hidden;
  background:linear-gradient(180deg,#0E1740,#0A1030);
  box-shadow:0 30px 70px rgba(2,4,20,.55);
}
.browse-title{font-family:'Fraunces',serif;font-size:1.35rem;font-weight:700;margin:1.8rem 0 .2rem;}
.browse-sub{color:var(--muted);margin:0 0 .9rem;font-size:.95rem;}

/* ---------- buttons ---------- */
div.stButton > button{
  width:100%;color:var(--paper);font-family:'Figtree',sans-serif;font-weight:600;font-size:.92rem;
  border:1px solid var(--line);border-radius:10px;padding:.65rem .8rem;text-align:left;
  background:rgba(255,255,255,.045);transition:border-color .18s,background-color .18s;
}
div.stButton > button:hover{border-color:rgba(243,238,226,.55);color:#fff;}
div.stButton > button:focus-visible{outline:2px solid #fff;outline-offset:2px;}
.nav-btn div.stButton > button, div[class*="st-key-nav_"] button{
  text-align:center;border-radius:999px;font-size:1rem;padding:.7rem 1.3rem;
}

/* ---------- detail plate ---------- */
.plate{
  position:relative;display:grid;grid-template-columns:18px 1fr;margin-top:.9rem;
  border:1px solid var(--line);border-radius:18px;overflow:hidden;
  background:linear-gradient(160deg,#141E4C 0%,#0C1236 100%);
  box-shadow:0 34px 80px rgba(2,4,20,.6);
}
.plate-flag{background:var(--stripe-v);transform-origin:top;animation:unfurl .9s cubic-bezier(.2,.8,.2,1) both;
  box-shadow:inset -1px 0 0 rgba(255,255,255,.18);}
@keyframes unfurl{from{transform:scaleY(0);}to{transform:scaleY(1);}}
.plate-main{padding:2.2rem clamp(1.2rem,3.4vw,3rem) 2.4rem;}

.tags{display:flex;flex-wrap:wrap;align-items:center;gap:.6rem 1rem;margin-bottom:1rem;}
.tag{border:1.5px solid var(--accent);color:var(--accent);padding:.28rem .8rem;border-radius:999px;font-weight:600;font-size:.9rem;}
.era{color:var(--muted);font-size:.98rem;}

.name{
  font-family:'Fraunces',serif;font-weight:800;line-height:1.04;margin:0 0 .5rem;
  font-size:clamp(2.2rem,5vw,4.2rem);letter-spacing:-.015em;color:var(--paper);
  display:flex;align-items:center;gap:.9rem;flex-wrap:wrap;
}
.name .fe{font-size:.8em;line-height:1;}
.rule{height:6px;width:min(240px,50%);border-radius:3px;background:var(--stripe-h);margin:.2rem 0 1.1rem;
  box-shadow:0 0 0 1px rgba(255,255,255,.16);}
.work{font-family:'Fraunces',serif;font-weight:500;font-size:clamp(1.15rem,2vw,1.55rem);color:#E6E0D2;margin:0 0 1.6rem;max-width:60ch;line-height:1.35;}

.texts{display:grid;grid-template-columns:1fr 1fr;gap:1.2rem;}
@media (max-width:860px){.texts{grid-template-columns:1fr;}}
.col{background:rgba(255,255,255,.04);border:1px solid var(--line);border-radius:14px;padding:1.2rem 1.35rem;}
.col h3{margin:0 0 .6rem;font-size:.95rem;font-weight:600;color:var(--accent);}
.col h4{margin:0 0 .6rem;font-family:'Noto Serif Devanagari',serif;font-size:1.05rem;font-weight:600;color:var(--paper);}
.col p{margin:0;font-size:1.04rem;line-height:1.72;color:#ECE6D8;max-width:68ch;}
.col.hi{background:rgba(255,255,255,.065);}
.col.hi p{font-family:'Noto Serif Devanagari',serif;line-height:1.95;font-size:1.02rem;}

.evidence{margin-top:1.5rem;padding-top:1.2rem;border-top:1px solid var(--line);}
.evidence h3{margin:0 0 .7rem;font-family:'Fraunces',serif;font-size:1.25rem;font-weight:700;}
.evidence ul{list-style:none;margin:0;padding:0;display:grid;gap:.55rem;}
.evidence li{position:relative;padding-left:1.4rem;color:#E4DECF;line-height:1.55;font-size:1rem;}
.evidence li::before{content:"";position:absolute;left:0;top:.55em;width:.62rem;height:.62rem;border-radius:50%;
  background:var(--accent);box-shadow:0 0 0 3px rgba(255,255,255,.08);}

@media (prefers-reduced-motion:reduce){.plate-flag{animation:none;}}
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
            <p>Every coloured country below carries a piece of the epic. Each wears its own flag colours. Tap one to read its story.</p>
          </div>
          <div class="count">{len(COUNTRIES)}<small>countries and counting</small></div>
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
                bordercolor=fills,
                font=dict(color="#F3EEE2", family="Figtree, sans-serif", size=14),
            ),
            selected=dict(marker=dict(opacity=1)),
            unselected=dict(marker=dict(opacity=1)),
        )
    )
    fig.update_layout(
        margin=dict(l=0, r=0, t=0, b=0),
        height=590,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        dragmode=False,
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
            countrycolor="rgba(243,238,226,.10)",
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
        config={"displayModeBar": False, "scrollZoom": False},
    )
    pts = event.selection.points if event and event.selection else []
    if pts and pts[0].get("location") in COUNTRIES:
        go_to(pts[0]["location"])

    st.markdown(
        '<div class="browse-title">Can’t find a small country on the map?</div>'
        '<div class="browse-sub">Pick it from here instead.</div>',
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

    left, _, mid, right = st.columns([1.3, 2.6, 1.2, 1.2])
    with left:
        if st.button("←  Back to the map", key="nav_back"):
            ss.selected_iso = None
            ss.map_nonce += 1  # fresh chart, so the old click is not replayed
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
