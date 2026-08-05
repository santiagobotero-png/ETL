import pandas as pd

def extract_monthly_targets(path):
    """
    Extrae el archivo monthly_targets.csv y lo carga en un DataFrame.
    """
    df = pd.read_csv(path)
    return df   

