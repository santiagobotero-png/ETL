from pathlib import Path
import tkinter as tk
from tkinter import ttk
from io import StringIO
from contextlib import redirect_stdout

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ==========================
# EXTRACCIÓN
# ==========================

from extract.monthly_targets import extract_monthly_targets
from extract.products import extract_products
from extract.promotions import extract_promotions
from extract.sales_bogota import extract_sales_bogota
from extract.sales_cali import extract_sales_cali
from extract.sales_medellin import extract_sales_medellin
from extract.stores import extract_stores


# ==========================
# LIMPIEZA
# ==========================

from clean.products import clean_products
from clean.stores import clean_stores
from clean.promotions import clean_promotions
from clean.monthly_targets import clean_monthly_targets
from clean.sales import clean_sales


# ==========================
# TRANSFORMACIÓN DE VENTAS
# ==========================

from transform.sales import (
    standardize_sales_cali,
    standardize_sales_bogota,
    standardize_sales_medellin,
    merge_sales
)


# ==========================
# CONSULTAS SQL
# ==========================

from analytics.sales_analytics import (
    run_sales_analysis,
    validate_analysis
)


BASE_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_DIR / "data" / "raw"
DB_PATH = BASE_DIR / "data" / "processed" / "retail_analytics.db"


# =========================================================
# FUNCIONES DE PRESENTACIÓN
# =========================================================

def create_table(parent, dataframe, max_rows=None):
    """
    Crea una tabla visual a partir de un DataFrame.
    """

    frame = ttk.Frame(parent)

    frame.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=15
    )

    if max_rows is not None:
        dataframe = dataframe.head(max_rows)

    columns = list(dataframe.columns)

    tree = ttk.Treeview(
        frame,
        columns=columns,
        show="headings"
    )

    vertical_scroll = ttk.Scrollbar(
        frame,
        orient="vertical",
        command=tree.yview
    )

    horizontal_scroll = ttk.Scrollbar(
        frame,
        orient="horizontal",
        command=tree.xview
    )

    tree.configure(
        yscrollcommand=vertical_scroll.set,
        xscrollcommand=horizontal_scroll.set
    )

    for column in columns:

        tree.heading(
            column,
            text=column
        )

        tree.column(
            column,
            width=140,
            anchor="center"
        )

    for _, row in dataframe.iterrows():

        values = []

        for value in row:

            if hasattr(value, "item"):
                value = value.item()

            if isinstance(value, float):
                value = round(value, 2)

            values.append(value)

        tree.insert(
            "",
            "end",
            values=values
        )

    tree.pack(
        side="left",
        fill="both",
        expand=True
    )

    vertical_scroll.pack(
        side="right",
        fill="y"
    )

    horizontal_scroll.pack(
        side="bottom",
        fill="x"
    )

    return tree


def add_chart(parent, figure):
    """
    Inserta un gráfico Matplotlib dentro de Tkinter.
    """

    canvas = FigureCanvasTkAgg(
        figure,
        master=parent
    )

    canvas.draw()

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True,
        padx=15,
        pady=15
    )

    return canvas


def style_figure(figure, axis):
    """
    Aplica el estilo visual oscuro a los gráficos.
    """

    # Colores del dashboard
    background = "#121826"
    panel = "#1B2433"
    text = "#E8EDF5"
    secondary_text = "#AAB4C3"
    grid = "#334155"

    figure.patch.set_facecolor(background)
    axis.set_facecolor(panel)

    axis.tick_params(
        axis="both",
        colors=secondary_text
    )

    axis.xaxis.label.set_color(
        secondary_text
    )

    axis.yaxis.label.set_color(
        secondary_text
    )

    axis.title.set_color(
        text
    )

    for spine in axis.spines.values():
        spine.set_color(grid)

    axis.grid(
        True,
        linestyle="--",
        linewidth=0.6,
        alpha=0.35,
        color=grid
    )


