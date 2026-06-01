import streamlit as st
import pandas as pd

st.title("Overview Dashboard")

decision_df = pd.read_csv(
    "data/customer_decisions.csv"
)

importance_df = pd.read_csv(
    "data/feature_importance.csv"
)

c1, c2, c3 = st.columns(3)

c1.metric(
    "Customers",
    len(decision_df)
)

c2.metric(
    "Average Risk",
    f"{decision_df['default_probability'].mean():.2%}"
)

c3.metric(
    "Rejected",
    (
        decision_df["decision"] == "Reject"
    ).sum()
)

st.divider()

st.subheader(
    "Risk Distribution"
)

st.bar_chart(
    decision_df["risk_band"].value_counts()
)

st.subheader(
    "Top Features"
)

st.bar_chart(
    importance_df
    .head(10)
    .set_index("feature")
)