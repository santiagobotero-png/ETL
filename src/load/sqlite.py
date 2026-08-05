from pathlib import Path
import sqlite3


def save_csv(df, output_path):
    """
    Guarda el DataFrame integrado como CSV.
    """

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(
        output_path,
        index=False
    )

    print("\n==============================")
    print("CSV GENERADO")
    print("==============================")
    print(f"Archivo: {output_path}")
    print(f"Registros: {len(df)}")


def load_sqlite(df, database_path):
    """
    Carga el DataFrame a SQLite.
    """

    database_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(database_path)

    df.to_sql(
        "sales_analytics",
        connection,
        if_exists="replace",
        index=False
    )

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM sales_analytics
        """
    )

    rows = cursor.fetchone()[0]

    print("\n==============================")
    print("SQLITE")
    print("==============================")
    print(f"Base de datos: {database_path}")
    print("Tabla: sales_analytics")
    print(f"Registros cargados: {rows}")

    connection.close()