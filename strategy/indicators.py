import pandas as pd

def ema(series: pd.Series, length: int) -> pd.Series:
    """
    Calculate Exponential Moving Average (EMA)

    Args:
        series : Price series (Close)
        length : EMA Length

    Returns:
        EMA Series
    """
    return series.ewm(span=length, adjust=False).mean()