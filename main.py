"""
Algo Trading Bot
Main Entry Point
"""

from config.config import *

print("=" * 50)
print("Algo Trading Bot Started")
print("=" * 50)

print(f"Exchange : {EXCHANGE}")
print(f"Symbol   : {SYMBOL}")
print(f"Timeframe: {TIMEFRAME}")
print(f"Paper    : {PAPER_MODE}")
print(f"Live     : {LIVE_MODE}")

print("\nSystem Initialized Successfully.")

import pandas as pd
import numpy as np

from strategy.strategy import EMARejectionStrategy

print("\nLoading Strategy...")

# Dummy candle data
df = pd.DataFrame({
    "close": np.random.random(500) * 100
})

strategy = EMARejectionStrategy("BTC")

df = strategy.calculate(df)

print("\nStrategy Loaded Successfully!")

print(df.tail())