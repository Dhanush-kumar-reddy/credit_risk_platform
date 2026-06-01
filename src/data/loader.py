import pandas as pd


def load_data(path):

    df = pd.read_csv(path)

    print("Dataset Loaded")
    print("Shape:", df.shape)

    return df