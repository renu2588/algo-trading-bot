"""
Instrument Presets
------------------
Stores default strategy parameters for different markets.
"""

from dataclasses import dataclass


@dataclass
class InstrumentPreset:
    name: str
    fast_ema: int
    slow_ema: int
    atr_period: int
    atr_multiplier: float
    risk_reward: float
    volume_filter: bool = True


PRESETS = {

    "BTCUSDT": InstrumentPreset(
        name="BTCUSDT",
        fast_ema=50,
        slow_ema=200,
        atr_period=14,
        atr_multiplier=2.0,
        risk_reward=2.0,
    ),

    "ETHUSDT": InstrumentPreset(
        name="ETHUSDT",
        fast_ema=50,
        slow_ema=200,
        atr_period=14,
        atr_multiplier=2.0,
        risk_reward=2.0,
    ),

    "NIFTY": InstrumentPreset(
        name="NIFTY",
        fast_ema=34,
        slow_ema=89,
        atr_period=14,
        atr_multiplier=2.0,
        risk_reward=2.0,
    ),

    "BANKNIFTY": InstrumentPreset(
        name="BANKNIFTY",
        fast_ema=34,
        slow_ema=89,
        atr_period=14,
        atr_multiplier=2.0,
        risk_reward=2.0,
    ),

    "CUSTOM": InstrumentPreset(
        name="CUSTOM",
        fast_ema=50,
        slow_ema=200,
        atr_period=14,
        atr_multiplier=2.0,
        risk_reward=2.0,
    ),
}