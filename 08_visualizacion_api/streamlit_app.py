import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Proyecto 2 Big Data - CO2", layout="wide")

DATA_PATH = "/home/ec2-user/data/owid-co2-data.csv"


@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    return df[df["iso_code"].notna()]


df = load_data()

st.title("Analitica de emisiones de CO2")

years = sorted(df["year"].dropna().unique())
selected_year = st.sidebar.selectbox("Anio", years, index=len(years) - 1)

metric = st.sidebar.selectbox(
    "Metrica",
    ["co2", "co2_per_capita", "population", "primary_energy_consumption"],
)

current = df[df["year"] == selected_year].copy()

col1, col2, col3 = st.columns(3)
col1.metric("Paises", f"{current['country'].nunique():,.0f}")
col2.metric("CO2 total", f"{current['co2'].sum(skipna=True):,.2f}")
col3.metric("Poblacion", f"{current['population'].sum(skipna=True):,.0f}")

top = current.dropna(subset=[metric]).sort_values(metric, ascending=False).head(20)

fig_bar = px.bar(
    top,
    x=metric,
    y="country",
    orientation="h",
    title=f"Top 20 paises por {metric}",
)
fig_bar.update_layout(yaxis={"categoryorder": "total ascending"})
st.plotly_chart(fig_bar, use_container_width=True)

scatter = current.dropna(subset=["co2_per_capita", "population", "co2"]).copy()
fig_scatter = px.scatter(
    scatter,
    x="population",
    y="co2_per_capita",
    size="co2",
    hover_name="country",
    log_x=True,
    title="Poblacion vs CO2 per capita",
)
st.plotly_chart(fig_scatter, use_container_width=True)

st.dataframe(
    top[["country", "year", metric]].reset_index(drop=True),
    use_container_width=True,
)