def create_dashboard(results):
    """
    Crea una ventana independiente para visualizar
    los resultados analíticos.
    """

    root = tk.Tk()

    root.title(
        "Retail Analytics - Dashboard"
    )

    root.geometry(
        "1250x800"
    )

    root.minsize(
        1000,
        650
    )

    # =====================================================
    # PALETA DE COLORES
    # =====================================================

    BACKGROUND = "#121826"
    PANEL = "#1B2433"
    PANEL_LIGHT = "#222D3F"

    TEXT = "#E8EDF5"
    SECONDARY_TEXT = "#AAB4C3"

    PRIMARY = "#5B8DEF"
    SECONDARY = "#8B7CF6"
    ACCENT = "#35C2B5"

    BORDER = "#334155"

    TABLE_SELECTED = "#334E68"

    # =====================================================
    # ESTILOS
    # =====================================================

    root.configure(
        bg=BACKGROUND
    )

    style = ttk.Style()

    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    # -------------------------
    # Frames
    # -------------------------

    style.configure(
        "TFrame",
        background=BACKGROUND
    )

    style.configure(
        "Panel.TFrame",
        background=PANEL
    )

    # -------------------------
    # Labels
    # -------------------------

    style.configure(
        "TLabel",
        background=BACKGROUND,
        foreground=TEXT
    )

    style.configure(
        "Title.TLabel",
        background=BACKGROUND,
        foreground=TEXT,
        font=("Segoe UI", 20, "bold")
    )

    style.configure(
        "Subtitle.TLabel",
        background=BACKGROUND,
        foreground=SECONDARY_TEXT,
        font=("Segoe UI", 11)
    )

    # -------------------------
    # Notebook
    # -------------------------

    style.configure(
        "TNotebook",
        background=BACKGROUND,
        borderwidth=0
    )

    style.configure(
        "TNotebook.Tab",
        background=PANEL_LIGHT,
        foreground=SECONDARY_TEXT,
        padding=[18, 10],
        font=("Segoe UI", 10, "bold")
    )

    style.map(
        "TNotebook.Tab",
        background=[
            ("selected", PANEL)
        ],
        foreground=[
            ("selected", TEXT)
        ]
    )

    # -------------------------
    # Treeview
    # -------------------------

    style.configure(
        "Treeview",
        background=PANEL,
        foreground=TEXT,
        fieldbackground=PANEL,
        bordercolor=BORDER,
        borderwidth=1,
        rowheight=28,
        font=("Segoe UI", 9)
    )

    style.configure(
        "Treeview.Heading",
        background=PANEL_LIGHT,
        foreground=TEXT,
        bordercolor=BORDER,
        borderwidth=1,
        font=("Segoe UI", 9, "bold")
    )

    style.map(
        "Treeview",
        background=[
            ("selected", TABLE_SELECTED)
        ],
        foreground=[
            ("selected", TEXT)
        ]
    )

    # -------------------------
    # Scrollbars
    # -------------------------

    style.configure(
        "TScrollbar",
        background=PANEL_LIGHT,
        troughcolor=BACKGROUND,
        bordercolor=BACKGROUND,
        arrowcolor=SECONDARY_TEXT
    )

    # -------------------------
    # Botones
    # -------------------------

    style.configure(
        "TButton",
        background=PANEL_LIGHT,
        foreground=TEXT,
        bordercolor=BORDER,
        padding=[16, 8],
        font=("Segoe UI", 10, "bold")
    )

    style.map(
        "TButton",
        background=[
            ("active", PRIMARY)
        ],
        foreground=[
            ("active", TEXT)
        ]
    )

    # =====================================================
    # ENCABEZADO
    # =====================================================

    header = ttk.Frame(root)

    header.pack(
        fill="x",
        padx=25,
        pady=20
    )

    title = ttk.Label(
        header,
        text="Retail Analytics Dashboard",
        style="Title.TLabel"
    )

    title.pack(
        anchor="w"
    )

    subtitle = ttk.Label(
        header,
        text="Análisis de ventas basado en SQLite",
        style="Subtitle.TLabel"
    )

    subtitle.pack(
        anchor="w",
        pady=(5, 0)
    )

    # =====================================================
    # NOTEBOOK
    # =====================================================

    notebook = ttk.Notebook(root)

    notebook.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=(0, 15)
    )

    # =====================================================
    # 1. RESUMEN
    # =====================================================

    tab_summary = ttk.Frame(notebook)

    notebook.add(
        tab_summary,
        text="📊 Resumen"
    )

    total_df = results["total_sales"]

    total_value = total_df.iloc[0]["total_sales"]

    if total_value is None:
        total_value = 0

    summary_title = ttk.Label(
        tab_summary,
        text="Ventas netas totales",
        foreground=SECONDARY_TEXT,
        background=BACKGROUND,
        font=("Segoe UI", 16, "bold")
    )

    summary_title.pack(
        pady=(50, 15)
    )

    total_label = ttk.Label(
        tab_summary,
        text=f"${total_value:,.2f}",
        foreground=PRIMARY,
        background=BACKGROUND,
        font=("Segoe UI", 30, "bold")
    )

    total_label.pack(
        pady=10
    )

    summary_info = ttk.Label(
        tab_summary,
        text="Resultado obtenido directamente desde sales_analytics",
        foreground=SECONDARY_TEXT,
        background=BACKGROUND,
        font=("Segoe UI", 11)
    )

    summary_info.pack(
        pady=10
    )

    # =====================================================
    # 2. CATEGORÍAS
    # =====================================================

    tab_category = ttk.Frame(notebook)

    notebook.add(
        tab_category,
        text="🛍️ Categorías"
    )

    category_df = results["sales_by_category"]

    category_container = ttk.Frame(
        tab_category
    )

    category_container.pack(
        fill="both",
        expand=True
    )

    category_left = ttk.Frame(
        category_container
    )

    category_left.pack(
        side="left",
        fill="both",
        expand=True
    )

    category_right = ttk.Frame(
        category_container
    )

    category_right.pack(
        side="right",
        fill="both",
        expand=True
    )

    create_table(
        category_left,
        category_df
    )

    figure = plt.Figure(
        figsize=(6, 4),
        dpi=100
    )

    axis = figure.add_subplot(111)

    axis.bar(
        category_df["category"],
        category_df["total_sales"],
        color=PRIMARY
    )

    axis.set_title(
        "Ventas netas por categoría"
    )

    axis.set_ylabel(
        "Ventas"
    )

    axis.tick_params(
        axis="x",
        rotation=35
    )

    style_figure(
        figure,
        axis
    )

    figure.tight_layout()

    add_chart(
        category_right,
        figure
    )

    # =====================================================
    # 3. REGIONES
    # =====================================================

    tab_region = ttk.Frame(notebook)

    notebook.add(
        tab_region,
        text="🌎 Regiones"
    )

    region_df = results["sales_by_region"]

    region_container = ttk.Frame(
        tab_region
    )

    region_container.pack(
        fill="both",
        expand=True
    )

    region_left = ttk.Frame(
        region_container
    )

    region_left.pack(
        side="left",
        fill="both",
        expand=True
    )

    region_right = ttk.Frame(
        region_container
    )

    region_right.pack(
        side="right",
        fill="both",
        expand=True
    )

    create_table(
        region_left,
        region_df
    )

    figure = plt.Figure(
        figsize=(6, 4),
        dpi=100
    )

    axis = figure.add_subplot(111)

    axis.bar(
        region_df["region"],
        region_df["total_sales"],
        color=SECONDARY
    )

    axis.set_title(
        "Ventas netas por región"
    )

    axis.set_ylabel(
        "Ventas"
    )

    axis.tick_params(
        axis="x",
        rotation=30
    )

    style_figure(
        figure,
        axis
    )

    figure.tight_layout()

    add_chart(
        region_right,
        figure
    )

    # =====================================================
    # 4. TENDENCIAS
    # =====================================================

    tab_trends = ttk.Frame(notebook)

    notebook.add(
        tab_trends,
        text="📈 Tendencias"
    )

    trends_notebook = ttk.Notebook(
        tab_trends
    )

    trends_notebook.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    # -------------------------
    # Diaria
    # -------------------------

    daily_tab = ttk.Frame(
        trends_notebook
    )

    trends_notebook.add(
        daily_tab,
        text="Diaria"
    )

    daily_df = results["daily_sales"]

    figure = plt.Figure(
        figsize=(8, 4),
        dpi=100
    )

    axis = figure.add_subplot(111)

    axis.plot(
        daily_df["sale_date"],
        daily_df["total_sales"],
        color=ACCENT,
        linewidth=2
    )

    axis.set_title(
        "Tendencia diaria de ventas"
    )

    axis.set_xlabel(
        "Fecha"
    )

    axis.set_ylabel(
        "Ventas"
    )

    axis.tick_params(
        axis="x",
        rotation=45
    )

    style_figure(
        figure,
        axis
    )

    figure.tight_layout()

    add_chart(
        daily_tab,
        figure
    )

    # -------------------------
    # Semanal
    # -------------------------

    weekly_tab = ttk.Frame(
        trends_notebook
    )

    trends_notebook.add(
        weekly_tab,
        text="Semanal"
    )

    weekly_df = results["weekly_sales"].copy()

    weekly_df["period"] = (
        weekly_df["year_month"].astype(str)
        + "-W"
        + weekly_df["week"].astype(str)
    )

    figure = plt.Figure(
        figsize=(8, 4),
        dpi=100
    )

    axis = figure.add_subplot(111)

    axis.plot(
        weekly_df["period"],
        weekly_df["total_sales"],
        marker="o",
        color=PRIMARY,
        linewidth=2
    )

    axis.set_title(
        "Tendencia semanal de ventas"
    )

    axis.set_ylabel(
        "Ventas"
    )

    axis.tick_params(
        axis="x",
        rotation=45
    )

    style_figure(
        figure,
        axis
    )

    figure.tight_layout()

    add_chart(
        weekly_tab,
        figure
    )

    # -------------------------
    # Mensual
    # -------------------------

    monthly_tab = ttk.Frame(
        trends_notebook
    )

    trends_notebook.add(
        monthly_tab,
        text="Mensual"
    )

    monthly_df = results["monthly_sales"]

    figure = plt.Figure(
        figsize=(8, 4),
        dpi=100
    )

    axis = figure.add_subplot(111)

    axis.plot(
        monthly_df["year_month"],
        monthly_df["total_sales"],
        marker="o",
        color=SECONDARY,
        linewidth=2
    )

    axis.set_title(
        "Tendencia mensual de ventas"
    )

    axis.set_ylabel(
        "Ventas"
    )

    axis.tick_params(
        axis="x",
        rotation=45
    )

    style_figure(
        figure,
        axis
    )

    figure.tight_layout()

    add_chart(
        monthly_tab,
        figure
    )

    # =====================================================
    # 5. METAS
    # =====================================================

    tab_targets = ttk.Frame(notebook)

    notebook.add(
        tab_targets,
        text="🎯 Metas"
    )

    target_df = results[
        "target_performance"
    ]

    create_table(
        tab_targets,
        target_df
    )

    # =====================================================
    # 6. COMPARACIÓN
    # =====================================================

    tab_comparison = ttk.Frame(notebook)

    notebook.add(
        tab_comparison,
        text="🔄 Comparación"
    )

    comparison_df = results[
        "compare_periods"
    ]

    comparison_container = ttk.Frame(
        tab_comparison
    )

    comparison_container.pack(
        fill="both",
        expand=True
    )

    comparison_top = ttk.Frame(
        comparison_container
    )

    comparison_top.pack(
        fill="both",
        expand=True
    )

    create_table(
        comparison_top,
        comparison_df
    )

    # =====================================================
    # BOTÓN CERRAR
    # =====================================================

    close_button = ttk.Button(
        root,
        text="Cerrar",
        command=root.destroy
    )

    close_button.pack(
        pady=(0, 15)
    )

    root.mainloop()


