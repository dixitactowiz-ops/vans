import json
import jmespath
from urllib.parse import urljoin

with open("vans.json", "r", encoding="utf-8") as f:
    data = json.load(f)

base_url = "https://www.vans.com"

products = jmespath.search("products", data)

finalobject = []

for product in products:

    name = product.get("name")

    # Product URL
    product_path = product.get("url")
    product_url = urljoin(base_url, product_path)

    # Images
    images = []
    gallery = product.get("gallery", [])

    for img in gallery:
        if img.get("src"):
            images.append(img.get("src"))

    # Prices
    price_data = product.get("price", {})

    low_original = price_data.get("lowOriginal")
    high_original = price_data.get("highOriginal")
    low_current = price_data.get("lowCurrent")
    high_current = price_data.get("highCurrent")

    price = {
        "lowOriginal": low_original,
        "highOriginal": high_original,
        "lowCurrent": low_current,
        "highCurrent": high_current
    }

    # Discount
    discount = None

    if high_original is not None and high_current is not None:
        discount = high_original - high_current

    # Final Product Object
    product_obj = {
        "name": name,
        "image_url": images,
        "product_url": product_url,
        "price": price,
        "discount": discount
    }

    finalobject.append(product_obj)

# Save JSON
with open("vansdata.json", "w", encoding="utf-8") as f:
    json.dump(finalobject, f, indent=4, ensure_ascii=False)

print("Data saved successfully")