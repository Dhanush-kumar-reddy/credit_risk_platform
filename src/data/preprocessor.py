from sklearn.preprocessing import LabelEncoder


def split_features_target(
    df,
    target_column,
    id_column
):

    X = df.drop(
        columns=[
            target_column,
            id_column
        ]
    )

    y = df[target_column]

    return X, y


def get_categorical_columns(X):

    return (
        X.select_dtypes(
            include=["object"]
        )
        .columns
        .tolist()
    )


def encode_train_test(
    X_train,
    X_test,
    categorical_cols
):

    encoders = {}

    for col in categorical_cols:

        encoder = LabelEncoder()

        X_train[col] = encoder.fit_transform(
            X_train[col].astype(str)
        )

        X_test[col] = encoder.transform(
            X_test[col].astype(str)
        )

        encoders[col] = encoder

    return (
        X_train,
        X_test,
        encoders
    )