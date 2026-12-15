# AUDIT — Ma librairie (Books to Scrape)

## How the audit was run

I ran the audit prompt from the submission guidelines with Claude (Anthropic's AI assistant), which inspected the project files as a read-only check (nothing was run, committed or pushed). I then read the findings myself, checked the database settings in the Supabase dashboard with Claude's guidance, and decided what needed action. This file contains no secrets or sensitive details.

## What was checked

- All project files: index.html, scrape_books.py, requirements.txt, .gitignore, README.md, screenshots/.
- Secrets, credentials, e-mail addresses, phone numbers and personal names in the code and docs (key values were masked during the check).
- Files that should not be published (local configuration, caches, dependency folders, generated files, hidden files).
- .gitignore rules, setup instructions, dependencies, and README coverage of the required sections.
- That the README matches the code (search while typing, cards open in a new tab, the website only reads data).
- Supabase access rules for the table `books`, in the Supabase dashboard.

## Findings and my decisions

| # | Type | Finding | Location | My decision |
|---|---|---|---|---|
| 1 | Confirmed (no issue) | No secret key, password, e-mail or phone number in any file. The script reads its Supabase credentials from Colab Secrets. | scrape_books.py | Nothing to fix |
| 2 | Confirmed (expected) | index.html contains the Supabase project address and a public (publishable) key. This key is designed to be used in a web page. | index.html, lines 20-21 | Kept. The README tells readers to use only a public key there |
| 3 | Checked | Because the public key is visible, the table must not be writable by visitors. In Supabase, Row Level Security is enabled on `books` and the only rule is "Lecture publique", for SELECT (read only). No rule allows insert, update or delete. | Supabase dashboard | No change needed |
| 4 | Possible concern | Book titles, links and images from the database are inserted into the page as raw HTML. If the data contained code, it would run. The risk is low: the data comes from my own scraping of a practice website, and visitors cannot write to the table (see #3). | index.html, lines 29-33 | Accepted. I did not change code that works; listed as a known limitation |
| 5 | Possible concern | The Supabase library is loaded from a CDN without a fixed version (`@2`), so it could change over time. | index.html, line 6 | Accepted for this project; a pinned version would be the improvement |
| 6 | Improvement | The README did not link to the live website. | README.md | Fixed: link added at the top |

## Second check (after the README fix)

I repeated the checks on the final folder: no secrets or personal data in any file, no unwanted files, the .gitignore is suitable, the README has all 7 sections with the screenshot and the live-site link. No new issue.

## Third check (after uploading to GitHub)

I looked at the repository on GitHub and found problems with the upload itself:

1. **Files in the wrong place.** The first time, the files landed at the root of the repository instead of inside the `books-to-scrape` folder, and the root README was replaced by this project's README. I deleted the six misplaced files and uploaded the unzipped folder again. It is now correctly at `books-to-scrape/`. The misplaced files had the same content as the final ones (no secrets), but they still exist in the Git history.
2. **.gitignore missing.** The upload skipped it (files starting with a dot were not sent). I created it directly on GitHub with the same content.
3. After these fixes, the folder on GitHub contains all expected files, and the README shows the screenshot and the live-site link.
4. I tried the GitHub code search in the repository for secret-looking words. It returned no results, but GitHub said the repository was still being indexed, so this check is inconclusive and I did not rely on it.

## Remaining limitations / not verified

- **Git:** I did not run Git commands to inspect the full commit history or the list of tracked files; I checked the files visually on GitHub.
- **Supabase:** the dashboard also showed an "API DISABLED" label next to the table. I could not explain it. The website does display all 100 books, so reading the data works.
- **Colab Secrets:** I did not look at their values (and should not). I only confirmed that the script does not contain them.
- **Other repository:** the live site is also published from a separate repository (`librairie`). I did not audit that repository's contents.
- The code was not executed during the audit, only read.
- Finding no issues does not prove the project is safe.
