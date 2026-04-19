import requests
from backend.config import RAPIDAPI_KEY, AMAZON_HOST

def fetch_amazon_products(query):
    url = "https://real-time-amazon-data.p.rapidapi.com/search"

    headers = {
        "x-rapidapi-key": RAPIDAPI_KEY,
        "x-rapidapi-host": AMAZON_HOST
    }

    params = {
        "query": query,
        "country": "US"
    }

    try:
        res = requests.get(url, headers=headers, params=params, timeout=10)

        if res.status_code != 200:
            print("Amazon API failed:", res.text)
            return []

        data = res.json()

        products = []

        # SAFE parsing (API may vary slightly)
        for item in data.get("data", {}).get("products", []):
            products.append({
                "name": item.get("product_title"),
                "price": item.get("product_price", 0),
                "rating": float(item.get("product_star_rating") or 0),
                "reviews": int(item.get("product_num_ratings") or 0),
                "link": item.get("product_url"),
                "platform": "Amazon"
            })

        return products

    except Exception as e:
        print("Amazon ERROR:", e)
        return []