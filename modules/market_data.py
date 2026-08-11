"""
Récupération des prix de marché.

- Actions / ETF / matières premières (futures) : yfinance (gratuit, données Yahoo Finance)
- Crypto : CoinGecko (gratuit, pas de clé API nécessaire pour l'usage basique)

Limite à connaître : yfinance n'est pas une API officielle garantie dans le temps
(scraping de Yahoo Finance) — suffisant pour un usage perso, pas pour du trading
haute fréquence.
"""

import yfinance as yf
import requests


def get_stock_history(ticker: str, period: str = "3mo") -> "pandas.DataFrame":
    return yf.Ticker(ticker).history(period=period)


def get_current_price(ticker: str) -> float:
    hist = yf.Ticker(ticker).history(period="1d")
    if hist.empty:
        raise ValueError(f"Pas de données pour {ticker}")
    return float(hist["Close"].iloc[-1])


def get_crypto_price(coin_id: str, vs_currency: str = "usd") -> float:
    """coin_id au format CoinGecko, ex: 'bitcoin', 'ethereum'."""
    url = "https://api.coingecko.com/api/v3/simple/price"
    resp = requests.get(url, params={"ids": coin_id, "vs_currencies": vs_currency}, timeout=10)
    resp.raise_for_status()
    return resp.json()[coin_id][vs_currency]


def get_commodity_prices(tickers: list[str]) -> dict[str, float]:
    """tickers Yahoo Finance, ex: 'CL=F' (pétrole), 'GC=F' (or)."""
    return {t: get_current_price(t) for t in tickers}
