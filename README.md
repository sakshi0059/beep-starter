# Job Feed (Beep hiring task, backend track)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed, and `app.py` serves it as a search API.

## Run

    pip install -r requirements.txt
    pip install pytest
    python -m pytest -q
    python app.py

## API

    GET /jobs?city=Pune&q=analyst

- city: matches after cleaning, so "pune", "PUNE" and "Bangalore" all work
- q: case-insensitive match on the job title
- fresher_only: defaults to true, send fresher_only=false to see all jobs

Returns JSON with `count` and `jobs`, newest first.

## Live

https://beep-starter.onrender.com/jobs?city=Pune&q=analyst

Hosted on Render's free plan, so the first request after idle can take up to a minute.

## More

See NOTES.md for what broke, what I changed, and what I did not do.