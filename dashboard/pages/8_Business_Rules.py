import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Business Rules Engine",
    layout="wide"
)

rules_df = pd.read_csv(
    "data/business_rules.csv"
)

st.title("Business Rules Engine")

st.markdown(
    """
Automatically generated business rules derived from
model feature importance.
"""
)

st.subheader("Generated Business Rules")

st.dataframe(
    rules_df,
    use_container_width=True
)

st.subheader("Business Interpretation")

for row in rules_df.itertuples():

    st.info(
        f"{row.feature} → {row.action}"
    )

st.success(
    "Rules are generated directly from the trained model."
)