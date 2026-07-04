"""
Application Settings
"""

STRATEGIES = {

    "BTCUSDT": {
        "symbol": "BTC/USDT",
        "timeframe": "15m",
        "ema_fast": 24,
        "ema_slow": 50,
        "take_profit_rr": 3,
        "leverage": 50,
        "enabled": True
    },

    "ETHUSDT": {
        "symbol": "ETH/USDT",
        "timeframe": "1h",
        "ema_fast": 44,
        "ema_slow": 88,
        "take_profit_rr": 3,
        "leverage": 50,
        "enabled": True
    },

    "PAXGUSDT": {
        "symbol": "PAXG/USDT",
        "timeframe": "5m",
        "ema_fast": 44,
        "ema_slow": 100,
        "take_profit_rr": 3,
        "leverage": 50,
        "enabled": True
    }

}