# Notes

- **What broke:** `normalize_city` missed capitalized aliases (`"Bangalore"`), `min_years` took the last number (`"0-2 yrs"` -> `2`), and `dedupe` was case-sensitive.
- **What changed (fixes):** Lowercased `normalize_city` alias lookup, switched `min_years` to `min(...)`, and normalized `(company, title, normalize_city(city))` in `dedupe`.
- **What changed (backend):** Added `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py` (sorted newest first) and `GET /jobs` in `app.py` with `requirements.txt`.
- **What I threw away:** URL-based deduplication, since normalized `(company, title, city)` already catches duplicates including `?utm_source=feed` copies.
- **Known trade-off:** `dedupe` keeps the first copy, so in 12 duplicate groups a later fresher copy is dropped; left unchanged to follow the spec's definition of a duplicate.
