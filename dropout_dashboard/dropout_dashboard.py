import streamlit as st
import pandas as pd
import plotly.express as px
import os


st.title("🌍 Global School Dropout Rates Dashboard")


csv_file = "education.csv"


if not os.path.exists(csv_file):
    st.error(f"❌ CSV file not found: {csv_file}. Please place it in the same folder as this script.")
else:
    
    df = pd.read_csv(csv_file)

    
    st.write("Preview of raw data:")
    st.write(df.head())

    
    required_columns = ['Country Name', 'Indicator Name', 'Year', 'Value']
    missing_cols = [col for col in required_columns if col not in df.columns]
    if missing_cols:
        st.error(f"❌ Missing columns in CSV: {missing_cols}")
    else:
        
        df = df[required_columns].dropna()


        dropout_df = df[df['Indicator Name'].str.contains("dropout", case=False, na=False)]

        if dropout_df.empty:
            st.warning("⚠️ No dropout-related indicators found in your data. Check CSV content.")
        else:
        
            st.sidebar.header("Filter Data")
            countries = st.sidebar.multiselect("Select Countries", sorted(dropout_df["Country Name"].unique()))
            years = st.sidebar.slider(
                "Select Year Range",
                int(dropout_df["Year"].min()),
                int(dropout_df["Year"].max()),
                (2000, 2020)
            )

            
            filtered_df = dropout_df[
                (dropout_df["Country Name"].isin(countries) if countries else True) &
                (dropout_df["Year"].between(years[0], years[1]))
            ]

            # Main chart
            st.subheader("Dropout Rate Trends")
            if not filtered_df.empty:
                fig = px.line(
                    filtered_df,
                    x="Year",
                    y="Value",
                    color="Country Name",
                    title="School Dropout Rates Over Time"
                )
                st.plotly_chart(fig)
            else:
                st.info("Select at least one country and year range to see data.")

            # Notes
            st.markdown("📘 **Source:** World Bank Education Statistics (via Kaggle)")