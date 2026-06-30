import streamlit as st
import pandas as pd
import plotly.express as px
from pages.utils.load_data import load_data
from pages.utils.filters import sidebar_filters
from pages.utils.kpi import display_kpis
from pages.utils.charts import display_charts



st.set_page_config(
    page_title="E-Commerce Sales Analytics",
    page_icon="📊",
    layout="wide"
)

# Load Data
df = load_data()
filtered_df = sidebar_filters(df)

# Main Page
st.title("📊 E-Commerce Sales Analytics Dashboard")
st.write("Welcome to my Data Analytics Project!")


st.subheader("📈 Key Performance Indicators")
display_kpis(filtered_df)
    
display_charts(filtered_df)

st.divider()

st.download_button(
    label="📥 Download Filtered Data",
    data=filtered_df.to_csv(index=False),
    file_name="Filtered_Sales_Data.csv",
    mime="text/csv"
)

st.divider()

st.subheader("🔍 Search by State")

search_state = st.text_input("Enter State Name")

if search_state:
    state_data = filtered_df[
        filtered_df["State"].str.contains(search_state, case=False)
    ]

    st.dataframe(state_data)
    
st.divider()

if st.checkbox("📋 Show Filtered Data"):
    st.dataframe(filtered_df, use_container_width=True)
    
    st.divider()

st.header("📊 Advanced Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Sales vs Profit")

    fig = px.scatter(
        filtered_df,
        x="Sales",
        y="Profit",
        color="Category",
        size="Quantity",
        hover_name="Sub-Category",
        title="Sales vs Profit Analysis"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🏙️ Top 10 Cities")

    city_sales = (
        filtered_df.groupby("City", as_index=False)["Sales"]
        .sum()
        .sort_values(by="Sales", ascending=False)
        .head(10)
    )

    fig = px.bar(
        city_sales,
        x="Sales",
        y="City",
        orientation="h",
        color="Sales",
        title="Top 10 Cities by Sales"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.header("💡 Business Insights")

highest_category = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .idxmax()
)

highest_region = (
    filtered_df.groupby("Region")["Profit"]
    .sum()
    .idxmax()
)

highest_segment = (
    filtered_df.groupby("Segment")["Sales"]
    .sum()
    .idxmax()
)

st.success(f"🏆 Highest Sales Category : {highest_category}")
st.success(f"🌍 Most Profitable Region : {highest_region}")
st.success(f"👥 Best Customer Segment : {highest_segment}")

st.info(f"💰 Total Sales : ${filtered_df['Sales'].sum():,.2f}")
st.info(f"📈 Total Profit : ${filtered_df['Profit'].sum():,.2f}")
st.info(f"📦 Total Quantity Sold : {filtered_df['Quantity'].sum():,.0f}")
st.info(f"📊 Profit Margin : {(filtered_df['Profit'].sum()/filtered_df['Sales'].sum())*100:.2f}%")

st.divider()

st.header("📈 Category Performance")

col1, col2 = st.columns(2)

with col1:
    category_profit = (
        filtered_df.groupby("Category", as_index=False)["Profit"]
        .sum()
    )

    fig = px.bar(
        category_profit,
        x="Category",
        y="Profit",
        color="Category",
        text_auto=True,
        title="Profit by Category"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    sub_profit = (
        filtered_df.groupby("Sub-Category", as_index=False)["Profit"]
        .sum()
        .sort_values(by="Profit", ascending=False)
        .head(10)
    )

    fig = px.bar(
        sub_profit,
        x="Profit",
        y="Sub-Category",
        orientation="h",
        color="Profit",
        title="Top 10 Profitable Sub-Categories"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.header("📋 Dashboard Summary")

summary = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Profit",
        "Total Quantity",
        "Average Discount",
        "Profit Margin"
    ],
    "Value": [
        f"${filtered_df['Sales'].sum():,.2f}",
        f"${filtered_df['Profit'].sum():,.2f}",
        f"{filtered_df['Quantity'].sum():,.0f}",
        f"{filtered_df['Discount'].mean()*100:.2f}%",
        f"{(filtered_df['Profit'].sum()/filtered_df['Sales'].sum())*100:.2f}%"
    ]
})

st.dataframe(summary, use_container_width=True)

st.markdown("---")
st.caption("Developed by Amol Mohabay King| ")