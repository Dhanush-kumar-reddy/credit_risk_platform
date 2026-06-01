import os
import joblib

from lightgbm import LGBMClassifier

from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score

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
from src.utils.logger import logger

print("Loading Dataset...")

df = load_data(DATA_PATH)

logger.info("Dataset Loaded")

print("Dataset Loaded")
print("Shape:", df.shape)

X, y = split_features_target(
    df,
    TARGET_COLUMN,
    ID_COLUMN
)

categorical_cols = get_categorical_columns(X)

print("Categorical Columns:", len(categorical_cols))

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

X_train, X_test, encoders = encode_train_test(
    X_train,
    X_test,
    categorical_cols
)

neg = (y_train == 0).sum()
pos = (y_train == 1).sum()

scale_pos_weight = neg / pos

print("Scale Pos Weight:", scale_pos_weight)

model = LGBMClassifier(
    objective="binary",
    n_estimators=1000,
    learning_rate=0.03,
    num_leaves=64,
    max_depth=8,
    subsample=0.8,
    colsample_bytree=0.8,
    min_child_samples=50,
    scale_pos_weight=scale_pos_weight,
    random_state=42,
    n_jobs=-1
)

logger.info("Training Started")
print("Training Model...")

model.fit(
    X_train,
    y_train
)

preds = model.predict_proba(
    X_test
)[:, 1]

auc = roc_auc_score(
    y_test,
    preds
)

print()
print("ROC-AUC:", auc)

os.makedirs("models", exist_ok=True)

joblib.dump(
    model,
    MODEL_PATH
)

joblib.dump(
    encoders,
    "models/encoders.pkl"
)

joblib.dump(
    categorical_cols,
    "models/categorical_cols.pkl"
)

logger.info("Model Saved")
print()
print("Model Saved")
print("Encoders Saved")
print("Categorical Columns Saved")