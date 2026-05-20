"""
app.py
------
Отвори: http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify
from knowledge_base import GENRE_OPTIONS, MOOD_OPTIONS, DURATION_OPTIONS, LANGUAGE_OPTIONS, RATING_OPTIONS
from inference_engine import infer_recommendations, parse_rating, explain_recommendation

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html",
        genres=GENRE_OPTIONS,
        moods=MOOD_OPTIONS,
        durations=DURATION_OPTIONS,
        languages=LANGUAGE_OPTIONS,
        ratings=RATING_OPTIONS,
    )


@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.json

    preferences = {
        "genres":     data.get("genres", []),
        "moods":      data.get("moods", []),
        "duration":   data.get("duration", "medium"),
        "language":   data.get("language", "any"),
        "min_rating": parse_rating(data.get("min_rating", "7+")),
    }

    results = infer_recommendations(preferences)
    top = results[:5]

    output = []
    for r in top:
        m = r["movie"]
        output.append({
            "title":       m["title"],
            "year":        m["year"],
            "rating":      m["rating"],
            "genres":      m["genres"],
            "mood":        m["mood"],
            "duration":    m["duration"],
            "language":    m["language"],
            "description": m["description"],
            "reasons":     r["reasons"],
            "score":       r["score"],
        })

    return jsonify({"results": output, "total": len(results)})


if __name__ == "__main__":
    print("\n🎬  Систем за препорака на филмови")
    print("    Отвори го во браузер: http://localhost:5000\n")
    app.run(debug=True)
