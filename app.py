"""Small Flask API: GET /jobs?city=Pune&q=analyst"""
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()


@app.get("/jobs")
def jobs():
    fresher = request.args.get("fresher_only", "true").lower() not in ("false", "0", "no")
    results = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"), fresher_only=fresher)
    return jsonify(count=len(results), jobs=results)


@app.get("/")
def index():
    return jsonify(message="Try /jobs?city=Pune&q=analyst")


if __name__ == "__main__":
    app.run(debug=True)
