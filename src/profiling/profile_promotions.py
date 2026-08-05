import sys
from pathlib import Path
import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent.parent))

from extract.promotions import extract_promotions


def profile_promotions(df):

    print("\n========== PROFILING: PROMOTIONS ==========")

    # Información general
    print("\nDimensiones:")
    print(f"Filas: {df.shape[0]}")
    print(f"Columnas: {df.shape[1]}")

    print("\nTipos de datos:")
    print(df.dtypes)

    # Valores nulos
    print("\n--- Valores nulos ---")

    nulls = df.isnull().sum()

    if nulls.sum() == 0:
        print("✅ No se encontraron valores nulos.")
    else:
        print("⚠ Valores nulos encontrados:")
        print(nulls[nulls > 0])
        print(df[df.isnull().any(axis=1)])

    # Duplicados
    print("\n--- Registros duplicados ---")

    duplicates = df.duplicated().sum()

    if duplicates == 0:
        print("✅ No se encontraron registros duplicados.")
    else:
        print(f"⚠ Se encontraron {duplicates} registros duplicados.")
        print(df[df.duplicated()])

    # Validaciones
    print("\n--- Validaciones de negocio ---")

    duplicated_codes = df["promotion_code"].duplicated().sum()

    if duplicated_codes == 0:
        print("✅ promotion_code es único.")
    else:
        print(f"⚠ Existen {duplicated_codes} promotion_code duplicados.")
        print(df[df["promotion_code"].duplicated(keep=False)])

    invalid_discount = ((df["discount_pct"] <= 0) | (df["discount_pct"] > 1)).sum()

    if invalid_discount == 0:
        print("✅ Todos los descuentos son válidos.")
    else:
        print(f"⚠ Existen {invalid_discount} descuentos inválidos.")
        print(df[(df["discount_pct"] <= 0) | (df["discount_pct"] > 1)])

    start = pd.to_datetime(df["start_date"])
    end = pd.to_datetime(df["end_date"])

    invalid_dates = (start > end).sum()

    if invalid_dates == 0:
        print("✅ Todas las fechas de promociones son válidas.")
    else:
        print(f"⚠ Existen {invalid_dates} promociones con fechas inconsistentes.")
        print(df[start > end])

    print("\nEstadísticas descriptivas:")
    print(df.describe(include="all"))


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RAW_PATH = BASE_DIR / "data" / "raw"

if __name__ == "__main__":

    promotions = extract_promotions(RAW_PATH / "promotions.csv")

    profile_promotions(promotions)