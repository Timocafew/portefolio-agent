"""
Lecture et normalisation des positions du portefeuille.

Format attendu (CSV) : ticker,type,quantity,avg_buy_price,currency
- type: "stock" | "etf" | "crypto"

À ADAPTER : quand tu exportes réellement depuis Revolut, les colonnes ne
correspondront probablement pas exactement à ça. Ajuste `load_portfolio()`
pour mapper les colonnes réelles vers ce format normalisé.
"""

from dataclasses import dataclass
import pandas as pd


@dataclass
class Position:
    ticker: str
    asset_type: str
    quantity: float
    avg_buy_price: float
    currency: str


def load_portfolio(csv_path: str) -> list[Position]:
    df = pd.read_csv(csv_path)
    required = {"ticker", "type", "quantity", "avg_buy_price", "currency"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(
            f"Colonnes manquantes dans {csv_path}: {missing}. "
            "Adapte le mapping dans modules/portfolio.py si ton export Revolut "
            "utilise des noms de colonnes différents."
        )

    positions = [
        Position(
            ticker=row["ticker"],
            asset_type=row["type"],
            quantity=float(row["quantity"]),
            avg_buy_price=float(row["avg_buy_price"]),
            currency=row["currency"],
        )
        for _, row in df.iterrows()
    ]
    return positions


if __name__ == "__main__":
    positions = load_portfolio("data/portfolio.example.csv")
    for p in positions:
        print(p)
