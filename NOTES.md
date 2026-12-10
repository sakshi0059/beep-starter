What broke: `min_years` took the LAST number, so "0-2 yrs" became 2 and "1-3 years" became 3, dropping those freshers. `normalize_city` looked up aliases using raw text, so "bangalore" worked but "Bangalore" did not. `dedupe` compared raw company/title/city, so case differences and tracking links hid duplicates.

What I changed: `min_years` returns the smallest number. `normalize_city` lowercases before alias lookup and collapses extra spaces. `dedupe` keys on lowercased company, title, normalized city and URL without the query string.

Added: `search()` in `jobfeed/feed.py` (cleaning, fresher filter, city, title substring, newest first), a Flask `GET /jobs?city=&q=` in `app.py` (optional `fresher_only=false`), and `tests/test_search.py`. Existing tests are untouched.

Judgment call: I included the cleaned URL in the deduplication key. Using only company + title + city would drop 94 posts with different URLs that appear to be separate jobs. Including the URL removes exactly 25 tracking duplicates (325 to 300). The stricter rule can be implemented by changing one line in `_dedupe_key`.

Result: 300 posts after deduplication, 206 in the fresher feed.

Live: https://beep-starter.onrender.com/jobs?city=Pune&q=analyst (Render free plan; the first request after inactivity can take up to a minute).

What I did not do: No pagination or caching, and no frontend. Existing data quirks, such as "Senior Software Engineer" marked as Fresher, are left unchanged because the data is fictional.

Thrown away: No repository files. I dropped the idea of a separate deduplication pass in `search()` and reused `dedupe()`.

Tools: Used Claude to review my implementation, check whether my changes were correct, and identify potential bugs. I ran the tests and API locally and on Render, and reviewed the code myself.