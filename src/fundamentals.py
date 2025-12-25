"""
Fundamental data extraction module
"""

from typing import Optional, Any


def safe_get(info: dict, key: str, default: Any = None) -> Any:
    """
    Safely get a value from info dict.

    Args:
        info: Info dictionary from yfinance
        key: Key to retrieve
        default: Default value if key not found

    Returns:
        Value or default
    """
    try:
        value = info.get(key, default)
        # Check for invalid values
        if value is None or value == 'None' or value == '':
            return default
        return value
    except Exception:
        return default


def format_market_cap(market_cap: Optional[float]) -> str:
    """
    Format market cap into readable string.

    Args:
        market_cap: Market cap value

    Returns:
        Formatted string (e.g., "2.5T", "150.3B")
    """
    if market_cap is None:
        return "N/A"

    try:
        market_cap = float(market_cap)
        if market_cap >= 1e12:
            return f"${market_cap/1e12:.2f}T"
        elif market_cap >= 1e9:
            return f"${market_cap/1e9:.2f}B"
        elif market_cap >= 1e6:
            return f"${market_cap/1e6:.2f}M"
        else:
            return f"${market_cap:,.0f}"
    except (ValueError, TypeError):
        return "N/A"


def extract_fundamentals(info: dict) -> dict:
    """
    Extract fundamental data from yfinance info dict.

    Args:
        info: Info dictionary from yfinance

    Returns:
        Dictionary with fundamental metrics
    """
    fundamentals = {}

    # Market Cap
    market_cap = safe_get(info, 'marketCap')
    fundamentals['market_cap'] = market_cap
    fundamentals['market_cap_formatted'] = format_market_cap(market_cap)

    # P/E Ratios
    fundamentals['trailing_pe'] = safe_get(info, 'trailingPE')
    fundamentals['forward_pe'] = safe_get(info, 'forwardPE')

    # Price to Sales
    fundamentals['price_to_sales'] = safe_get(info, 'priceToSalesTrailing12Months')

    # Margins and Growth
    profit_margin = safe_get(info, 'profitMargins')
    if profit_margin is not None:
        try:
            fundamentals['profit_margin'] = float(profit_margin) * 100  # Convert to percentage
        except (ValueError, TypeError):
            fundamentals['profit_margin'] = None
    else:
        fundamentals['profit_margin'] = None

    revenue_growth = safe_get(info, 'revenueGrowth')
    if revenue_growth is not None:
        try:
            fundamentals['revenue_growth'] = float(revenue_growth) * 100  # Convert to percentage
        except (ValueError, TypeError):
            fundamentals['revenue_growth'] = None
    else:
        fundamentals['revenue_growth'] = None

    # Additional useful fields
    fundamentals['sector'] = safe_get(info, 'sector', 'N/A')
    fundamentals['industry'] = safe_get(info, 'industry', 'N/A')
    fundamentals['company_name'] = safe_get(info, 'longName', safe_get(info, 'shortName', 'N/A'))

    return fundamentals


def extract_price_info(history, info: dict) -> dict:
    """
    Extract current price and related info.

    Args:
        history: Historical price DataFrame
        info: Info dictionary from yfinance

    Returns:
        Dictionary with price information
    """
    price_info = {}

    # Current price (latest close)
    latest = history.iloc[-1]
    price_info['current_price'] = latest['Close']
    price_info['latest_date'] = latest.name.strftime('%Y-%m-%d')

    # 1-day change
    if len(history) >= 2:
        prev_close = history.iloc[-2]['Close']
        price_change = latest['Close'] - prev_close
        price_change_pct = (price_change / prev_close) * 100
        price_info['day_change'] = price_change
        price_info['day_change_pct'] = price_change_pct
    else:
        price_info['day_change'] = None
        price_info['day_change_pct'] = None

    # 52-week range
    price_info['fifty_two_week_high'] = safe_get(info, 'fiftyTwoWeekHigh')
    price_info['fifty_two_week_low'] = safe_get(info, 'fiftyTwoWeekLow')

    # Volume
    price_info['volume'] = latest.get('Volume', None)
    price_info['avg_volume'] = safe_get(info, 'averageVolume')

    return price_info
