# Ma librairie (Books to Scrape)

![Ma librairie screenshot](screenshots/books.png)

**Live site:** https://marisatahiti.github.io/librairie/

## 1. Purpose
"Ma librairie" is a small bookstore website. A Python script collects 100 books from the practice website [Books to Scrape](https://books.toscrape.com), stores them in a Supabase database, and a web page (`index.html`) displays them as cards with a search bar.

## 2. Data collection
- The data comes from **books.toscrape.com**, a fake bookstore made for practising web scraping.
- `scrape_books.py` runs in Google Colab. It uses `requests` to download the first 5 catalogue pages (20 books per page, so 100 books) and `BeautifulSoup` to read the HTML.
- For each book it collects: the title, the price, the rating (1 to 5 stars), the image link and the link to the book's page.

## 3. Data persistence
- The 100 books are stored in a **Supabase** (PostgreSQL) table called `books`, with the columns `titre`, `prix`, `note`, `image` and `url`.
- The script uses `upsert` with the `url` as the unique key, so running it again updates the books instead of creating duplicates.
- Why a database: the books are collected once and stay available even after Colab is closed, and the website reads them directly instead of scraping the source site every time.
- The website itself stores nothing.

## 4. User interaction
1. Open the website: the books appear as cards (cover, title, price, stars).
2. Type in the search bar to filter the books by title while typing.
3. Click a card to open the book's page on Books to Scrape in a new tab.

## 5. Setup
**To view the website:** open `index.html` in a browser (an internet connection is needed, because the page loads the Supabase library and the books from the internet).

**To run the scraping script again:**
1. Create a free Supabase project and a table `books` with the columns `titre`, `prix`, `note`, `image` and `url`. The column `url` must be unique (needed for `upsert`).
2. Open a new notebook in [Google Colab](https://colab.research.google.com).
3. Install the dependencies in a cell: `!pip install supabase beautifulsoup4 requests` (the same list is in `requirements.txt`).
4. In Colab, open the **Secrets** panel (key icon on the left) and add two secrets: `SUPABASE_URL` and `SUPABASE_KEY`, with the values from your Supabase project. Never write these values in the code or in this repository.
5. Paste the content of `scrape_books.py` into a cell and run it. It prints how many books were sent.
6. In `index.html`, replace `URL_SUPABASE` and `CLE_ANON` with your own project URL and your **public** (publishable) key. Never use a secret key in `index.html`.

## 6. Learning
- I learned the full path of a data project: scrape a website, store the data in a database, then display it on a web page.
- I learned to keep secrets out of the code: the script reads its Supabase credentials from Colab Secrets, and the web page only uses a public key.
- **Challenge:** it was tricky to understand where to put the secret key in the code and where not to. Displaying the book information when you click on a book was also difficult, and I had to redo it.

## 7. Limitations and assistance
Limitations:
- Only the first 5 pages (100 books) of the source site are collected, not the whole catalogue.
- The scraping is run by hand in Colab; it is not scheduled, and `scrape_books.py` only works in Google Colab because it uses `google.colab` for the secrets.
- The website shows all 100 books at once (no pages or filters other than the title search).
- The interface is in French and is a single simple page.

Assistance: I built this project step by step with Claude, an AI assistant, which wrote and explained the code while I tested it. The data comes from Books to Scrape, a website made for practising scraping. Libraries used: `requests`, `BeautifulSoup`, `supabase` (Python) and `supabase-js` (loaded from a CDN in `index.html`).
