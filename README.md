Shopify Product Import Tool (Mini Matrixify):

Project Overview:

This project is a simplified version of Matrixify, a Shopify product import tool. It allows users to upload a CSV file containing product data, preview the parsed products, and simulate creating or updating those products in a Shopify store.
The system demonstrates how product and variant data can be processed and structured before being sent to the Shopify Admin API.

Features:

Upload product CSV file from a web interface
Parse CSV and group variants under the correct product
Convert product data into Shopify API format
Check if a product already exists using the product handle
Create new products or update existing ones
Display import results summary

Tech Stack:

Frontend: HTML, JavaScript
Backend: FastAPI (Python)
Libraries Used:
pandas (CSV parsing)
requests (Shopify API calls)
uvicorn (server)

How It Works:

The user uploads a CSV file from the frontend.
The backend reads the file using pandas.
Each row is treated as a product variant.
Variants are grouped under a single product using the product Handle.
The grouped data is converted into Shopify product format.
For each product:
If it exists in Shopify → it is updated
If it does not exist → it is created
The system returns a summary of created and updated products.

Assumptions:

Product Handle uniquely identifies a product
Variant SKU uniquely identifies a variant
Only fields present in the CSV are updated (merge logic)
Missing fields are not overwritten

How to Run the Project:

Backend:
cd backend
python3 -m venv venv
source venv/bin/activate
pip install fastapi uvicorn pandas requests python-multipart
uvicorn main:app --reload
Backend runs at:
http://127.0.0.1:8000

Frontend:
Open a new terminal:
cd frontend
python3 -m http.server 5500
Open in browser:
http://localhost:5500

Example CSV Format:

Handle,Title,Variant SKU,Variant Price,Option1 Value
tshirt-basic,Basic T-Shirt,TS-S,500,S
tshirt-basic,Basic T-Shirt,TS-M,500,M
hoodie-comfy,Comfy Hoodie,HD-S,900,S

Import Logic Explanation:

This project follows a merge-based import approach similar to Shopify tools:
Products are matched using the Handle
Variants are matched using the SKU
If a product already exists in Shopify, it is updated
If it does not exist, a new product is created
Only the fields present in the CSV are updated
Missing fields in the CSV are left unchanged in Shopify
This ensures that existing product data is not accidentally overwritten.
