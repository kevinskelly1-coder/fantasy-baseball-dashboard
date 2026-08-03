import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Fantasy Baseball Dashboard",
    page_icon="⚾",
    layout="wide",
)

st.title("⚾ Fantasy Baseball Dashboard")
st.write("Upload a CSV file containing your fantasy baseball roster.")

uploaded_file = st.file_uploader("Upload roster CSV", type=["csv"])

if uploaded_file is not None:
    roster = pd.read_csv(uploaded_file)

    st.subheader("Current Roster")
    st.dataframe(roster, use_container_width=True)

    st.subheader("Roster Summary")
    st.write(f"Players loaded: **{len(roster)}**")

    numeric_columns = roster.select_dtypes(include="number").columns.tolist()

    if numeric_columns:
        selected_stat = st.selectbox(
            "Choose a statistic to rank",
            numeric_columns,
        )

        ranked_roster = roster.sort_values(
            by=selected_stat,
            ascending=False,
        )

        st.dataframe(ranked_roster, use_container_width=True)
    else:
        st.info("No numeric statistical columns were found in the uploaded file.")
else:
    st.info("Upload a CSV file to begin.")
