"""
knowledge_base.py
-----------------
База на знаење за системот за препорака на филмови.
Содржи: филмови, жанрови, расположенија и правила.
"""

MOVIES = [
    {
        "title": "Inception",
        "genres": ["sci-fi", "thriller", "action"],
        "mood": ["mind-bending", "intense", "exciting"],
        "rating": 8.8,
        "duration": "long",       # short < 100min, medium 100-140, long > 140
        "language": "english",
        "year": 2010,
        "description": "Крадец кој краде тајни преку снови добива шанса за откуп.",
    },
    {
        "title": "The Shawshank Redemption",
        "genres": ["drama"],
        "mood": ["inspiring", "emotional", "calm"],
        "rating": 9.3,
        "duration": "long",
        "language": "english",
        "year": 1994,
        "description": "Приказна за надеж и пријателство во затвор.",
    },
    {
        "title": "The Dark Knight",
        "genres": ["action", "thriller", "drama"],
        "mood": ["intense", "exciting", "dark"],
        "rating": 9.0,
        "duration": "long",
        "language": "english",
        "year": 2008,
        "description": "Бетмен се соочува со Џокерот во Готам Сити.",
    },
    {
        "title": "Interstellar",
        "genres": ["sci-fi", "drama", "adventure"],
        "mood": ["mind-bending", "emotional", "inspiring"],
        "rating": 8.6,
        "duration": "long",
        "language": "english",
        "year": 2014,
        "description": "Астронаути патуваат низ вселената за да го спасат човештвото.",
    },
    {
        "title": "The Grand Budapest Hotel",
        "genres": ["comedy", "adventure", "drama"],
        "mood": ["fun", "light", "quirky"],
        "rating": 8.1,
        "duration": "medium",
        "language": "english",
        "year": 2014,
        "description": "Авантурите на легендарен консиерж и неговиот протеже.",
    },
    {
        "title": "Parasite",
        "genres": ["thriller", "drama", "comedy"],
        "mood": ["intense", "dark", "mind-bending"],
        "rating": 8.5,
        "duration": "long",
        "language": "korean",
        "year": 2019,
        "description": "Сиромашно семејство се инфилтрира во живот на богато семејство.",
    },
    {
        "title": "The Lion King",
        "genres": ["animation", "adventure", "drama"],
        "mood": ["inspiring", "emotional", "fun"],
        "rating": 8.5,
        "duration": "short",
        "language": "english",
        "year": 1994,
        "description": "Млад лав се бори за своето кралство.",
    },
    {
        "title": "Avengers: Endgame",
        "genres": ["action", "sci-fi", "adventure"],
        "mood": ["exciting", "emotional", "intense"],
        "rating": 8.4,
        "duration": "long",
        "language": "english",
        "year": 2019,
        "description": "Суперхероите се обидуваат да го поништат делото на Танос.",
    },
    {
        "title": "La La Land",
        "genres": ["romance", "drama", "musical"],
        "mood": ["emotional", "inspiring", "light"],
        "rating": 8.0,
        "duration": "medium",
        "language": "english",
        "year": 2016,
        "description": "Љубовна приказна меѓу аспирантски актер и џез музичар во ЛА.",
    },
    {
        "title": "The Silence of the Lambs",
        "genres": ["thriller", "horror", "drama"],
        "mood": ["intense", "dark", "mind-bending"],
        "rating": 8.6,
        "duration": "medium",
        "language": "english",
        "year": 1991,
        "description": "Млад агент на FBI соработува со канибал за да фати сериски убиец.",
    },
    {
        "title": "Toy Story",
        "genres": ["animation", "comedy", "adventure"],
        "mood": ["fun", "light", "inspiring"],
        "rating": 8.3,
        "duration": "short",
        "language": "english",
        "year": 1995,
        "description": "Играчките оживуваат кога нивниот сопственик не е дома.",
    },
    {
        "title": "Spirited Away",
        "genres": ["animation", "fantasy", "adventure"],
        "mood": ["mind-bending", "inspiring", "emotional"],
        "rating": 8.6,
        "duration": "medium",
        "language": "japanese",
        "year": 2001,
        "description": "Девојче се залутува во свет на духови.",
    },
    {
        "title": "Pulp Fiction",
        "genres": ["thriller", "drama", "comedy"],
        "mood": ["intense", "quirky", "dark"],
        "rating": 8.9,
        "duration": "long",
        "language": "english",
        "year": 1994,
        "description": "Испреплетени приказни за криминалци во ЛА.",
    },
    {
        "title": "The Notebook",
        "genres": ["romance", "drama"],
        "mood": ["emotional", "calm", "light"],
        "rating": 7.8,
        "duration": "medium",
        "language": "english",
        "year": 2004,
        "description": "Епска љубовна приказна меѓу момче и девојче од различни светови.",
    },
    {
        "title": "Get Out",
        "genres": ["horror", "thriller", "drama"],
        "mood": ["intense", "dark", "mind-bending"],
        "rating": 7.7,
        "duration": "medium",
        "language": "english",
        "year": 2017,
        "description": "Афро-американец открива мрачни тајни кај семејството на девојката.",
    },
    {
        "title": "Forrest Gump",
        "genres": ["drama", "romance", "comedy"],
        "mood": ["inspiring", "emotional", "fun"],
        "rating": 8.8,
        "duration": "long",
        "language": "english",
        "year": 1994,
        "description": "Живот на едноставен човек кој случајно станува дел од историски настани.",
    },
    {
        "title": "Goodfellas",
        "genres": ["drama", "thriller"],
        "mood": ["intense", "exciting", "dark"],
        "rating": 8.7,
        "duration": "long",
        "language": "english",
        "year": 1990,
        "description": "Успон и пад на мафијаш во Њу Јорк.",
    },
    {
        "title": "Coco",
        "genres": ["animation", "adventure", "drama"],
        "mood": ["emotional", "fun", "inspiring"],
        "rating": 8.4,
        "duration": "medium",
        "language": "english",
        "year": 2017,
        "description": "Момче патува во земјата на мртвите за да го открие своето потекло.",
    },
]

 
GENRE_OPTIONS = [
    "action", "drama", "comedy", "thriller",
    "sci-fi", "romance", "horror", "animation",
    "adventure", "fantasy", "musical"
]

MOOD_OPTIONS = [
    "exciting", "emotional", "fun", "intense",
    "inspiring", "calm", "mind-bending", "dark",
    "light", "quirky"
]

DURATION_OPTIONS = ["short", "medium", "long"]

LANGUAGE_OPTIONS = ["english", "korean", "japanese", "any"]

RATING_OPTIONS = ["7+", "8+", "8.5+", "9+"]
