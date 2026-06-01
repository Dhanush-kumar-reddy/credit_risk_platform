import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Customer Prediction",
    layout="wide"
)

@st.cache_data
def load_dataset():
    return pd.read_csv("data/train_fe.csv")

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

st.title("Customer Risk Prediction")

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

if probability < 0.30:

    risk_band = "Low Risk"

    decision = "Approve"

elif probability < 0.60:

    risk_band = "Medium Risk"

    decision = "Manual Review"

elif probability < 0.80:

    risk_band = "High Risk"

    decision = "Reject"

else:

    risk_band = "Very High Risk"

    decision = "Reject"

st.metric(
    "Default Probability",
    f"{probability:.2%}"
)

col1, col2 = st.columns(2)

with col1:

    st.subheader("Risk Band")

    st.success(risk_band)

with col2:

    st.subheader("Decision")

    st.warning(decision)

st.subheader("Customer Information")

st.dataframe(
    customer.head(1),
    use_container_width=True
)