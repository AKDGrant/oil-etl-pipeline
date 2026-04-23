import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Guard House Oil Monitor", layout="wide")

st.title("🛢️ Real-Time Oil & Gas Monitor")
st.write("This dashboard is powered by a Dockerized ETL Pipeline.")

# Load the clean data
df = pd.read_csv('data/clean/oil_processed.csv')
df['Datetime'] = pd.to_datetime(df['Datetime'])

# Sidebar filters
ticker = st.sidebar.selectbox("Select Commodity", df['Ticker'].unique())
filtered_df = df[df['Ticker'] == ticker]

# Layout: Metric and Chart
col1, col2 = st.columns([1, 3])

with col1:
    latest_price = filtered_df['Close'].iloc[-1]
    st.metric(label=f"Latest {ticker} Price", value=f"")
    st.write("Cleaned rows:", len(filtered_df))

with col2:
    fig = px.line(filtered_df, x='Datetime', y='Close', title=f"{ticker} Price Trend (Cleaned)")
    st.plotly_chart(fig, use_container_width=True)

st.dataframe(df.tail(10))
