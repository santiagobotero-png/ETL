import sqlite3
import pandas as pd


# =====================================================
# CONEXIÓN A LA BASE DE DATOS
# =====================================================

def connect_database(db_path):
    """
    Crea una conexión con la base de datos SQLite.
    """
    return sqlite3.connect(db_path)


# =====================================================
# 1. VENTAS TOTALES
# =====================================================

def total_sales(conn):
    """
    Obtiene el total de ventas netas.
    """

    query = """
        SELECT
            SUM(net_sales) AS total_sales
        FROM sales_analytics;
    """

    return pd.read_sql_query(query, conn)


# =====================================================
# 2. DESEMPEÑO POR CATEGORÍA
# =====================================================

def sales_by_category(conn):
    """
    Analiza las ventas por categoría de producto.
    """

    query = """
        SELECT
            category,
            SUM(net_sales) AS total_sales,
            SUM(quantity) AS units_sold,
            COUNT(*) AS transactions
        FROM sales_analytics
        GROUP BY category
        ORDER BY total_sales DESC;
    """

    return pd.read_sql_query(query, conn)


# =====================================================
# 3. VENTAS POR REGIÓN
# =====================================================

def sales_by_region(conn):
    """
    Analiza las ventas netas por región.
    """

    query = """
        SELECT
            region,
            SUM(net_sales) AS total_sales,
            SUM(quantity) AS units_sold,
            COUNT(*) AS transactions
        FROM sales_analytics
        GROUP BY region
        ORDER BY total_sales DESC;
    """

    return pd.read_sql_query(query, conn)


# =====================================================
# 4. TENDENCIA DIARIA
# =====================================================

def daily_sales(conn):
    """
    Obtiene las ventas netas agrupadas por día.
    """

    query = """
        SELECT
            sale_date,
            SUM(net_sales) AS total_sales
        FROM sales_analytics
        GROUP BY sale_date
        ORDER BY sale_date;
    """

    return pd.read_sql_query(query, conn)


# =====================================================
# 5. TENDENCIA SEMANAL
# =====================================================

def weekly_sales(conn):
    """
    Obtiene las ventas netas agrupadas por semana.
    """

    query = """
        SELECT
            year_month,
            week,
            SUM(net_sales) AS total_sales
        FROM sales_analytics
        GROUP BY year_month, week
        ORDER BY year_month, week;
    """

    return pd.read_sql_query(query, conn)


# =====================================================
# 6. TENDENCIA MENSUAL
# =====================================================

def monthly_sales(conn):
    """
    Obtiene las ventas netas agrupadas por mes.
    """

    query = """
        SELECT
            year_month,
            SUM(net_sales) AS total_sales
        FROM sales_analytics
        GROUP BY year_month
        ORDER BY year_month;
    """

    return pd.read_sql_query(query, conn)


# =====================================================
# 7. CUMPLIMIENTO DE METAS
# =====================================================

def target_performance(conn):
    """
    Compara las ventas reales de cada tienda
    contra su meta mensual.
    """

    query = """
        SELECT
            store_id,
            store_name,
            year_month,
            sales_target,
            SUM(net_sales) AS total_sales,

            ROUND(
                (SUM(net_sales) * 100.0) / sales_target,
                2
            ) AS achievement_pct,

            CASE
                WHEN SUM(net_sales) >= sales_target
                    THEN 'Met'
                ELSE 'Not Met'
            END AS target_status

        FROM sales_analytics

        GROUP BY
            store_id,
            store_name,
            year_month,
            sales_target

        ORDER BY
            year_month,
            store_id;
    """

    return pd.read_sql_query(query, conn)


# =====================================================
# 8. COMPARACIÓN CON PERÍODOS ANTERIORES
# =====================================================

def compare_periods(conn):
    """
    Compara las ventas mensuales con el período anterior.
    """

    query = """
        WITH monthly AS (
            SELECT
                year_month,
                SUM(net_sales) AS total_sales
            FROM sales_analytics
            GROUP BY year_month
        )

        SELECT
            year_month,
            total_sales,

            LAG(total_sales) OVER (
                ORDER BY year_month
            ) AS previous_sales,

            total_sales -
            LAG(total_sales) OVER (
                ORDER BY year_month
            ) AS sales_difference,

            ROUND(
                (
                    (total_sales -
                    LAG(total_sales) OVER (
                        ORDER BY year_month
                    ))
                    * 100.0
                )
                /
                NULLIF(
                    LAG(total_sales) OVER (
                        ORDER BY year_month
                    ),
                    0
                ),
                2
            ) AS growth_pct

        FROM monthly

        ORDER BY year_month;
    """

    return pd.read_sql_query(query, conn)


# =====================================================
# FUNCIÓN PRINCIPAL DE ANÁLISIS
# =====================================================

def run_sales_analysis(db_path):
    """
    Ejecuta todas las consultas analíticas
    sobre la base de datos SQLite.

    Retorna un diccionario con los resultados.
    """

    conn = connect_database(db_path)

    try:

        results = {

            "total_sales":
                total_sales(conn),

            "sales_by_category":
                sales_by_category(conn),

            "sales_by_region":
                sales_by_region(conn),

            "daily_sales":
                daily_sales(conn),

            "weekly_sales":
                weekly_sales(conn),

            "monthly_sales":
                monthly_sales(conn),

            "target_performance":
                target_performance(conn),

            "compare_periods":
                compare_periods(conn)
        }

        return results

    finally:
        conn.close()


# =====================================================
# VALIDACIÓN / VISUALIZACIÓN DE RESULTADOS
# =====================================================

def validate_analysis(results):
    """
    Muestra los resultados de las consultas analíticas.
    """

    print("\n")
    print("==============================")
    print("ANÁLISIS DE SALES_ANALYTICS")
    print("==============================")

    print("\n=== VENTAS TOTALES ===")
    print(results["total_sales"])

    print("\n=== VENTAS POR CATEGORÍA ===")
    print(results["sales_by_category"])

    print("\n=== VENTAS POR REGIÓN ===")
    print(results["sales_by_region"])

    print("\n=== TENDENCIA DIARIA ===")
    print(results["daily_sales"].head(10))

    print("\n=== TENDENCIA SEMANAL ===")
    print(results["weekly_sales"])

    print("\n=== TENDENCIA MENSUAL ===")
    print(results["monthly_sales"])

    print("\n=== CUMPLIMIENTO DE METAS ===")
    print(results["target_performance"])

    print("\n=== COMPARACIÓN CON PERÍODO ANTERIOR ===")
    print(results["compare_periods"])

    print("\n✓ Análisis ejecutado correctamente.")