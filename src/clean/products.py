import pandas as pd


def clean_products(df):
    """
    Perfila y limpia el DataFrame de productos.
    """
    df = df.copy()

    # ==========================
    # PERFILAMIENTO
    # ==========================

    print("\n=== Cleaning: Products ===")
    print("Dimensiones:", df.shape)
    df.info()

    print("\nValores nulos:")
    print(df.isnull().sum())

    print("\nDuplicados:")
    print(df.duplicated().sum())

    # ==========================
    # LIMPIEZA
    # ==========================

    df = df.drop_duplicates()

    return df