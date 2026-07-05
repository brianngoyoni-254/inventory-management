import requests

BASE_URL = "https://world.openfoodfacts.org/api/v0/product"


def fetch_product_by_barcode(barcode):
    """
    Fetch product data from OpenFoodFacts API
    """

    url = f"{BASE_URL}/{barcode}.json"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        # Check if API returned a valid product
        product = data.get("product")

        if not product:
            return None

        return {
            "barcode": barcode,
            "product_name": product.get("product_name", "Unknown"),
            "brand": product.get("brands", "Unknown"),
            "ingredients": product.get("ingredients_text", "Not available")
        }

    except requests.exceptions.RequestException:
        # Handles network errors (timeout, connection issues, etc.)
        return None

    except Exception:
        # Handles unexpected errors safely
        return None