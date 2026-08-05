import pandas as pd

def extract_sales_bogota(path):
    """
    Extrae el archivo sales_bogota.json y lo carga en un DataFrame.
    """
    return pd.read_json(path)