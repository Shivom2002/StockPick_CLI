"""
Technical indicators calculation module
"""

import pandas as pd
import numpy as np
from typing import Optional


def calculate_sma(data: pd.Series, window: int) -> Optional[float]:
    """
    Calculate Simple Moving Average.

    Args:
        data: Price series (typically Close prices)
        window: Rolling window size

    Returns:
        Latest SMA value or None if insufficient data
    """
    if len(data) < window:
        return None

    sma = data.rolling(window=window).mean()
    return sma.iloc[-1] if not pd.isna(sma.iloc[-1]) else None


def calculate_rsi(data: pd.Series, period: int = 14) -> Optional[float]:
    """
    Calculate Relative Strength Index using Wilder's smoothing method.

    Args:
        data: Price series (typically Close prices)
        period: RSI period (default 14)

    Returns:
        Latest RSI value or None if insufficient data
    """
    if len(data) < period + 1:
        return None

    # Calculate price changes
    delta = data.diff()

    # Separate gains and losses
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    # Calculate exponential moving average (Wilder's smoothing)
    # alpha = 1/period for EWM to match Wilder's method
    avg_gain = gain.ewm(alpha=1/period, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1/period, adjust=False).mean()

    # Avoid division by zero
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))

    return rsi.iloc[-1] if not pd.isna(rsi.iloc[-1]) else None


def calculate_volatility(data: pd.Series) -> Optional[float]:
    """
    Calculate annualized volatility from daily returns.

    Args:
        data: Price series (typically Close prices)

    Returns:
        Annualized volatility (%) or None if insufficient data
    """
    if len(data) < 2:
        return None

    # Calculate daily returns
    returns = data.pct_change().dropna()

    if len(returns) < 2:
        return None

    # Annualized volatility (assuming 252 trading days)
    vol_annual = returns.std() * np.sqrt(252) * 100

    return vol_annual if not pd.isna(vol_annual) else None


def calculate_all_technicals(history: pd.DataFrame) -> dict:
    """
    Calculate all technical indicators.

    Args:
        history: Historical price DataFrame with 'Close' column

    Returns:
        Dictionary with all technical indicators
    """
    close_prices = history['Close']
    latest_close = close_prices.iloc[-1]

    # Calculate SMAs
    sma_20 = calculate_sma(close_prices, 20)
    sma_50 = calculate_sma(close_prices, 50)
    sma_200 = calculate_sma(close_prices, 200)

    # Calculate RSI
    rsi = calculate_rsi(close_prices, 14)

    # Calculate volatility
    volatility = calculate_volatility(close_prices)

    # Price position relative to SMAs
    price_vs_sma50 = None
    if sma_50 is not None:
        price_vs_sma50 = "above" if latest_close > sma_50 else "below"

    price_vs_sma200 = None
    if sma_200 is not None:
        price_vs_sma200 = "above" if latest_close > sma_200 else "below"

    return {
        "sma_20": sma_20,
        "sma_50": sma_50,
        "sma_200": sma_200,
        "rsi_14": rsi,
        "volatility_annual": volatility,
        "price_vs_sma50": price_vs_sma50,
        "price_vs_sma200": price_vs_sma200,
        "current_price": latest_close
    }
