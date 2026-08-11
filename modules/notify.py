"""
Envoi du briefing/alertes via Telegram (fonctionne partout, y compris iPad,
sans machine perso allumée).

Pour créer un bot :
1. Parle à @BotFather sur Telegram, /newbot, suis les instructions -> tu obtiens un token.
2. Envoie un message à ton bot, puis va sur
   https://api.telegram.org/bot<TON_TOKEN>/getUpdates
   pour récupérer ton chat_id dans la réponse JSON.
3. Mets les deux dans config.yaml (telegram_bot_token, telegram_chat_id).
"""

import requests


def send_telegram(token: str, chat_id: str, text: str) -> None:
    if not token or not chat_id:
        print("(Telegram non configuré — message non envoyé)")
        return

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    # Telegram limite les messages à 4096 caractères
    for i in range(0, len(text), 4000):
        chunk = text[i:i + 4000]
        resp = requests.post(url, json={"chat_id": chat_id, "text": chunk}, timeout=10)
        resp.raise_for_status()
