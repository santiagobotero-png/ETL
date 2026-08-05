import pandas as pd


def clean_promotions(df):
    """
    Perfila y limpia el DataFrame de promociones.
    """
    df = df.copy()

    print("\n=== Cleaning: Promotions ===")
    print("Dimensiones:", df.shape)
    df.info()

    print("\nValores nulos:")
    print(df.isnull().sum())

    print("\nDuplicados:")
    print(df.duplicated().sum())

    df = df.drop_duplicates()

    return df