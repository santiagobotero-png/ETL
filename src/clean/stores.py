import pandas as pd


def clean_stores(df):
    """
    Perfila y limpia el DataFrame de tiendas.
    """
    df = df.copy()

    print("\n=== Cleaning: Stores ===")
    print("Dimensiones:", df.shape)
    df.info()

    print("\nValores nulos:")
    print(df.isnull().sum())

    print("\nDuplicados:")
    print(df.duplicated().sum())

    df = df.drop_duplicates()

    return df