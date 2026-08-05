import pandas as pd


def clean_monthly_targets(df):
    """
    Perfila y limpia el DataFrame de metas mensuales.
    """
    df = df.copy()

    print("\n=== Cleaning: Monthly Targets ===")
    print("Dimensiones:", df.shape)
    df.info()

    print("\nValores nulos:")
    print(df.isnull().sum())

    print("\nDuplicados:")
    print(df.duplicated().sum())

    df = df.drop_duplicates()

    return df