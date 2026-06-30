import streamlit as st
import plotly.express as px


def display_charts(filtered_df):

    # -------- Row 1 --------
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Sales by Category")

        category_sales = (
            filtered_df.groupby("Category", as_index=False)["Sales"]
            .sum()
        )

        fig1 = px.bar(
            category_sales,
            x="Category",
            y="Sales",
            color="Category",
            text_auto=True
        )

        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        st.subheader("🌍 Profit by Region")

        region_profit = (
            filtered_df.groupby("Region", as_index=False)["Profit"]
            .sum()
        )

        fig2 = px.pie(
            region_profit,
            names="Region",
            values="Profit",
            hole=0.5
        )

        st.plotly_chart(fig2, use_container_width=True)


    # -------- Row 2 --------
    col3, col4 = st.columns(2)

    with col3:
        st.subheader("📦 Sales by Segment")

        segment_sales = (
            filtered_df.groupby("Segment", as_index=False)["Sales"]
            .sum()
        )

        fig3 = px.bar(
            segment_sales,
            x="Segment",
            y="Sales",
            color="Segment",
            text_auto=True
        )

        st.plotly_chart(fig3, use_container_width=True)

    with col4:
        st.subheader("🏆 Top 10 States by Sales")

        state_sales = (
            filtered_df.groupby("State", as_index=False)["Sales"]
            .sum()
            .sort_values(by="Sales", ascending=False)
            .head(10)
        )

        fig4 = px.bar(
            state_sales,
            x="Sales",
            y="State",
            orientation="h",
            color="Sales"
        )

        st.plotly_chart(fig4, use_container_width=True)


    # -------- Row 3 --------
    col5, col6 = st.columns(2)

    with col5:
        st.subheader("📈 Profit by Ship Mode")

        ship_profit = (
            filtered_df.groupby("Ship Mode", as_index=False)["Profit"]
            .sum()
        )

        fig5 = px.bar(
            ship_profit,
            x="Ship Mode",
            y="Profit",
            color="Ship Mode",
            text_auto=True
        )

        st.plotly_chart(fig5, use_container_width=True)

    with col6:
        st.subheader("🏅 Top 10 Sub-Categories")

        sub_sales = (
            filtered_df.groupby("Sub-Category", as_index=False)["Sales"]
            .sum()
            .sort_values(by="Sales", ascending=False)
            .head(10)
        )

        fig6 = px.bar(
            sub_sales,
            x="Sales",
            y="Sub-Category",
            orientation="h",
            color="Sales"
        )

        st.plotly_chart(fig6, use_container_width=True)