# =========================================================
# MAIN
# =========================================================

def main():

    # ==========================
    # EXTRACCIÓN
    # ==========================

    monthly_targets = extract_monthly_targets(
        RAW_PATH / "monthly_targets.csv"
    )

    products = extract_products(
        RAW_PATH / "products.csv"
    )

    promotions = extract_promotions(
        RAW_PATH / "promotions.csv"
    )

    sales_cali = extract_sales_cali(
        RAW_PATH / "sales_cali.csv"
    )

    sales_bogota = extract_sales_bogota(
        RAW_PATH / "sales_bogota.json"
    )

    sales_medellin = extract_sales_medellin(
        RAW_PATH / "sales_medellin.xml"
    )

    stores = extract_stores(
        RAW_PATH / "stores.csv"
    )

    print("\n=== Extracción completada ===")
    print(f"Monthly Targets: {monthly_targets.shape}")
    print(f"Products:        {products.shape}")
    print(f"Promotions:      {promotions.shape}")
    print(f"Sales Cali:      {sales_cali.shape}")
    print(f"Sales Bogotá:    {sales_bogota.shape}")
    print(f"Sales Medellín:  {sales_medellin.shape}")
    print(f"Stores:          {stores.shape}")

    # ==========================
    # LIMPIEZA
    # ==========================

    products = clean_products(products)
    stores = clean_stores(stores)
    promotions = clean_promotions(promotions)
    monthly_targets = clean_monthly_targets(
        monthly_targets
    )

    # ==========================
    # TRANSFORMACIÓN DE VENTAS
    # ==========================

    sales_cali = standardize_sales_cali(
        sales_cali
    )

    sales_bogota = standardize_sales_bogota(
        sales_bogota
    )

    sales_medellin = standardize_sales_medellin(
        sales_medellin
    )

    sales = merge_sales(
        sales_cali,
        sales_bogota,
        sales_medellin
    )

    # ==========================
    # LIMPIEZA DE VENTAS
    # ==========================

    sales = clean_sales(
        sales
    )

    print("\n=== Limpieza completada ===")
    print(f"Sales: {sales.shape}")
    print(f"Products: {products.shape}")
    print(f"Stores: {stores.shape}")
    print(f"Promotions: {promotions.shape}")
    print(f"Monthly Targets: {monthly_targets.shape}")

    # ==========================
    # ANÁLISIS SQL
    # ==========================

    print("\n==============================")
    print("CONSULTAS ANALÍTICAS")
    print("==============================")

    results = run_sales_analysis(
        DB_PATH
    )

    # =====================================================
    # NUEVA PRESENTACIÓN
    # =====================================================

    create_dashboard(
        results
    )


if __name__ == "__main__":
    main()