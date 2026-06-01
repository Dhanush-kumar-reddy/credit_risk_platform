import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Model Explainability",
    layout="wide"
)

@st.cache_data
def load_importance():

    return pd.read_csv(
        "data/feature_importance.csv"
    )

importance_df = load_importance()

st.title(
    "Model Explainability"
)

st.subheader(
    "Top Features Driving Credit Risk"
)

top_features = (
    importance_df
    .head(20)
)

fig = px.bar(
    top_features,
    x="importance",
    y="feature",
    orientation="h",
    title="Top 20 Important Features"
)

fig.update_layout(
    yaxis=dict(
        categoryorder="total ascending"
    )
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader(
    "Business Interpretation"
)

st.info(
    """
EXT_SOURCE_1, EXT_SOURCE_2 and EXT_SOURCE_3 are the strongest predictors of default risk.

Payment behavior features such as average payment delay and payment ratio strongly influence risk assessment.

Credit exposure metrics including credit-income ratio and annuity-income ratio contribute significantly to model decisions.

Previous credit history and installment patterns provide important signals for default prediction.
"""
)

st.divider()

st.subheader(
    "Top 10 Features Table"
)

st.dataframe(
    importance_df.head(10),
    use_container_width=True
)