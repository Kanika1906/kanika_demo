import pandas as pd
import streamlit as st
import plotly.express as px

# Load data
df = pd.read_csv("cscpopendata (1).csv")

# Preprocess dates
date_columns = [
    "InitialDateReported", "MostRecentDateReported", "DiscontinuedDate",
    "ChemicalCreatedAt", "ChemicalUpdatedAt", "ChemicalDateRemoved"
]
for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors='coerce')

# Clean data
df = df.dropna(subset=["ProductName", "ChemicalName"])
df["is_discontinued"] = df["DiscontinuedDate"].notna()
df["product_age"] = (df["MostRecentDateReported"] - df["InitialDateReported"]).dt.days

# KPIs
kpi1 = df["ProductName"].nunique()
kpi2 = df["CompanyName"].nunique()
kpi3 = df["ChemicalName"].nunique()
kpi4 = df["ChemicalName"].value_counts().idxmax()
kpi5 = df.groupby("ProductName")["ChemicalName"].nunique().mean()
kpi6 = df[df["is_discontinued"]]["ProductName"].nunique()
kpi8_min = df["InitialDateReported"].min()
kpi8_max = df["MostRecentDateReported"].max()

# Streamlit UI
st.title("California Safe Cosmetics Dashboard")

# KPIs Section
st.header("Key Performance Indicators")
col1, col2, col3 = st.columns(3)
col1.metric("Total Products", kpi1)
col2.metric("Total Companies", kpi2)
col3.metric("Total Chemicals", kpi3)
col1.metric("Top Chemical", kpi4)
col2.metric("Avg. Chemicals per Product", f"{kpi5:.2f}")
col3.metric("Discontinued Products", kpi6)
col1.metric("Earliest Report Date", str(kpi8_min.date()) if pd.notnull(kpi8_min) else "N/A")
col2.metric("Latest Report Date", str(kpi8_max.date()) if pd.notnull(kpi8_max) else "N/A")

# Line Chart: Products Over Time
st.subheader("New Products Reported Over Time")
new_products = df.groupby(df["InitialDateReported"].dt.to_period("M")).size()
new_products.index = new_products.index.to_timestamp()
fig1 = px.line(new_products, title="Products Reported by Month", labels={"value": "Count", "InitialDateReported": "Date"})
st.plotly_chart(fig1)

# Bar Chart: Discontinued Products by Year
st.subheader("Discontinued Products Per Year")
disc_year = df[df["is_discontinued"]].groupby(df["DiscontinuedDate"].dt.year).size()
fig2 = px.bar(disc_year, title="Discontinued Products by Year", labels={"value": "Count", "DiscontinuedDate": "Year"})
st.plotly_chart(fig2)

# Bar Chart: Top Categories
st.subheader("Top 10 Product Categories")
top_categories = df["PrimaryCategory"].value_counts().nlargest(10)
fig3 = px.bar(top_categories, title="Top 10 Primary Categories", labels={"index": "Category", "value": "Count"})
st.plotly_chart(fig3)

# Bar Chart: Top Companies
st.subheader("Top 10 Companies by Product Count")
top_companies = df["CompanyName"].value_counts().nlargest(10)
fig4 = px.bar(top_companies, title="Top 10 Companies", labels={"index": "Company", "value": "Product Count"})
st.plotly_chart(fig4)

# Bar Chart: Top Chemicals
st.subheader("Top 10 Chemicals by Frequency")
top_chemicals = df["ChemicalName"].value_counts().nlargest(10)
fig5 = px.bar(top_chemicals, title="Top 10 Chemicals", labels={"index": "Chemical", "value": "Count"})
st.plotly_chart(fig5)

# Treemap
st.subheader("Treemap: Categories and Subcategories")
tree_df = df.dropna(subset=["PrimaryCategory", "SubCategory"])
fig6 = px.treemap(tree_df, path=["PrimaryCategory", "SubCategory"], title="Product Category Treemap")
st.plotly_chart(fig6)

# Sunburst
st.subheader("Sunburst: Company → Product → Chemical")
sunburst_df = df.dropna(subset=["CompanyName", "ProductName", "ChemicalName"])
fig7 = px.sunburst(sunburst_df, path=["CompanyName", "ProductName", "ChemicalName"], maxdepth=3)
st.plotly_chart(fig7)

# Filterable Data Table
st.subheader("Explore Products and Chemicals")
st.dataframe(df[[
    "CompanyName", "ProductName", "ChemicalName",
    "InitialDateReported", "DiscontinuedDate"
]])
