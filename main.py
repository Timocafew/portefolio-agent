"""
Lance un cycle complet de l'agent :
1. Charge le portefeuille (data/portfolio.csv)
2. Vérifie les alertes de prix
3. Calcule les signaux techniques par position
4. Récupère l'actu géopolitique + prix matières premières
5. Génère un briefing via Claude

Usage : python3 main.py
"""

import yaml

from modules.portfolio import load_portfolio
from modules.market_data import get_stock_history, get_commodity_prices
from modules.technical import entry_signal
from modules.alerts import run_alerts
from modules.geopolitics import get_geopolitical_headlines
from modules.briefing import build_context, generate_briefing
from modules.notify import send_telegram


def main():
    with open("config/config.yaml") as f:
        config = yaml.safe_load(f)

    positions = load_portfolio(config["portfolio_csv"])
    print(f"✓ {len(positions)} positions chargées")

    alerts = run_alerts(positions, config)
    print(f"✓ {len(alerts)} alerte(s) déclenchée(s)")

    technical_signals = {}
    for p in positions:
        if p.asset_type == "crypto":
            continue  # yfinance ne couvre pas bien la crypto, à gérer séparément si besoin
        try:
            history = get_stock_history(p.ticker)
            technical_signals[p.ticker] = entry_signal(
                history,
                rsi_period=config["technical"]["rsi_period"],
                sma_short=config["technical"]["sma_short"],
                sma_long=config["technical"]["sma_long"],
                oversold=config["technical"]["rsi_oversold"],
                overbought=config["technical"]["rsi_overbought"],
            )
        except Exception as e:
            print(f"  (signal technique indisponible pour {p.ticker}: {e})")

    headlines = get_geopolitical_headlines(
        config.get("newsapi_key", ""), config["geopolitics_keywords"]
    )
    commodities = get_commodity_prices(config["commodities_watch"])

    context = build_context(positions, alerts, technical_signals, headlines, commodities)

    if config.get("anthropic_api_key"):
        message = generate_briefing(context, config["anthropic_api_key"])
        print("\n===== BRIEFING =====\n")
        print(message)
    else:
        message = context
        print("\n(anthropic_api_key non configuré — contexte brut ci-dessous)\n")
        print(message)

    send_telegram(
        config.get("telegram_bot_token", ""),
        config.get("telegram_chat_id", ""),
        message,
    )


if __name__ == "__main__":
    main()
