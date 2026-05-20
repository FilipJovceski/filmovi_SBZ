"""
inference_engine.py
-------------------
Мотор за инференција — срцето на системот базиран на знаење.
Ги применува правилата врз базата на знаење за да генерира препораки.
"""

from knowledge_base import MOVIES



def infer_recommendations(preferences: dict) -> list:
    """
    Го оценува секој филм врз основа на корисничките преференции.
    Правила:
      +3 за секој совпаднат жанр
      +2 за секое совпаднато расположение
      +2 ако траењето се совпаѓа
      +1 ако јазикот се совпаѓа (или 'any')
      +1 ако рејтингот го надминува минималниот праг
    """
    scored = []

    for movie in MOVIES:
        score = 0
        reasons = []

        #  1: Жанрови
        user_genres = preferences.get("genres", [])
        matched_genres = [g for g in user_genres if g in movie["genres"]]
        if matched_genres:
            score += len(matched_genres) * 3
            reasons.append(f"Жанр: {', '.join(matched_genres)}")

        #  2: Расположение
        user_moods = preferences.get("moods", [])
        matched_moods = [m for m in user_moods if m in movie["mood"]]
        if matched_moods:
            score += len(matched_moods) * 2
            reasons.append(f"Расположение: {', '.join(matched_moods)}")

        #  3: Траење
        user_duration = preferences.get("duration")
        if user_duration and movie["duration"] == user_duration:
            score += 2
            reasons.append(f"Траење: {user_duration}")

        #  4: Јазик
        user_language = preferences.get("language", "any")
        if user_language == "any" or movie["language"] == user_language:
            score += 1
            if user_language != "any":
                reasons.append(f"Јазик: {user_language}")

        #  5: Минимален рејтинг
        min_rating = preferences.get("min_rating", 0)
        if movie["rating"] >= min_rating:
            score += 1
            reasons.append(f"Рејтинг: {movie['rating']}")

        if score > 0:
            scored.append({
                "movie": movie,
                "score": score,
                "reasons": reasons,
            })

    scored.sort(key=lambda x: (x["score"], x["movie"]["rating"]), reverse=True)
    return scored


def parse_rating(rating_str: str) -> float:
    """Претвора '8+' во 8.0"""
    return float(rating_str.replace("+", ""))


def explain_recommendation(result: dict) -> str:
    """Генерира објаснување зошто е препорачан филмот."""
    movie = result["movie"]
    reasons = result["reasons"]
    score = result["score"]

    lines = [
        f"  Наслов   : {movie['title']} ({movie['year']})",
        f"  Рејтинг  : ⭐ {movie['rating']}",
        f"  Жанрови  : {', '.join(movie['genres'])}",
        f"  Траење   : {movie['duration']}",
        f"  Јазик    : {movie['language']}",
        f"  Опис     : {movie['description']}",
        f"  Совпаѓа  : {' | '.join(reasons)}",
        f"  Поени    : {score}",
    ]
    return "\n".join(lines)
