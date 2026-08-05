import sys
from pathlib import Path
import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent.parent))

from extract.monthly_targets import extract_monthly_targets


def profile_monthly_targets(df):

    print("\n========== PROFILING: MONTHLY TARGETS ==========")

    print("\nDimensiones:")
    print(f"Filas: {df.shape[0]}")
    print(f"Columnas: {df.shape[1]}")

    print("\nTipos de datos:")
    print(df.dtypes)

    print("\n--- Valores nulos ---")

    nulls = df.isnull().sum()

    if nulls.sum() == 0:
        print("✅ No se encontraron valores nulos.")
    else:
        print("⚠ Valores nulos encontrados:")
        print(nulls[nulls > 0])
        print(df[df.isnull().any(axis=1)])

    print("\n--- Registros duplicados ---")

    duplicates = df.duplicated().sum()

    if duplicates == 0:
        print("✅ No se encontraron registros duplicados.")
    else:
        print(f"⚠ Se encontraron {duplicates} registros duplicados.")
        print(df[df.duplicated()])

    print("\n--- Validaciones de negocio ---")

    duplicated_target = df.duplicated(subset=["store_id","month"]).sum()

    if duplicated_target == 0:
        print("✅ Existe una meta por tienda y mes.")
    else:
        print(f"⚠ Existen {duplicated_target} metas duplicadas.")
        print(df[df.duplicated(subset=["store_id","month"], keep=False)])

    invalid_target = (df["sales_target"] <= 0).sum()

    if invalid_target == 0:
        print("✅ Todas las metas son válidas.")
    else:
        print(f"⚠ Existen {invalid_target} metas inválidas.")
        print(df[df["sales_target"] <= 0])

    print("\nEstadísticas descriptivas:")
    print(df.describe(include="all"))


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RAW_PATH = BASE_DIR / "data" / "raw"

if __name__ == "__main__":

    monthly_targets = extract_monthly_targets(RAW_PATH / "monthly_targets.csv")

    profile_monthly_targets(monthly_targets)