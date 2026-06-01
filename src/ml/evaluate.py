import joblib
import pandas as pd

from sklearn.metrics import (
    roc_auc_score,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    average_precision_score
)

from sklearn.model_selection import train_test_split

from src.data.loader import load_data
from src.data.preprocessor import (
    split_features_target,
    get_categorical_columns,
    encode_train_test
)

from src.utils.config import (
    DATA_PATH,
    TARGET_COLUMN,
    ID_COLUMN,
    MODEL_PATH
)

df = load_data(DATA_PATH)

X, y = split_features_target(
    df,
    TARGET_COLUMN,
    ID_COLUMN
)

categorical_cols = get_categorical_columns(X)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

X_train, X_test, _ = encode_train_test(
    X_train,
    X_test,
    categorical_cols
)

model = joblib.load(MODEL_PATH)

y_prob = model.predict_proba(X_test)[:, 1]

y_pred = (y_prob >= 0.5).astype(int)

print("\nModel Evaluation\n")

print("ROC-AUC:", roc_auc_score(y_test, y_prob))
print("PR-AUC:", average_precision_score(y_test, y_prob))
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall:", recall_score(y_test, y_pred))
print("F1:", f1_score(y_test, y_pred))