import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/catalogue/category/books_1/index.html"

response = requests.get(url)
print(response.status_code)
soup = BeautifulSoup(response.text, "html.parser")
products = []
items = soup.select("article.product_pod")
print(f"Productos encontrados: {len(items)}")
for item in items:
    title = item.select_one("h3 a")["title"]
    price = item.select_one(".price_color").text
    availability = item.select_one(".availability").text.strip()
    link = item.select_one("h3 a")["href"]
    products.append({
        "title": title,
        "price": price,
        "availability": availability,
        "link": f"https://books.toscrape.com/catalogue/{link}"
    })

df = pd.DataFrame(products)
print(df.head())
df.to_csv("books.csv", index=False)
print("Scraping terminado ")