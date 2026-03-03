import streamlit as st
import pandas as pd
import plotly.express as px

# Title
st.title("🌍 Global School Dropout Rates Dashboard")

# Load data
df = pd.read_csv("education.csv")

# Clean and select relevant columns
columns_to_use = ['Country Name', 'Indicator Name', 'Year', 'Value']
df = df[columns_to_use].dropna()

# Filter for dropout-related indicators
dropout_df = df[df['Indicator Name'].str.contains("dropout", case=False)]

# Sidebar filters
st.sidebar.header("Filter Data")
countries = st.sidebar.multiselect("Select Countries", dropout_df["Country Name"].unique())
years = st.sidebar.slider("Select Year Range", int(dropout_df["Year"].min()), int(dropout_df["Year"].max()), (2000, 2020))

# Apply filters
filtered_df = dropout_df[
    (dropout_df["Country Name"].isin(countries) if countries else True) &
    (dropout_df["Year"].between(years[0], years[1]))
]

# Main chart
st.subheader("Dropout Rate Trends")
if not filtered_df.empty:
    fig = px.line(filtered_df, x="Year", y="Value", color="Country Name",
                  title="School Dropout Rates Over Time")
    st.plotly_chart(fig)
else:
    st.info("Select a country to see data.")

# Notes
st.markdown("📘 **Source:** World Bank Education Statistics (via Kaggle)")