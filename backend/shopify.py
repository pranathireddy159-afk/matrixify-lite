import requests
import os
from dotenv import load_dotenv

load_dotenv()

STORE = os.getenv("SHOPIFY_STORE")
TOKEN = os.getenv("SHOPIFY_TOKEN")

HEADERS = {
    "X-Shopify-Access-Token": TOKEN,
    "Content-Type": "application/json"
}

def find_product_by_handle(handle):
    url = f"https://{STORE}/admin/api/2023-10/products.json?handle={handle}"
    r = requests.get(url, headers=HEADERS)
    products = r.json().get("products", [])
    return products[0] if products else None


def create_product(product):
    url = f"https://{STORE}/admin/api/2023-10/products.json"
    data = {"product": product}
    r = requests.post(url, json=data, headers=HEADERS)
    return r.json()


def update_product(product_id, product):
    url = f"https://{STORE}/admin/api/2023-10/products/{product_id}.json"
    r = requests.put(url, json={"product": product}, headers=HEADERS)
    return r.json()


def sync_products(products):
    summary = {"created": 0, "updated": 0}

    for handle, product in products.items():
        existing = find_product_by_handle(handle)

        if existing:
            update_product(existing["id"], product)
            summary["updated"] += 1
        else:
            create_product(product)
            summary["created"] += 1

    return summary
