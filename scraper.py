import requests
from bs4 import BeautifulSoup

url = "https://www.antena3.ro"
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

articles = soup.find_all("article", class_="main")

print("Top Antena 3 stories:")
for i, article in enumerate(articles[:10], 1):
    title = article.find("h3")
    if title:
        print(f"{i}. {title.text.strip()}")