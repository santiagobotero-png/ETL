import sys
from pathlib import Path
import pandas as pd

# Permite importar módulos desde src
sys.path.append(str(Path(__file__).resolve().parent.parent))

from extract.stores import extract_stores


def profile_stores(df):
    """
    Realiza el perfilamiento del DataFrame de tiendas.
    """

    print("\n========== PROFILING: STORES ==========")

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
        print("\nRegistros con valores nulos:")
        print(df[df.isnull().any(axis=1)])

    # ==========================
    # Registros duplicados
    # ==========================

    print("\n--- Registros duplicados ---")
    duplicates = df.duplicated().sum()

    if duplicates == 0:
        print("✅ No se encontraron registros duplicados.")
    else:
        print(f"⚠ Se encontraron {duplicates} registros duplicados.")
        print(df[df.duplicated()])

    # ==========================
    # Validaciones de negocio
    # ==========================

    print("\n--- Validaciones de negocio ---")

    # store_id único
    duplicated_store = df["store_id"].duplicated().sum()

    if duplicated_store == 0:
        print("✅ Todos los store_id son únicos.")
    else:
        print(f"⚠ Existen {duplicated_store} store_id duplicados.")
        print(df[df["store_id"].duplicated(keep=False)])

    # Nombre de tienda vacío
    empty_name = df["store_name"].astype(str).str.strip().eq("").sum()

    if empty_name == 0:
        print("✅ Todas las tiendas tienen nombre.")
    else:
        print(f"⚠ Existen {empty_name} tiendas sin nombre.")
        print(df[df["store_name"].astype(str).str.strip() == ""])

    # Ciudad vacía
    empty_city = df["city"].astype(str).str.strip().eq("").sum()

    if empty_city == 0:
        print("✅ Todas las tiendas tienen ciudad.")
    else:
        print(f"⚠ Existen {empty_city} ciudades vacías.")
        print(df[df["city"].astype(str).str.strip() == ""])

    # Región vacía
    empty_region = df["region"].astype(str).str.strip().eq("").sum()

    if empty_region == 0:
        print("✅ Todas las tiendas tienen región.")
    else:
        print(f"⚠ Existen {empty_region} regiones vacías.")
        print(df[df["region"].astype(str).str.strip() == ""])

    # ==========================
    # Estadísticas
    # ==========================

    print("\nEstadísticas descriptivas:")
    print(df.describe(include="all"))


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RAW_PATH = BASE_DIR / "data" / "raw"

if __name__ == "__main__":

    stores = extract_stores(RAW_PATH / "stores.csv")

    profile_stores(stores)