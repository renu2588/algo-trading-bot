"""
Algo Trading Bot
Main Entry Point
"""

from config.config import *

import numpy as np
import pandas as pd

from config.settings import STRATEGIES
from strategy.strategy import EMARejectionStrategy
from strategy.candle import Candle

# ==========================================================
# BOT INFO
# ==========================================================

print("=" * 60)
print("        ALGO TRADING BOT STARTED")
print("=" * 60)

print(f"Exchange  : {EXCHANGE}")
print(f"Symbol    : {SYMBOL}")
print(f"Timeframe : {TIMEFRAME}")
print(f"Paper     : {PAPER_MODE}")
print(f"Live      : {LIVE_MODE}")

print("\nSystem Initialized Successfully.")

# ==========================================================
# DUMMY OHLCV DATA
# (Later this will come from Delta Exchange)
# ==========================================================

np.random.seed(42)

close = np.random.uniform(100, 200, 500)

open_price = close + np.random.uniform(-2, 2, 500)

high = np.maximum(open_price, close) + np.random.uniform(0, 3, 500)

low = np.minimum(open_price, close) - np.random.uniform(0, 3, 500)

volume = np.random.randint(100, 1000, 500)

df = pd.DataFrame(
    {
        "open": open_price,
        "high": high,
        "low": low,
        "close": close,
        "volume": volume,
    }
)

# ==========================================================
# LOAD STRATEGY
# ==========================================================

print("\nLoading Strategy...\n")

strategy = EMARejectionStrategy("BTC")

df = strategy.calculate(df)

print("Strategy Loaded Successfully!")

# ==========================================================
# LOADED STRATEGIES
# ==========================================================

print("\n")
print("=" * 60)
print("Loaded Strategies")
print("=" * 60)

for name, cfg in STRATEGIES.items():

    print(f"\n{name}")
    print(f"Symbol      : {cfg['symbol']}")
    print(f"Timeframe   : {cfg['timeframe']}")
    print(f"EMA         : {cfg['ema_fast']} / {cfg['ema_slow']}")
    print(f"Take Profit : {cfg['take_profit_rr']}R")
    print(f"Leverage    : {cfg['leverage']}x")

# ==========================================================
# CANDLE ENGINE TEST
# ==========================================================

print("\n")
print("=" * 60)
print("Candle Engine Test")
print("=" * 60)

print("\nOHLC Data\n")

print(df[["open", "high", "low", "close"]].tail())

print("\nBody\n")

print(Candle.body(df).tail())

print("\nUpper Wick\n")

print(Candle.upper_wick(df).tail())

print("\nLower Wick\n")

print(Candle.lower_wick(df).tail())

print("\n")

print("=" * 60)
print("Phase 2 Completed Successfully")
print("=" * 60)