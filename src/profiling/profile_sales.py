import sys
from pathlib import Path
import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent.parent))

from extract.sales_cali import extract_sales_cali
from extract.sales_bogota import extract_sales_bogota
from extract.sales_medellin import extract_sales_medellin

from transform.sales import (
    standardize_sales_cali,
    standardize_sales_bogota,
    standardize_sales_medellin,
    merge_sales,
)


def profile_sales(df):

    print("\n========== PROFILING: SALES ==========")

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

    print("\n--- Registros duplicados ---")

    duplicates = df.duplicated().sum()

    if duplicates == 0:
        print("✅ No se encontraron registros duplicados.")
    else:
        print(f"⚠ Se encontraron {duplicates} registros duplicados.")
        print(df[df.duplicated()])

    print("\n--- Validaciones de negocio ---")

    duplicated_id = df["sale_line_id"].duplicated().sum()

    if duplicated_id == 0:
        print("✅ sale_line_id es único.")
    else:
        print(f"⚠ Existen {duplicated_id} sale_line_id duplicados.")
        print(df[df["sale_line_id"].duplicated(keep=False)])

    invalid_quantity = (df["quantity"] <= 0).sum()

    if invalid_quantity == 0:
        print("✅ Todas las cantidades son válidas.")
    else:
        print(f"⚠ Existen {invalid_quantity} cantidades inválidas.")
        print(df[df["quantity"] <= 0])

    invalid_price = (df["unit_price"] <= 0).sum()

    if invalid_price == 0:
        print("✅ Todos los precios son válidos.")
    else:
        print(f"⚠ Existen {invalid_price} precios inválidos.")
        print(df[df["unit_price"] <= 0])

    print("\nMétodos de pago:")
    print(df["payment_method"].value_counts())

    print("\nPromociones:")
    print(df["promotion_code"].value_counts(dropna=False))

    print("\nEstadísticas descriptivas:")
    print(df.describe(include="all"))


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RAW_PATH = BASE_DIR / "data" / "raw"

if __name__ == "__main__":

    cali = standardize_sales_cali(
        extract_sales_cali(RAW_PATH / "sales_cali.csv")
    )

    bogota = standardize_sales_bogota(
        extract_sales_bogota(RAW_PATH / "sales_bogota.json")
    )

    medellin = standardize_sales_medellin(
        extract_sales_medellin(RAW_PATH / "sales_medellin.xml")
    )

    sales = merge_sales(cali, bogota, medellin)

    profile_sales(sales)