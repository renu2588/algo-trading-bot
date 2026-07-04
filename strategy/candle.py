"""
Candle Utility Functions
Author: Algo Trading Bot

This module contains all candle calculations used by the strategy.
"""

import pandas as pd


class Candle:

    @staticmethod
    def body(df: pd.DataFrame):

        return (df["close"] - df["open"]).abs()

    @staticmethod
    def upper_wick(df: pd.DataFrame):

        return df["high"] - df[["open", "close"]].max(axis=1)

    @staticmethod
    def lower_wick(df: pd.DataFrame):

        return df[["open", "close"]].min(axis=1) - df["low"]

    @staticmethod
    def candle_size(df: pd.DataFrame):

        return df["high"] - df["low"]

    @staticmethod
    def bullish(df: pd.DataFrame):

        return df["close"] > df["open"]

    @staticmethod
    def bearish(df: pd.DataFrame):

        return df["close"] < df["open"]

    @staticmethod
    def body_percent(df: pd.DataFrame):

        body = Candle.body(df)

        size = Candle.candle_size(df)

        return (body / size.replace(0, 1)) * 100

    @staticmethod
    def upper_percent(df: pd.DataFrame):

        wick = Candle.upper_wick(df)

        size = Candle.candle_size(df)

        return (wick / size.replace(0, 1)) * 100

    @staticmethod
    def lower_percent(df: pd.DataFrame):

        wick = Candle.lower_wick(df)

        size = Candle.candle_size(df)

        return (wick / size.replace(0, 1)) * 100