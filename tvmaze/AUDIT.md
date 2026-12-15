# AUDIT — Show Finder (TVmaze API)

## How the audit was run

I ran the audit prompt from the submission guidelines with Claude (Anthropic's AI assistant), which inspected the project files as a read-only check (nothing was run, committed or pushed). I then read the findings myself and decided what needed action. This file contains no secrets or sensitive details.

## What was checked

- All project files: index.html, README.md, .gitignore, screenshots/.
- Secrets, credentials, e-mail addresses, phone numbers and personal names in the code and docs.
- Files that should not be published (local configuration, caches, dependency folders, generated files, hidden files).
- .gitignore rules, setup instructions, dependencies, and README coverage of the required sections.
- That the README matches the code (4 tabs, 24 top shows, 5 countries, favorites in localStorage, closing the detail window).
- External resources loaded by the page, and how data from the API is inserted into the page.

## Findings and my decisions

| # | Type | Finding | Location | My decision |
|---|---|---|---|---|
| 1 | Confirmed (no issue) | No secret key, password, e-mail or phone number in any file. The TVmaze API needs no key. | all files | Nothing to fix |
| 2 | Confirmed (no issue) | No external script, library or font is loaded. The only external address is the TVmaze API. No cache, dependency or generated files. The .gitignore is suitable. | index.html | Nothing to fix |
| 3 | Confirmed (no issue) | Text coming from the API (names, summaries, cast, episode titles) is made safe with the `esc` function, and HTML tags are removed from summaries. | index.html | Nothing to fix |
| 4 | Possible concern | A few values from the API are inserted without that protection: image links, ratings and season/episode numbers. They come from the TVmaze API, not from visitors, so the risk is low. | index.html, lines 147, 150, 185, 294, 297, 310 | Accepted. I did not change code that works; listed as a known limitation |
| 5 | Possible concern | Favorites are saved in localStorage under the generic name `favorites`. My other sites on the same github.io address share the same browser storage, so the name could clash with another project. | index.html, lines 123 and 136 | Accepted. A more specific name (for example `showfinder-favorites`) would be the improvement |

## Second check

I repeated the secret and personal-data search on the final folder, including this file and the README: no matches. No files were changed after the audit, so the findings above still stand. No new issue.

## Remaining limitations / not verified

- **Git:** this audit was run on a folder, so there was no Git history or list of tracked files to inspect. I will check the repository on GitHub after uploading.
- **Other repository:** the live site is published from a separate repository (`TV-MAZE`). I did not audit that repository's contents.
- The page was not executed during the audit, only read.
- Finding no issues does not prove the project is safe.
