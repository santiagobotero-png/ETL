import pandas as pd

def standardize_sales_cali(df):
    """
    Estandariza el DataFrame de ventas de Cali.
    """
    df = df.copy()

    df["sale_date"] = pd.to_datetime(df["sale_date"], format="%Y-%m-%d")

    return df


def standardize_sales_bogota(df):
    """
    Estandariza el DataFrame de ventas de Bogotá.
    """
    df = df.copy()

    df = df.rename(columns={
        "id_linea": "sale_line_id",
        "fecha": "sale_date",
        "sucursal": "store_id",
        "codigo_producto": "product_id",
        "unidades": "quantity",
        "precio": "unit_price",
        "promocion": "promotion_code",
        "medio_pago": "payment_method"
    })

    df["sale_date"] = pd.to_datetime(df["sale_date"], format="%d/%m/%Y")

    return df


def standardize_sales_medellin(df):
    """
    Estandariza el DataFrame de ventas de Medellín.
    """

    df = df.copy()

    df = df.rename(columns={
        "line_id": "sale_line_id",
        "date": "sale_date",
        "branch_code": "store_id",
        "sku": "product_id",
        "units": "quantity",
        "unit_value": "unit_price",
        "promo_code": "promotion_code",
        "payment": "payment_method"
    })

    # Medellín utiliza formato día-mes-año.
    # Las fechas inválidas se convierten en NaT
    # para que posteriormente sean rechazadas durante la limpieza.
    df["sale_date"] = pd.to_datetime(
        df["sale_date"],
        format="%d-%m-%Y",
        errors="coerce"
    )

    return df

def merge_sales(cali, bogota, medellin):
    """
    Une las tres fuentes de ventas en un único DataFrame.
    """
    return pd.concat(
        [cali, bogota, medellin],
        ignore_index=True
    )