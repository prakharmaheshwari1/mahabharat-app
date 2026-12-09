import streamlit as st
import plotly.express as px
import pandas as pd

st.set_page_config(page_title="Interactive World Map", layout="wide")

# Sample country dataset (expand this with your own countries and details)
COUNTRY_DATA = {
    "IND": {
        "name": "India",
        "capital": "New Delhi",
        "continent": "Asia",
        "population": "1.44 Billion",
        "currency": "Indian Rupee (INR)",
        "highlight": "World's largest democracy and fastest-growing major economy."
    },
    "USA": {
        "name": "United States",
        "capital": "Washington, D.C.",
        "continent": "North America",
        "population": "335 Million",
        "currency": "US Dollar (USD)",
        "highlight": "Global hub for technology, finance, and entertainment."
    },
    "JPN": {
        "name": "Japan",
        "capital": "Tokyo",
        "continent": "Asia",
        "population": "124 Million",
        "currency": "Japanese Yen (JPY)",
        "highlight": "Renowned for bullet trains, robotics, and blend of tradition & tech."
    },
    "FRA": {
        "name": "France",
        "capital": "Paris",
        "continent": "Europe",
        "population": "68 Million",
        "currency": "Euro (EUR)",
        "highlight": "World's most visited tourist destination, famous for art and cuisine."
    },
    "BRA": {
        "name": "Brazil",
        "capital": "Brasília",
        "continent": "South America",
        "population": "216 Million",
        "currency": "Brazilian Real (BRL)",
        "highlight": "Home to the majority of the Amazon rainforest and Carnival."
    }
}

df = pd.DataFrame([
    {"iso_alpha": code, "Country": info["name"], "Active": 1}
    for code, info in COUNTRY_DATA.items()
])

st.title("🌍 Interactive Country Explorer")
st.caption("Tap any highlighted country on the map to view its details.")

map_col, info_col = st.columns([2, 1], gap="large")

with map_col:
    fig = px.choropleth(
        df,
        locations="iso_alpha",
        hover_name="Country",
        color="Active",
        color_continuous_scale=["#2563eb", "#2563eb"],
    )
    fig.update_layout(
        showlegend=False,
        coloraxis_showscale=False,
        margin=dict(l=0, r=0, t=0, b=0),
        height=520,
        geo=dict(
            showframe=False,
            showcoastlines=True,
            projection_type="natural earth"
        )
    )
    # Capture tap/click events
    event = st.plotly_chart(fig, use_container_width=True, on_select="rerun", selection_mode="points")

with info_col:
    selected_points = event.selection.points if event and event.selection else []
    if selected_points:
        iso_code = selected_points[0].get("location")
        country = COUNTRY_DATA.get(iso_code)
        if country:
            st.subheader(f"📍 {country['name']}")
            st.metric("Capital", country["capital"])
            st.metric("Population", country["population"])
            st.write(f"**Continent:** {country['continent']}")
            st.write(f"**Currency:** {country['currency']}")
            st.info(country["highlight"])
    else:
        st.subheader("👆 Tap a Country")
        st.write("Select any blue-highlighted country on the map to load its profile card here.")