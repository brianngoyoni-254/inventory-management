import requests

BASE_URL = "https://world.openfoodfacts.org/api/v0/product"

def fetch_product_by_barcode(barcode):
    """
    Fetch product data from OpenFoodFacts API
    """

    url = f"{BASE_URL}/{barcode}.json"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code != 200:
            return None

        data = response.json()

        # Check if product exists
        if data.get("status") != 1:
            return None

        product = data.get("product", {})

        return {
            "barcode": barcode,
            "product_name": product.get("product_name", "Unknown"),
            "brand": product.get("brands", "Unknown"),
            "ingredients": product.get("ingredients_text", "Not available")
        }

    except Exception:
        return None