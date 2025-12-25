"""
Data fetching module using yfinance
"""

import yfinance as yf
import pandas as pd
from typing import Tuple, Optional


def fetch_ticker_data(ticker: str, period: str = "2y", interval: str = "1d") -> Tuple[Optional[pd.DataFrame], Optional[dict], Optional[str]]:
    """
    Fetch historical price data and info for a ticker.

    Args:
        ticker: Stock ticker symbol
        period: Time period (e.g., '1y', '2y', '5y')
        interval: Data interval (e.g., '1d', '1wk')

    Returns:
        Tuple of (history_df, info_dict, error_message)
        If successful, error_message is None
        If failed, history_df and info_dict may be None
    """
    try:
        stock = yf.Ticker(ticker)

        # Fetch historical data
        history = stock.history(period=period, interval=interval)

        # Check if we got any data
        if history is None or history.empty:
            return None, None, f"No historical data found for ticker '{ticker}'. Please verify the ticker symbol."

        # Need at least 2 data points for basic analysis
        if len(history) < 2:
            return None, None, f"Insufficient data for ticker '{ticker}'. Only {len(history)} data point(s) available."

        # Fetch company info
        try:
            info = stock.info
        except Exception as e:
            # If info fails, continue with just historical data
            info = {}

        return history, info, None

    except Exception as e:
        error_msg = f"Error fetching data for '{ticker}': {str(e)}"
        return None, None, error_msg


def validate_ticker_data(history: pd.DataFrame, min_days: int = 50) -> Tuple[bool, Optional[str]]:
    """
    Validate that we have sufficient data for analysis.

    Args:
        history: Historical price DataFrame
        min_days: Minimum number of data points required

    Returns:
        Tuple of (is_valid, warning_message)
    """
    if history is None or history.empty:
        return False, "No data available"

    if len(history) < min_days:
        return True, f"Limited data: only {len(history)} days available (recommended: {min_days}+)"

    return True, None
