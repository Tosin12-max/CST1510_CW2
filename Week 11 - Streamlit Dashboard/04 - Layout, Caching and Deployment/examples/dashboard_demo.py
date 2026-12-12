from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="COVID Dashboard")

DATA_FILE = Path(__file__).parent / "DATA" / "raw.csv"


@st.cache_data
def load_data():
    df = pd.read_csv(DATA_FILE)
    return df.dropna(subset=["continent", "cases"])


df = load_data()

# Sidebar: a filter
continents = sorted(df["continent"].unique())
chosen = st.sidebar.multiselect("Continent", continents, default=continents)
filtered = df[df["continent"].isin(chosen)]

st.title("COVID-19 by country")

# Columns: two metrics side by side
left, right = st.columns(2)
left.metric("Countries shown", len(filtered))
right.metric("Total cases", int(filtered["cases"].sum()))

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.bar_chart(filtered.groupby("continent")["cases"].sum())
    st.dataframe(filtered, hide_index=True)