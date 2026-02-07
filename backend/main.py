from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import io

from shopify_api import find_product_by_handle, create_product, update_product

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Backend is running"}


@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    contents = await file.read()

    df = pd.read_csv(io.BytesIO(contents), skipinitialspace=True)
    df.fillna("", inplace=True)

    products = {}

    # 🔹 STEP 1 — Group rows into products with variants
    for _, row in df.iterrows():
        handle = row.get("Handle")

        if not handle:
            continue

        if handle not in products:
            products[handle] = {
                "title": row.get("Title"),
                "variants": []
            }

        variant = {
            "sku": row.get("Variant SKU"),
            "price": float(row.get("Variant Price", 0) or 0),
            "option1": row.get("Option1 Value")
        }

        products[handle]["variants"].append(variant)

    # 🔹 STEP 2 — Convert to Shopify-ready format
    shopify_ready_products = []

    for handle, product in products.items():
        shopify_product = {
            "title": product["title"],
            "handle": handle,
            "variants": []
        }

        for v in product["variants"]:
            shopify_product["variants"].append({
                "sku": v["sku"],
                "price": v["price"],
                "option1": v["option1"]
            })

        shopify_ready_products.append(shopify_product)

    # 🔹 STEP 3 — Simulate Shopify Import Logic
    results = []

    for product in shopify_ready_products:
        handle = product["handle"]

        try:
            existing = find_product_by_handle(handle)

            if existing.get("products"):
                product_id = existing["products"][0]["id"]
                update_product(product_id, product)
                results.append({"handle": handle, "status": "updated"})
            else:
                create_product(product)
                results.append({"handle": handle, "status": "created"})

        except Exception as e:
            results.append({"handle": handle, "status": "error", "message": str(e)})

    return {
        "total_products": len(shopify_ready_products),
        "results": results,
        "preview": shopify_ready_products[:2]
    }
