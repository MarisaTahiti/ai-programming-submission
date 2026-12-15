# Show Finder (TVmaze API)

![Show Finder screenshot](screenshots/tvmaze.png)

**Live site:** https://marisatahiti.github.io/TV-MAZE/

## 1. Purpose
Show Finder is a one-page website to explore TV shows with the free TVmaze API. It shows the best-rated shows, lets you search for a show, shows what is on TV on a given day in a given country, and lets you save your favorite shows.

## 2. Data collection
- All the data comes from the public [TVmaze API](https://www.tvmaze.com/api). No account and no API key are needed.
- The page calls the API directly from the browser with `fetch`:
  - `/shows?page=0` for the list of shows (the page keeps the 24 best-rated ones);
  - `/search/shows?q=...` to search a show by name;
  - `/schedule?country=...&date=...` for the TV timetable of a day;
  - `/shows/{id}?embed[]=cast&embed[]=episodes` for the details of one show (cast and episodes).
- Posters and photos are images hosted by TVmaze.

## 3. Data persistence
- The only thing stored is the list of **favorite shows**, in the browser's `localStorage` under the key `favorites`. For each favorite it keeps the show's id, name, image and rating.
- Why: it is the simplest way to keep favorites between visits, with no server, no database and no account.
- The favorites stay in my browser only: they are not shared and not sent anywhere. All other data is loaded live from the API and is not stored.

## 4. User interaction
The page has four tabs:
1. **Top shows**: the best-rated shows.
2. **Search**: type a show name (for example "Friends") and press Search.
3. **Today on TV**: choose a day and a country (United States, United Kingdom, France, Canada or Australia) to see a timetable of the episodes on air.
4. **Favorites**: the shows I saved.

Click the heart on a card to add or remove a favorite. Click a show to open a detail window with the poster, rating, status, network, genres, summary, weekly schedule, next episodes, main cast and latest episodes. Click "Close" or outside the window to close it.

## 5. Setup
No installation, dependencies or configuration are needed, because it is a single HTML file.
1. Download or clone this repository.
2. Open `tvmaze/index.html` in a web browser.

An internet connection is required, because the data is loaded from the TVmaze API.

## 6. Learning
- I learned how to connect a web page to a public API with `fetch` and to use the answer (list of shows, search, schedule, details).
- I learned how to save data in the browser with `localStorage` to keep favorites.
- **Challenge:** the show summaries from TVmaze contain HTML tags such as `<p>`. I had to remove the tags and make the text safe before showing it on the page.

## 7. Limitations and assistance
Limitations:
- "Top shows" only uses the first page of shows returned by the API, so it is not a ranking of all TV shows.
- The timetable is available for 5 countries only.
- Favorites are saved in one browser only and are lost if the browser data is cleared.
- Needs an internet connection; no user accounts.
- The interface is in English and is a single page.

Assistance: I built this project step by step with Claude, an AI assistant, which wrote and explained the code while I tested it. The data comes from the TVmaze API. No external library or framework is used.
