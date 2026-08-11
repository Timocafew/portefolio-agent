# Agent Portefeuille IA

Agent qui suit ton portefeuille (import CSV Revolut), surveille des alertes de prix,
propose des signaux techniques pour les points d'entrée, et corrèle géopolitique /
matières premières avec tes positions.

## Structure

```
portfolio-agent/
├── config/
│   └── config.example.yaml   # à copier en config.yaml et remplir
├── data/
│   └── portfolio.example.csv # format attendu pour l'export Revolut
├── modules/
│   ├── portfolio.py          # lecture/normalisation du CSV de positions
│   ├── market_data.py        # prix live (actions/ETF via yfinance, crypto via CoinGecko)
│   ├── alerts.py             # règles d'alertes (seuils, volatilité)
│   ├── technical.py          # indicateurs techniques (RSI, moyennes mobiles, supports)
│   ├── geopolitics.py        # actu géopolitique + prix matières premières
│   └── briefing.py           # assemble tout + appelle l'API Claude pour la synthèse
└── main.py                    # point d'entrée : lance un cycle complet
```

## Démarrage rapide

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp config/config.example.yaml config/config.yaml
# éditer config.yaml : seuils d'alerte, clé API Anthropic, clé NewsAPI, etc.

# Exporter ton portefeuille Revolut en CSV (app Revolut > Investissements > Relevés)
# et le déposer dans data/portfolio.csv (voir data/portfolio.example.csv pour le format)

python3 main.py
```

## Utilisation 100% depuis l'iPad (sans Mac allumé en permanence)

Le script tourne dans GitHub Actions (gratuit, cloud) au lieu de ta machine — tu peux
tout configurer depuis Safari sur iPad :

1. Crée un repo GitHub (privé, important — ça contient la structure de ton portefeuille)
   et pousse ce projet dedans (via l'app GitHub, ou une session Claude Code cloud qui
   peut le faire pour toi).
2. Dans le repo : **Settings > Secrets and variables > Actions**, ajoute :
   - `ANTHROPIC_API_KEY`
   - `NEWSAPI_KEY` (optionnel)
   - `TELEGRAM_BOT_TOKEN` et `TELEGRAM_CHAT_ID` (voir `modules/notify.py` pour la procédure —
     2 minutes via l'app Telegram sur iPad)
3. Dépose ton `data/portfolio.csv` réel dans le repo (adapté au format de ton export Revolut).
4. Le workflow `.github/workflows/daily-briefing.yml` tourne automatiquement chaque
   matin en semaine et t'envoie le briefing sur Telegram. Tu peux aussi le lancer à la
   main depuis l'onglet **Actions** du repo (bouton "Run workflow").

Aucune machine à toi n'a besoin d'être allumée — tout s'exécute chez GitHub.

## Ce qui manque encore (à construire avec Claude Code)

1. **Import Revolut réel** : adapter `modules/portfolio.py` au format exact de ton export
   (les colonnes varient selon le type d'actif — actions vs crypto vs ETF).
2. **Notifications** : brancher `alerts.py` sur Telegram/email/push (actuellement ça affiche
   juste en console).
3. **Automatisation** : lancer `main.py` en tâche planifiée (cron sur ton Mac, ou GitHub Actions
   si tu veux que ça tourne même iPad/Mac éteints).
4. **Backtesting** des signaux techniques avant de leur faire confiance.
5. **Corrélations géopolitiques** : le module fournit la matière première (actu + prix),
   c'est à l'agent Claude (via `briefing.py`) de faire le lien avec tes positions — à affiner
   avec des prompts plus précis selon ton secteur d'exposition.

## Avertissement

Cet outil aide à analyser et synthétiser de l'information. Il ne constitue pas un conseil
en investissement et ne doit pas être le seul facteur de tes décisions.
