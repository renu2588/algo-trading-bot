"""
Project Configuration
Loads environment variables from .env
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ==========================
# Exchange
# ==========================
EXCHANGE = os.getenv("EXCHANGE", "delta")
API_KEY = os.getenv("API_KEY", "")
API_SECRET = os.getenv("API_SECRET", "")

# ==========================
# Trading
# ==========================
SYMBOL = os.getenv("SYMBOL", "BTC/USDT")
TIMEFRAME = os.getenv("TIMEFRAME", "15m")

LEVERAGE = int(os.getenv("LEVERAGE", 5))
RISK_PER_TRADE = float(os.getenv("RISK_PER_TRADE", 1))

PAPER_MODE = os.getenv("PAPER_MODE", "True") == "True"
LIVE_MODE = os.getenv("LIVE_MODE", "False") == "True"

# ==========================
# Telegram
# ==========================
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

# ==========================
# Discord
# ==========================
DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK", "")