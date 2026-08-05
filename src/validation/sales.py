import numpy as np


# =====================================================
# VALIDACIONES INDIVIDUALES
# =====================================================

def validate_unique_sale_line_id(df):
    """
    Verifica que sale_line_id sea único.
    """

    duplicates = df["sale_line_id"].duplicated()

    if duplicates.any():

        print("\n❌ sale_line_id duplicados encontrados:")

        print(
            df.loc[
                duplicates,
                ["sale_line_id"]
            ]
        )

        raise ValueError(
            "La validación falló: sale_line_id no es único."
        )

    print("✓ sale_line_id únicos.")


def validate_required_fields(df):
    """
    Verifica que los campos obligatorios no tengan valores nulos.
    """

    required = [
        "sale_line_id",
        "sale_date",
        "store_id",
        "product_id"
    ]

    missing = df[required].isna().sum()

    if missing.sum() > 0:

        print("\n❌ Campos obligatorios con valores nulos:")

        print(missing[missing > 0])

        raise ValueError(
            "La validación falló: existen valores nulos."
        )

    print("✓ Campos obligatorios completos.")


def validate_positive_values(df):
    """
    Verifica que todas las métricas numéricas sean positivas.
    """

    columns = [
        "quantity",
        "unit_price",
        "gross_sales",
        "net_sales"
    ]

    for column in columns:

        invalid = df[df[column] <= 0]

        if not invalid.empty:

            print(f"\n❌ Valores inválidos en {column}:")

            print(
                invalid[
                    [
                        "sale_line_id",
                        column
                    ]
                ]
            )

            raise ValueError(
                f"La validación falló: {column} contiene valores <= 0."
            )

    print("✓ Cantidades y ventas positivas.")


def validate_product_integrity(df):
    """
    Verifica que todos los productos existan
    en el maestro de productos.
    """

    invalid = df[
        df[
            [
                "product_name",
                "category"
            ]
        ].isna().any(axis=1)
    ]

    if not invalid.empty:

        print("\n❌ Productos sin correspondencia:")

        print(
            invalid[
                [
                    "product_id"
                ]
            ]
        )

        raise ValueError(
            "La validación falló: existen productos inválidos."
        )

    print("✓ Todos los productos pertenecen al maestro.")


def validate_store_integrity(df):
    """
    Verifica que todas las tiendas existan
    en el maestro de tiendas.
    """

    invalid = df[
        df[
            [
                "store_name",
                "city",
                "region"
            ]
        ].isna().any(axis=1)
    ]

    if not invalid.empty:

        print("\n❌ Tiendas sin correspondencia:")

        print(
            invalid[
                [
                    "store_id"
                ]
            ]
        )

        raise ValueError(
            "La validación falló: existen tiendas inválidas."
        )

    print("✓ Todas las tiendas pertenecen al maestro.")


def validate_sales_calculation(df):
    """
    Comprueba que:

    net_sales =
    gross_sales - discount_amount
    """

    expected = (
        df["gross_sales"] -
        df["discount_amount"]
    )

    valid = np.isclose(
        expected,
        df["net_sales"]
    )

    if not valid.all():

        print("\n❌ Inconsistencias en net_sales:")

        print(
            df.loc[
                ~valid,
                [
                    "sale_line_id",
                    "gross_sales",
                    "discount_amount",
                    "net_sales"
                ]
            ]
        )

        raise ValueError(
            "La validación falló: net_sales incorrecto."
        )

    print("✓ Cálculo de net_sales correcto.")


# =====================================================
# VALIDACIÓN GENERAL
# =====================================================

def validate_sales(df):
    """
    Ejecuta todas las validaciones finales del dataset.
    """

    print("\n==============================")
    print("VALIDACIÓN FINAL")
    print("==============================\n")

    validate_unique_sale_line_id(df)

    validate_required_fields(df)

    validate_positive_values(df)

    validate_product_integrity(df)

    validate_store_integrity(df)

    validate_sales_calculation(df)

    print("\n==============================")
    print("VALIDACIÓN SUPERADA")
    print("==============================")

    print("El dataset está listo para cargarse.")