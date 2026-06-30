import streamlit as st

def sidebar_filters(df):
    st.sidebar.title("📊 Filters")
    st.sidebar.markdown("---")

    region = st.sidebar.multiselect(
        "Select Region",
        options=df["Region"].unique(),
        default=df["Region"].unique()
    )

    segment = st.sidebar.multiselect(
        "Select Segment",
        options=df["Segment"].unique(),
        default=df["Segment"].unique()
    )

    ship_mode = st.sidebar.multiselect(
        "Select Ship Mode",
        options=df["Ship Mode"].unique(),
        default=df["Ship Mode"].unique()
    )

    filtered_df = df[
        (df["Region"].isin(region)) &
        (df["Segment"].isin(segment)) &
        (df["Ship Mode"].isin(ship_mode))
    ]

    return filtered_df