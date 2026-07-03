from strategy.indicators import ema
from strategy.signals import INSTRUMENTS


class EMARejectionStrategy:

    def __init__(self, instrument="BTC"):

        self.instrument = instrument

        self.fast_length = INSTRUMENTS[instrument]["fast"]
        self.slow_length = INSTRUMENTS[instrument]["slow"]
        self.take_profit = INSTRUMENTS[instrument]["tp"]

    def calculate(self, df):

        df["EMA_FAST"] = ema(df["close"], self.fast_length)
        df["EMA_SLOW"] = ema(df["close"], self.slow_length)

        return df