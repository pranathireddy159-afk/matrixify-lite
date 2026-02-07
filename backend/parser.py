import pandas as pd
import io

def parse_products(file_bytes, filename):
    if filename.endswith(".csv"):
        df = pd.read_csv(io.BytesIO(file_bytes))
    else:
        df = pd.read_excel(io.BytesIO(file_bytes))

    df.fillna("", inplace=True)

    products = {}

    for _, row in df.iterrows():
        handle = row.get("Handle")

        if handle not in products:
            products[handle] = {
                "title": row.get("Title"),
                "body_html": row.get("Body (HTML)"),
                "vendor": row.get("Vendor"),
                "product_type": row.get("Product Type"),
                "tags": row.get("Tags"),
                "variants": []
            }

        variant = {
            "sku": row.get("Variant SKU"),
            "price": float(row.get("Variant Price", 0)),
            "inventory_quantity": int(row.get("Variant Inventory Qty", 0)),
            "option1": row.get("Option1 Value")
        }

        products[handle]["variants"].append(variant)

    return products
