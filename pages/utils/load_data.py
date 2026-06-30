from pathlib import Path

import pandas as pd
import streamlit as st


@st.cache_data
def load_data():
    base_dir = Path(__file__).resolve().parents[2]
    data_path = base_dir / "data" / "Cleaned_SampleSuperstore.csv"
    df = pd.read_csv(data_path)
    return df