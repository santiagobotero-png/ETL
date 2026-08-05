import pandas as pd


def profile_numeric_columns(df):
    """
    Verifica si las columnas numéricas contienen valores no numéricos.
    """
    print("\n=== COLUMNAS NUMÉRICAS ===")

    numeric_columns = ["quantity", "unit_price"]

    for column in numeric_columns:

        converted = pd.to_numeric(df[column], errors="coerce")

        invalid = df[converted.isna()]

        print(f"\n{column}")

        print(f"Tipo actual: {df[column].dtype}")
        print(f"Valores no numéricos: {len(invalid)}")

        if not invalid.empty:
            print(invalid[[column]])



def profile_overview(df):
    """
    Muestra información general del DataFrame.
    """
    print("\n=== INFORMACIÓN GENERAL ===")

    print(f"\nFilas: {df.shape[0]}")
    print(f"Columnas: {df.shape[1]}")

    print("\nNombres de columnas:")
    print(list(df.columns))

    print("\nTipos de datos:")
    print(df.dtypes)

    print("\nInformación detallada:")
    df.info()


def profile_missing_values(df):
    """
    Analiza los valores nulos del DataFrame.
    """
    print("\n=== VALORES NULOS ===")

    missing = df.isna().sum()

    summary = pd.DataFrame({
        "missing_values": missing,
        "percentage": (missing / len(df) * 100).round(2)
    })

    print(summary)



def profile_duplicates(df):
    """
    Analiza registros duplicados.
    """
    print("\n=== DUPLICADOS ===")

    print(f"Filas duplicadas: {df.duplicated().sum()}")

    print(f"sale_line_id duplicados: {df['sale_line_id'].duplicated().sum()}")


def profile_duplicate_rows(df):
    """
    Muestra los registros duplicados.
    """
    print("\n=== REGISTROS DUPLICADOS ===")

    duplicates = df[df.duplicated(keep=False)]

    if duplicates.empty:
        print("No se encontraron registros duplicados.")
    else:
        print(duplicates.sort_values("sale_line_id"))



def profile_data_types(df):
    """
    Muestra el tipo de dato de cada columna.
    """
    print("\n=== TIPOS DE DATOS ===")

    print(df.dtypes)



# REGLAS DEL NEGOCIO

def profile_quantity(df):
    """
    Verifica la calidad de la columna quantity.
    """
    print("\n=== CANTIDAD VENDIDA ===")

    quantity = pd.to_numeric(df["quantity"], errors="coerce")

    invalid = df[quantity <= 0]

    print(f"Registros con cantidad <= 0: {len(invalid)}")

    if not invalid.empty:
        print(invalid[["sale_line_id", "quantity"]])



def profile_unit_price(df):
    """
    Verifica la calidad de la columna unit_price.
    """
    print("\n=== PRECIO UNITARIO ===")

    price = pd.to_numeric(df["unit_price"], errors="coerce")

    invalid = df[(price <= 0) | (price.isna())]

    print(f"Precios inválidos: {len(invalid)}")

    if not invalid.empty:
        print(invalid[["sale_line_id", "unit_price"]])


def profile_sale_dates(df):
    """
    Verifica fechas fuera del rango esperado.
    """
    print("\n=== FECHAS ===")

    sale_date = pd.to_datetime(
        df["sale_date"],
        errors="coerce"
    )

    start = pd.Timestamp("2026-02-01")
    end = pd.Timestamp("2026-04-30")

    invalid = df[
        sale_date.isna() |
        (sale_date < start) |
        (sale_date > end)
    ]

    print(f"Fechas fuera de rango: {len(invalid)}")

    if not invalid.empty:
        print(invalid[["sale_line_id", "sale_date"]])



def profile_payment_method(df):
    """
    Verifica los métodos de pago.
    """
    print("\n=== MÉTODOS DE PAGO ===")

    valid = {
        "Cash",
        "Card",
        "Transfer"
    }

    invalid = df[~df["payment_method"].isin(valid)]

    print(f"Métodos inválidos: {len(invalid)}")

    if not invalid.empty:
        print(invalid[["sale_line_id", "payment_method"]])


def profile_store(df):
    """
    Verifica los códigos de tienda.
    """
    print("\n=== TIENDAS ===")

    valid = {
        "S01",
        "S02",
        "S03"
    }

    invalid = df[~df["store_id"].isin(valid)]

    print(f"Tiendas inválidas: {len(invalid)}")

    if not invalid.empty:
        print(invalid[["sale_line_id", "store_id"]])


def profile_product(df):
    """
    Verifica los identificadores de producto.
    """
    print("\n=== PRODUCTOS ===")

    valid = {f"P{i:03}" for i in range(1, 16)}

    invalid = df[~df["product_id"].isin(valid)]

    print(f"Productos inválidos: {len(invalid)}")

    if not invalid.empty:
        print(invalid[["sale_line_id", "product_id"]])

def profile_summary(df):
    """
    Muestra un resumen de los principales problemas de calidad detectados.
    """
    print("\n========== RESUMEN DE CALIDAD ==========\n")

    # Valores no numéricos
    invalid_quantity_numeric = pd.to_numeric(
        df["quantity"], errors="coerce"
    ).isna().sum()

    invalid_price_numeric = pd.to_numeric(
        df["unit_price"]
        .astype(str)
        .str.replace("$", "", regex=False),
        errors="coerce"
    ).isna().sum()

    # Cantidades inválidas
    quantity = pd.to_numeric(df["quantity"], errors="coerce")
    invalid_quantity = (quantity <= 0).sum()

    # Precios inválidos
    price = pd.to_numeric(
        df["unit_price"]
        .astype(str)
        .str.replace("$", "", regex=False),
        errors="coerce"
    )
    invalid_price = (price <= 0).sum()

    # Fechas inválidas
    invalid_dates = df["sale_date"].isna().sum()

    # Duplicados
    duplicate_rows = df.duplicated().sum()

    # Métodos de pago
    valid_payment = ["Card", "Cash", "Transfer"]
    invalid_payment = (~df["payment_method"].isin(valid_payment)).sum()

    # Tiendas
    valid_store = ["S01", "S02", "S03"]
    invalid_store = (~df["store_id"].isin(valid_store)).sum()

    # Productos
    valid_product = [f"P{i:03d}" for i in range(1, 16)]
    invalid_product = (~df["product_id"].isin(valid_product)).sum()

    print(f"Registros analizados: {len(df)}\n")

    print("Problemas detectados:\n")

    print(f"• Fechas inválidas:                  {invalid_dates}")
    print(f"• Registros duplicados:              {duplicate_rows}")
    print(f"• Cantidades inválidas:              {invalid_quantity}")
    print(f"• Precios inválidos:                 {invalid_price}")
    print(f"• Valores no numéricos (quantity):   {invalid_quantity_numeric}")
    print(f"• Valores no numéricos (unit_price): {invalid_price_numeric}")
    print(f"• Métodos de pago inconsistentes:    {invalid_payment}")
    print(f"• Tiendas inconsistentes:            {invalid_store}")
    print(f"• Productos inconsistentes:          {invalid_product}")

    print("\n========================================")



def profile_sales(df):

    profile_overview(df)
    profile_missing_values(df)
    profile_duplicates(df)
    profile_duplicate_rows(df)
    profile_data_types(df)

    profile_numeric_columns(df)

    profile_quantity(df)
    profile_unit_price(df)
    profile_sale_dates(df)
    profile_payment_method(df)
    profile_store(df)
    profile_product(df)

    profile_summary(df)