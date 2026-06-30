import streamlit as st

def display_kpis(filtered_df):

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric(
            "💰 Total Sales",
            f"${filtered_df['Sales'].sum():,.2f}"
        )

    with col2:
        st.metric(
            "📈 Total Profit",
            f"${filtered_df['Profit'].sum():,.2f}"
        )

    with col3:
        st.metric(
            "📦 Total Quantity",
            f"{filtered_df['Quantity'].sum():,.0f}"
        )

    with col4:
        st.metric(
            "🏷️ Avg Discount",
            f"{filtered_df['Discount'].mean()*100:.2f}%"
        )

    with col5:
        profit_margin = (
            filtered_df["Profit"].sum()
            / filtered_df["Sales"].sum()
        ) * 100

        st.metric(
            "📊 Profit Margin",
            f"{profit_margin:.2f}%"
        )