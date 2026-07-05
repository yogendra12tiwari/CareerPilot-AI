import streamlit as st
import pandas as pd

from utils.history import load_history

st.set_page_config(
    page_title="History",
    page_icon="📜",
    layout="wide"
)

st.title("📜 Resume Analysis History")

history = load_history()

if len(history) == 0:

    st.warning("No history available.")

else:

    df = pd.DataFrame(history)

    st.dataframe(
        df,
        use_container_width=True
    )

    st.metric(
        "Total Reports",
        len(df)
    )