import streamlit as st
import pandas as pd
import joblib
import shap
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Customer Explainability",
    layout="wide"
)

@st.cache_data
def load_dataset():
    return pd.read_csv(
        "data/train_fe.csv"
    )

@st.cache_resource
def load_model():
    return joblib.load(
        "models/lightgbm_credit_risk.pkl"
    )

@st.cache_resource
def load_encoders():
    return joblib.load(
        "models/encoders.pkl"
    )

@st.cache_resource
def load_categorical_cols():
    return joblib.load(
        "models/categorical_cols.pkl"
    )

df = load_dataset()

model = load_model()

encoders = load_encoders()

categorical_cols = load_categorical_cols()

st.title("Customer Explainability")

customer_id = st.selectbox(
    "Select Customer",
    df["SK_ID_CURR"]
)

customer = df[
    df["SK_ID_CURR"] == customer_id
]

X = customer.drop(
    columns=[
        "TARGET",
        "SK_ID_CURR"
    ]
).copy()

for col in categorical_cols:

    encoder = encoders[col]

    X[col] = (
        X[col]
        .astype(str)
        .map(
            lambda x: (
                encoder.transform([x])[0]
                if x in encoder.classes_
                else -1
            )
        )
    )

probability = model.predict_proba(
    X
)[0][1]

st.metric(
    "Default Probability",
    f"{probability:.2%}"
)

st.divider()

st.subheader(
    "Feature Contribution Analysis"
)

explainer = shap.TreeExplainer(
    model
)

shap_values = explainer.shap_values(
    X
)

if isinstance(shap_values, list):
    shap_values = shap_values[1]

customer_shap = pd.DataFrame(
    {
        "feature": X.columns,
        "shap_value": shap_values[0]
    }
)

customer_shap["impact"] = (
    customer_shap["shap_value"]
    .abs()
)

customer_shap = (
    customer_shap
    .sort_values(
        "impact",
        ascending=False
    )
    .head(15)
)

st.subheader(
    "Top Risk Drivers"
)

st.dataframe(
    customer_shap[
        [
            "feature",
            "shap_value"
        ]
    ],
    use_container_width=True
)

st.subheader(
    "SHAP Feature Importance"
)

fig, ax = plt.subplots(
    figsize=(10, 6)
)

ax.barh(
    customer_shap["feature"],
    customer_shap["impact"]
)

ax.invert_yaxis()

st.pyplot(fig)

st.subheader(
    "Customer Information"
)

st.dataframe(
    customer.head(1),
    use_container_width=True
)