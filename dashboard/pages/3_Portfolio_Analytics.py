import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Portfolio Analytics",
    layout="wide"
)

@st.cache_data
def load_decisions():
    return pd.read_csv(
        "data/customer_decisions.csv"
    )

@st.cache_data
def load_importance():
    return pd.read_csv(
        "data/feature_importance.csv"
    )

decision_df = load_decisions()

importance_df = load_importance()

st.title("Portfolio Analytics")

total_customers = len(decision_df)

avg_risk = (
    decision_df["default_probability"]
    .mean()
)

approved = (
    decision_df["decision"]
    .eq("Approve")
    .sum()
)

rejected = (
    decision_df["decision"]
    .eq("Reject")
    .sum()
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Customers",
    f"{total_customers:,}"
)

col2.metric(
    "Average Risk",
    f"{avg_risk:.2%}"
)

col3.metric(
    "Approved",
    f"{approved:,}"
)

col4.metric(
    "Rejected",
    f"{rejected:,}"
)

st.divider()

col1, col2 = st.columns(2)

with col1:

    risk_counts = (
        decision_df["risk_band"]
        .value_counts()
    )

    fig = px.bar(
        x=risk_counts.index,
        y=risk_counts.values,
        title="Risk Band Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    decision_counts = (
        decision_df["decision"]
        .value_counts()
    )

    fig = px.bar(
        x=decision_counts.index,
        y=decision_counts.values,
        title="Decision Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

top_features = (
    importance_df
    .head(15)
)

fig = px.bar(
    top_features,
    x="feature",
    y="importance",
    title="Top 15 Important Features"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader(
    "Portfolio Summary"
)

st.info(
    f"""
    Total Customers: {total_customers:,}

    Average Default Probability: {avg_risk:.2%}

    Approved Customers: {approved:,}

    Rejected Customers: {rejected:,}
    """
)