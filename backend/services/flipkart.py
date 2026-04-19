from utils.http import safe_get
from backend.config import RAPIDAPI_KEY

def fetch_flipkart(query):
    url = "https://real-time-flipkart-data.p.rapidapi.com/search"

    headers = {
        "x-rapidapi-host": "real-time-flipkart-data.p.rapidapi.com",
        "x-rapidapi-key": RAPIDAPI_KEY
    }

    data = safe_get(url, headers=headers, params={"q": query, "page": 1})

    if not data:
        return []

    products = []

    for item in data.get("data", {}).get("products", []):
        products.append({
            "name": item.get("title"),
            "price": item.get("price", 0),
            "rating": item.get("rating", 0),
            "reviews": item.get("review_count", 0),
            "link": item.get("product_url", ""),
            "platform": "Flipkart"
        })

    return products