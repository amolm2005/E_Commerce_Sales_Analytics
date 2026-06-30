
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

st.title("📊 Detailed Analysis")

@st.cache_data
def load_data():
    base_dir = Path(__file__).resolve().parent.parent
    csv_path = base_dir / "data" / "Cleaned_SampleSuperstore.csv"
    return pd.read_csv(csv_path, encoding="latin1")

try:
    df = load_data()
except Exception as e:
    st.error(f"Failed to load dataset: {e}")
    st.stop()

if df.empty:
    st.error("Dataset is empty.")
    st.stop()

if "Order Date" in df.columns:
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

st.sidebar.header("Filters")

def multi(col):
    return st.sidebar.multiselect(col, sorted(df[col].dropna().unique()), default=sorted(df[col].dropna().unique()))

region = multi("Region")
segment = multi("Segment")
ship_mode = multi("Ship Mode")

filtered_df = df[
    df["Region"].isin(region)
    & df["Segment"].isin(segment)
    & df["Ship Mode"].isin(ship_mode)
]

if filtered_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()

c1,c2,c3,c4 = st.columns(4)
c1.metric("Total Sales", f"${filtered_df['Sales'].sum():,.2f}")
c2.metric("Total Profit", f"${filtered_df['Profit'].sum():,.2f}")
c3.metric("Orders", len(filtered_df))
c4.metric("Avg Discount", f"{filtered_df['Discount'].mean()*100:.1f}%")

st.divider()

col1,col2=st.columns(2)
with col1:
    fig=px.scatter(filtered_df,x="Sales",y="Profit",color="Category",size="Quantity",title="Sales vs Profit")
    st.plotly_chart(fig,use_container_width=True)
with col2:
    sales_cat=filtered_df.groupby("Category",as_index=False)["Sales"].sum()
    fig=px.bar(sales_cat,x="Category",y="Sales",color="Category",title="Sales by Category")
    st.plotly_chart(fig,use_container_width=True)

col3,col4=st.columns(2)
with col3:
    sub=filtered_df.groupby("Sub-Category",as_index=False)["Profit"].sum()
    fig=px.bar(sub,x="Sub-Category",y="Profit",color="Profit",title="Profit by Sub-Category")
    st.plotly_chart(fig,use_container_width=True)
with col4:
    state=filtered_df.groupby("State",as_index=False)["Sales"].sum().sort_values("Sales",ascending=False).head(10)
    fig=px.bar(state,x="Sales",y="State",orientation="h",title="Top 10 States by Sales")
    st.plotly_chart(fig,use_container_width=True)

col5,col6=st.columns(2)
with col5:
    city=filtered_df.groupby("City",as_index=False)["Profit"].sum().sort_values("Profit",ascending=False).head(10)
    fig=px.bar(city,x="Profit",y="City",orientation="h",title="Top 10 Cities by Profit")
    st.plotly_chart(fig,use_container_width=True)

with col6:
    monthly=filtered_df.groupby(filtered_df["Order Date"].dt.to_period("M"))["Sales"].sum().reset_index()
    monthly["Order Date"]=monthly["Order Date"].astype(str)
    fig=px.line(monthly,x="Order Date",y="Sales",markers=True,title="Monthly Sales Trend")
    st.plotly_chart(fig,use_container_width=True)

col7,col8=st.columns(2)
with col7:
    fig=px.scatter(filtered_df,x="Discount",y="Profit",color="Category",title="Discount vs Profit")
    st.plotly_chart(fig,use_container_width=True)
with col8:
    fig=px.scatter(filtered_df,x="Quantity",y="Profit",color="Segment",title="Quantity vs Profit")
    st.plotly_chart(fig,use_container_width=True)

required=["Sales","Profit","Quantity","Discount"]
missing=[c for c in required if c not in filtered_df.columns]
if not missing:
    corr=filtered_df[required].corr()
    heat=go.Figure(data=go.Heatmap(
        z=corr.values,x=corr.columns,y=corr.columns,
        text=corr.round(2),texttemplate="%{text}",colorscale="Viridis"))
    st.subheader("Correlation Heatmap")
    st.plotly_chart(heat,use_container_width=True)

st.subheader("Filtered Dataset")
st.dataframe(filtered_df,use_container_width=True)

st.download_button(
    "📥 Download Filtered Data",
    filtered_df.to_csv(index=False).encode("utf-8"),
    "filtered_data.csv",
    "text/csv"
)
