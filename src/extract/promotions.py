import pandas as pd

def extract_promotions(path):
    """
    Extrae el archivo promotions.csv y lo carga en un DataFrame.
    """
    return pd.read_csv(path)