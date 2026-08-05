import pandas as pd

def extract_sales_cali(path):
    """
    Extrae el archivo sales_cali.csv y lo carga en un DataFrame.
    """
    return pd.read_csv(path)