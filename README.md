# AI Programming: Submission

Three small projects built step by step with Claude, an AI assistant. Each project has its own folder with a README (purpose, data collection, data persistence, user interaction, setup, learning, limitations and assistance), a screenshot and an AUDIT.md.

| # | Project | What it is | Folder | Live site |
|---|---------|------------|--------|-----------|
| 1 | Momentum Dash replica | "Focus Tab", a Chrome extension that replaces the new-tab page with a photo of French Polynesia, a clock, a to-do list and ambient sounds | [momentum-dash](momentum-dash/) | Not applicable (loaded as an unpacked Chrome extension, see its README) |
| 2 | Books to Scrape | A Python script collects 100 books, stores them in a Supabase database, and a web page displays them with a search bar | [books-to-scrape](books-to-scrape/) | https://marisatahiti.github.io/librairie/ |
| 3 | TVmaze API | "Show Finder", a web page that uses the TVmaze API to find shows, see the TV timetable and save favorites | [tvmaze](tvmaze/) | https://marisatahiti.github.io/TV-MAZE/ |

## Audit

Before publishing, I ran the audit prompt from the submission guidelines on each project with Claude, read the findings, decided what needed action, and wrote the result in the AUDIT.md of each folder:
- [momentum-dash/AUDIT.md](momentum-dash/AUDIT.md)
- [books-to-scrape/AUDIT.md](books-to-scrape/AUDIT.md)
- [tvmaze/AUDIT.md](tvmaze/AUDIT.md)

No secrets are published in this repository. The only key in the code is the public (publishable) Supabase key of the books website, which is designed to be public.
