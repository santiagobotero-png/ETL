import pandas as pd

def extract_products(path):
    """
    Extrae el archivo products.csv y lo carga en un DataFrame.
    """
    return pd.read_csv(path)