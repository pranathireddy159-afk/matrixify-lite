import requests

SHOP_NAME = "your-store-name"
ACCESS_TOKEN = "your-admin-api-token"

BASE_URL = f"https://{SHOP_NAME}.myshopify.com/admin/api/2023-10"

headers = {
    "X-Shopify-Access-Token": ACCESS_TOKEN,
    "Content-Type": "application/json"
}

def find_product_by_handle(handle):
    url = f"{BASE_URL}/products.json?handle={handle}"
    response = requests.get(url, headers=headers)
    return response.json()

def create_product(product_data):
    url = f"{BASE_URL}/products.json"
    response = requests.post(url, json={"product": product_data}, headers=headers)
    return response.json()


def update_product(product_id, product_data):
    url = f"{BASE_URL}/products/{product_id}.json"
    response = requests.put(url, json={"product": product_data}, headers=headers)
    return response.json()
