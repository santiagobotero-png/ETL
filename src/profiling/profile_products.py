import sys
from pathlib import Path
import pandas as pd

# Permite importar módulos desde src
sys.path.append(str(Path(__file__).resolve().parent.parent))

from extract.products import extract_products


def profile_products(df):
    """
    Realiza el perfilamiento del DataFrame de productos.
    """

    print("\n========== PROFILING: PRODUCTS ==========")

    # ==========================
    # Información general
    # ==========================

    print("\nDimensiones:")
    print(f"Filas: {df.shape[0]}")
    print(f"Columnas: {df.shape[1]}")

    print("\nTipos de datos:")
    print(df.dtypes)

    # ==========================
    # Valores nulos
    # ==========================

    print("\n--- Valores nulos ---")
    nulls = df.isnull().sum()

    if nulls.sum() == 0:
        print("✅ No se encontraron valores nulos.")
    else:
        print("⚠ Valores nulos encontrados:")
        print(nulls[nulls > 0])

    # ==========================
    # Registros duplicados
    # ==========================

    print("\n--- Registros duplicados ---")
    duplicates = df.duplicated().sum()

    if duplicates == 0:
        print("✅ No se encontraron registros duplicados.")
    else:
        print(f"⚠ Se encontraron {duplicates} registros duplicados.")

    # ==========================
    # Validaciones de negocio
    # ==========================

    print("\n--- Validaciones de negocio ---")

    # IDs repetidos
    duplicated_ids = df["product_id"].duplicated().sum()

    if duplicated_ids == 0:
        print("✅ product_id es único.")
    else:
        print(f"⚠ Existen {duplicated_ids} product_id duplicados.")

    # Precio negativo o cero
    invalid_price = (df["list_price"] <= 0).sum()

    if invalid_price == 0:
        print("✅ Todos los precios de venta son válidos.")
    else:
        print(f"⚠ Existen {invalid_price} precios menores o iguales a cero.")

    # Costo negativo
    invalid_cost = (df["unit_cost"] < 0).sum()

    if invalid_cost == 0:
        print("✅ Todos los costos son válidos.")
    else:
        print(f"⚠ Existen {invalid_cost} costos negativos.")

    # Precio menor al costo
    below_cost = (df["list_price"] < df["unit_cost"]).sum()

    if below_cost == 0:
        print("✅ Ningún producto tiene precio menor al costo.")
    else:
        print(f"⚠ Existen {below_cost} productos con precio menor al costo.")

    # ==========================
    # Estadísticas
    # ==========================

    print("\nEstadísticas descriptivas:")
    print(df.describe(include="all"))


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RAW_PATH = BASE_DIR / "data" / "raw"

if __name__ == "__main__":

    products = extract_products(RAW_PATH / "products.csv")

    profile_products(products)