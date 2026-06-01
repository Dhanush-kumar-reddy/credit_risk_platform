import joblib
import pandas as pd


def load_model(path):

    return joblib.load(path)


def predict_customer(
    data,
    model
):

    df = pd.DataFrame(
        [data]
    )

    probability = (
        model.predict_proba(df)[0][1]
    )

    return probability