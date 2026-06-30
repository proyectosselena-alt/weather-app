import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

print("Books found:")
for i, book in enumerate(books[:10], 1):
    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_="price_color").text
    print(f"{i}. {title} - {price}")
