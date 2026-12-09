# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Live Backend API (Render)
- `GET /jobs`: https://job-feed-fix.onrender.com/jobs
- Example filter: https://job-feed-fix.onrender.com/jobs?city=Pune&q=analyst
