import pandas as pd
import xml.etree.ElementTree as ET

def extract_sales_medellin(path):
    """
    Extrae el archivo sales_medellin.xml y lo carga en un DataFrame.
    """
    tree = ET.parse(path)
    root = tree.getroot()

    data = []

    for sale in root.findall("sale"):
        data.append({
            "line_id": sale.find("line_id").text,
            "date": sale.find("date").text,
            "branch_code": sale.find("branch_code").text,
            "sku": sale.find("sku").text,
            "units": sale.find("units").text,
            "unit_value": sale.find("unit_value").text,
            "promo_code": sale.find("promo_code").text,
            "payment": sale.find("payment").text
        })

    return pd.DataFrame(data)