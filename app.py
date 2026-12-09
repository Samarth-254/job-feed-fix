import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "jobs.json")
JOBS = load(DATA_PATH)


@app.get("/jobs")
def get_jobs():
    """Return filtered job posts as JSON, sorted newest first."""
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_param = request.args.get("fresher_only", "true").strip().lower()
    fresher_only = fresher_param not in ("false", "0", "no")
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return jsonify(results)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
