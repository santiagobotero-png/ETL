import pandas as pd


def clean_sales(df):
    """
    Perfila y limpia el DataFrame consolidado de ventas.
    """
    df = df.copy()

    print("\n=== Cleaning: Sales ===")
    print("Dimensiones:", df.shape)
    df.info()

    print("\nValores nulos:")
    print(df.isnull().sum())

    print("\nDuplicados:")
    print(df.duplicated().sum())

    # Eliminar registros duplicados
    df = df.drop_duplicates()

    return df