import requests
from bs4 import BeautifulSoup
from supabase import create_client
from google.colab import userdata

supabase = create_client(
    userdata.get("SUPABASE_URL"),
    userdata.get("SUPABASE_KEY"),
)

NOTES = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
BASE = "https://books.toscrape.com/catalogue/"
books = []

for page in range(1, 6):
    r = requests.get(f"{BASE}page-{page}.html")
    r.encoding = "utf-8"
    soup = BeautifulSoup(r.text, "html.parser")

    for item in soup.select("article.product_pod"):
        books.append({
            "titre": item.h3.a["title"],
            "prix": float(item.select_one(".price_color").text.replace("£", "").replace("Â", "")),
            "note": NOTES[item.p["class"][1]],
            "image": "https://books.toscrape.com/" + item.img["src"].replace("../", ""),
            "url": BASE + item.h3.a["href"],
        })

supabase.table("books").upsert(books, on_conflict="url").execute()
print(f"{len(books)} livres envoyés")
