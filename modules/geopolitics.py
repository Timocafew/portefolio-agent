"""
Actu géopolitique + prix des matières premières surveillées.

Le lien "cette news impacte ce secteur de mon portefeuille" est fait ensuite
par le modèle (voir briefing.py) — ce module se contente de rassembler la
matière première brute (titres d'articles + prix), sans interprétation.

NewsAPI.org offre un tier gratuit limité (100 requêtes/jour, articles < 1 mois).
Pour un usage plus poussé, envisage GDELT (gratuit, pas de clé) en complément.
"""

import requests
from modules.market_data import get_commodity_prices


def get_geopolitical_headlines(newsapi_key: str, keywords: list[str], page_size: int = 10) -> list[str]:
    if not newsapi_key:
        return ["(NewsAPI non configuré — ajoute newsapi_key dans config.yaml)"]

    query = " OR ".join(keywords)
    url = "https://newsapi.org/v2/everything"
    resp = requests.get(
        url,
        params={
            "q": query,
            "language": "fr",
            "sortBy": "publishedAt",
            "pageSize": page_size,
            "apiKey": newsapi_key,
        },
        timeout=10,
    )
    resp.raise_for_status()
    articles = resp.json().get("articles", [])
    return [f"{a['title']} ({a['source']['name']})" for a in articles]


def get_commodities_snapshot(tickers: list[str]) -> dict[str, float]:
    return get_commodity_prices(tickers)
