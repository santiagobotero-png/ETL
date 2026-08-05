import pandas as pd

def extract_stores(path):
    """
    Extrae el archivo stores.csv y lo carga en un DataFrame.
    """
    return pd.read_csv(path)