"""
Assemble toutes les données collectées (positions, alertes, signaux techniques,
actu géopolitique, matières premières) et demande à Claude une synthèse.

C'est ici que la "corrélation géopolitique <-> portefeuille" se fait réellement :
on donne au modèle le contexte structuré, il fait le lien.
"""

import requests


def build_context(positions, alerts, technical_signals, headlines, commodities) -> str:
    lines = ["# Contexte du portefeuille\n"]

    lines.append("## Positions")
    for p in positions:
        lines.append(f"- {p.ticker} ({p.asset_type}): {p.quantity} @ {p.avg_buy_price} {p.currency}")

    lines.append("\n## Alertes déclenchées")
    lines.extend(f"- {a}" for a in alerts) if alerts else lines.append("- Aucune")

    lines.append("\n## Signaux techniques")
    for ticker, signal in technical_signals.items():
        lines.append(f"- {ticker}: RSI={signal['rsi']}, {signal['signal']}")

    lines.append("\n## Actualité géopolitique récente")
    lines.extend(f"- {h}" for h in headlines)

    lines.append("\n## Matières premières")
    for ticker, price in commodities.items():
        lines.append(f"- {ticker}: {price}")

    return "\n".join(lines)


def generate_briefing(context: str, api_key: str) -> str:
    prompt = (
        "Tu es un assistant d'analyse financière. Voici le contexte structuré de mon "
        "portefeuille, des alertes, des signaux techniques et de l'actualité géopolitique. "
        "Rédige un briefing court (5-8 lignes) qui : "
        "1) résume ce qui mérite mon attention aujourd'hui, "
        "2) signale les corrélations plausibles entre l'actu géopolitique/matières premières "
        "et mes positions (sois explicite sur le raisonnement, pas juste des corrélations vagues), "
        "3) ne donne PAS de conseil d'achat/vente direct — présente des éléments factuels et "
        "des points de vigilance, la décision reste la mienne.\n\n"
        f"{context}"
    )

    resp = requests.post(
        "https://api.anthropic.com/v1/messages",
        headers={
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        json={
            "model": "claude-sonnet-4-6",
            "max_tokens": 1000,
            "messages": [{"role": "user", "content": prompt}],
        },
        timeout=30,
    )
    resp.raise_for_status()
    content = resp.json()["content"]
    return "\n".join(block["text"] for block in content if block["type"] == "text")
