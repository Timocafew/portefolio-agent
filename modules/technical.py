"""
Indicateurs techniques simples pour repérer des points d'entrée potentiels.

Ce ne sont que des signaux mécaniques (RSI, moyennes mobiles) — ils ne
remplacent pas une analyse complète (fondamentaux, contexte macro, ton
horizon d'investissement). À utiliser comme un filtre, pas une décision.
"""

import pandas as pd


def compute_rsi(prices: pd.Series, period: int = 14) -> pd.Series:
    delta = prices.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(period).mean()
    avg_loss = loss.rolling(period).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def compute_sma(prices: pd.Series, window: int) -> pd.Series:
    return prices.rolling(window).mean()


def entry_signal(history: pd.DataFrame, rsi_period=14, sma_short=20, sma_long=50,
                  oversold=30, overbought=70) -> dict:
    close = history["Close"]
    rsi = compute_rsi(close, rsi_period).iloc[-1]
    sma_s = compute_sma(close, sma_short).iloc[-1]
    sma_l = compute_sma(close, sma_long).iloc[-1]

    signal = "neutre"
    if rsi < oversold and sma_s > sma_l:
        signal = "point d'entrée potentiel (survente + tendance haussière)"
    elif rsi < oversold:
        signal = "survente (RSI bas) — à surveiller"
    elif rsi > overbought:
        signal = "surachat — prudence"

    return {
        "rsi": round(float(rsi), 1),
        "sma_short": round(float(sma_s), 2),
        "sma_long": round(float(sma_l), 2),
        "signal": signal,
    }
