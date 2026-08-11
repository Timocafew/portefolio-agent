"""
Règles d'alertes simples sur les positions du portefeuille.

Pour l'instant : affichage console. Brancher ici Telegram (python-telegram-bot),
un webhook Slack, ou l'envoi d'email selon ta préférence.
"""

from modules.portfolio import Position
from modules.market_data import get_current_price, get_crypto_price


COINGECKO_IDS = {
    "BTC": "bitcoin",
    "ETH": "ethereum",
}


def check_position_alerts(position: Position, drop_pct: float, gain_pct: float) -> list[str]:
    alerts = []
    try:
        if position.asset_type == "crypto":
            coin_id = COINGECKO_IDS.get(position.ticker.upper())
            if not coin_id:
                return [f"{position.ticker}: mapping CoinGecko manquant, ajoute-le dans COINGECKO_IDS"]
            current = get_crypto_price(coin_id, position.currency.lower())
        else:
            current = get_current_price(position.ticker)
    except Exception as e:
        return [f"{position.ticker}: erreur récupération prix ({e})"]

    change_pct = (current - position.avg_buy_price) / position.avg_buy_price * 100

    if change_pct <= -drop_pct:
        alerts.append(f"⚠️ {position.ticker} en baisse de {change_pct:.1f}% vs prix d'achat moyen")
    elif change_pct >= gain_pct:
        alerts.append(f"📈 {position.ticker} en hausse de {change_pct:.1f}% vs prix d'achat moyen")

    return alerts


def run_alerts(positions: list[Position], config: dict) -> list[str]:
    all_alerts = []
    for p in positions:
        all_alerts.extend(
            check_position_alerts(
                p,
                config["alerts"]["price_drop_pct"],
                config["alerts"]["price_gain_pct"],
            )
        )
    return all_alerts
