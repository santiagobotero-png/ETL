import pandas as pd


def integrate_products(df, products):
    """
    Agrega nombre y categoría del producto.
    """

    return df.merge(
        products[
            [
                "product_id",
                "product_name",
                "category"
            ]
        ],
        on="product_id",
        how="left"
    )


def integrate_stores(df, stores):
    """
    Agrega información de la tienda.
    """

    return df.merge(
        stores[
            [
                "store_id",
                "store_name",
                "city",
                "region"
            ]
        ],
        on="store_id",
        how="left"
    )


def integrate_promotions(df, promotions):
    """
    Agrega el porcentaje de descuento y la campaña.
    """

    return df.merge(
        promotions[
            [
                "promotion_code",
                "discount_pct",
                "campaign_name"
            ]
        ],
        on="promotion_code",
        how="left"
    )


def calculate_sales_metrics(df):
    """
    Calcula las métricas de ventas.
    """

    df = df.copy()

    # Las ventas sin promoción tienen 0% de descuento
    df["discount_pct"] = df["discount_pct"].fillna(0)

    df["gross_sales"] = (
        df["quantity"] *
        df["unit_price"]
    )

    df["discount_amount"] = (
        df["gross_sales"] *
        df["discount_pct"]
    ).round(2)

    df["net_sales"] = (
        df["gross_sales"] -
        df["discount_amount"]
    ).round(2)

    return df


def add_time_features(df):
    """
    Genera variables temporales.
    """

    df = df.copy()

    df["sale_date"] = pd.to_datetime(df["sale_date"])

    df["month"] = df["sale_date"].dt.month
    df["year_month"] = df["sale_date"].dt.strftime("%Y-%m")
    df["week"] = df["sale_date"].dt.isocalendar().week.astype(int)
    df["day_name"] = df["sale_date"].dt.day_name()

    return df


def integrate_targets(df, monthly_targets):
    """
    Agrega la meta mensual correspondiente a cada venta.
    """

    df = df.merge(
        monthly_targets,
        left_on=[
            "store_id",
            "year_month"
        ],
        right_on=[
            "store_id",
            "month"
        ],
        how="left"
    )

    df = df.drop(columns="month_y")

    df = df.rename(
        columns={
            "month_x": "month"
        }
    )

    return df


# =====================================================
# FUNCIÓN PRINCIPAL
# =====================================================

def integrate_sales(
    sales,
    products,
    stores,
    promotions,
    monthly_targets
):
    """
    Ejecuta toda la integración de datos.
    """

    df = sales.copy()

    df = integrate_products(df, products)
    df = integrate_stores(df, stores)
    df = integrate_promotions(df, promotions)

    df = calculate_sales_metrics(df)

    df = add_time_features(df)

    df = integrate_targets(df, monthly_targets)

    return df


# =====================================================
# VALIDACIÓN
# =====================================================

def validate_integration(df):

    print("\n==============================")
    print("TABLA INTEGRADA")
    print("==============================\n")

    print(f"Registros: {len(df)}")

    print(f"\nColumnas ({len(df.columns)}):")
    print(df.columns.tolist())

    print("\nPrimeros registros:")
    print(df.head())

    print("\nValores faltantes:")

    print(
        df[
            [
                "product_name",
                "category",
                "store_name",
                "city",
                "region",
                "discount_pct",
                "campaign_name",
                "gross_sales",
                "discount_amount",
                "net_sales",
                "month",
                "week",
                "day_name",
                "sales_target"
            ]
        ].isna().sum()
    )

    print("\nInformación general:")
    df.info()

    print("\nPrimeras métricas calculadas:")

    print(
        df[
            [
                "quantity",
                "unit_price",
                "gross_sales",
                "discount_pct",
                "discount_amount",
                "net_sales"
            ]
        ].head()
    )

    print("\nVariables temporales:")

    print(
        df[
            [
                "sale_date",
                "month",
                "week",
                "day_name"
            ]
        ].head()
    )

    print("\nMetas mensuales:")

    print(
        df[
            [
                "store_id",
                "year_month",
                "sales_target"
            ]
        ].head()
    )

    print("\nMetas faltantes:", df["sales_target"].isna().sum())

    print("\n✓ Integración completada correctamente.")