"""
Output formatting module
"""

from datetime import datetime
from typing import Optional, Any


DISCLAIMER = """
================================================================================
                        TICKER ANALYZER - PHASE 0
================================================================================
DISCLAIMER: This tool is for educational purposes only and does not constitute
financial advice. Always conduct your own research and consult with a qualified
financial advisor before making investment decisions.
================================================================================
"""


def format_value(value: Optional[Any], format_type: str = "default", decimals: int = 2) -> str:
    """
    Format a value for display.

    Args:
        value: Value to format
        format_type: Type of formatting ('default', 'percent', 'currency', 'number')
        decimals: Number of decimal places

    Returns:
        Formatted string or 'N/A' if value is None
    """
    if value is None:
        return "N/A"

    try:
        value = float(value)

        if format_type == "percent":
            return f"{value:.{decimals}f}%"
        elif format_type == "currency":
            return f"${value:,.{decimals}f}"
        elif format_type == "number":
            return f"{value:,.{decimals}f}"
        else:
            return f"{value:.{decimals}f}"

    except (ValueError, TypeError):
        return "N/A"


def format_header(ticker: str) -> str:
    """
    Format the report header.

    Args:
        ticker: Stock ticker symbol

    Returns:
        Formatted header string
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"""
Ticker: {ticker.upper()}
Generated: {timestamp}
"""


def format_price_section(price_info: dict) -> str:
    """
    Format the price snapshot section.

    Args:
        price_info: Dictionary with price information

    Returns:
        Formatted price section string
    """
    lines = ["\n" + "="*80]
    lines.append("PRICE SNAPSHOT")
    lines.append("="*80)

    current_price = format_value(price_info.get('current_price'), 'currency')
    lines.append(f"Current Price:        {current_price}")

    day_change = price_info.get('day_change_pct')
    if day_change is not None:
        sign = "+" if day_change >= 0 else ""
        day_change_str = format_value(day_change, 'default', 2)
        lines.append(f"1-Day Change:         {sign}{day_change_str}%")
    else:
        lines.append(f"1-Day Change:         N/A")

    # 52-week range
    low = format_value(price_info.get('fifty_two_week_low'), 'currency')
    high = format_value(price_info.get('fifty_two_week_high'), 'currency')
    lines.append(f"52-Week Range:        {low} - {high}")

    # Volume
    volume = price_info.get('volume')
    if volume is not None:
        lines.append(f"Volume (Latest):      {volume:,}")
    else:
        lines.append(f"Volume (Latest):      N/A")

    return "\n".join(lines)


def format_fundamentals_section(fundamentals: dict) -> str:
    """
    Format the fundamentals section.

    Args:
        fundamentals: Dictionary with fundamental metrics

    Returns:
        Formatted fundamentals section string
    """
    lines = ["\n" + "="*80]
    lines.append("FUNDAMENTALS")
    lines.append("="*80)

    lines.append(f"Company:              {fundamentals.get('company_name', 'N/A')}")
    lines.append(f"Sector:               {fundamentals.get('sector', 'N/A')}")
    lines.append(f"Market Cap:           {fundamentals.get('market_cap_formatted', 'N/A')}")
    lines.append(f"Trailing P/E:         {format_value(fundamentals.get('trailing_pe'), 'number')}")
    lines.append(f"Forward P/E:          {format_value(fundamentals.get('forward_pe'), 'number')}")
    lines.append(f"Price/Sales:          {format_value(fundamentals.get('price_to_sales'), 'number')}")
    lines.append(f"Profit Margin:        {format_value(fundamentals.get('profit_margin'), 'percent')}")
    lines.append(f"Revenue Growth:       {format_value(fundamentals.get('revenue_growth'), 'percent')}")

    return "\n".join(lines)


def format_technicals_section(technicals: dict) -> str:
    """
    Format the technicals section.

    Args:
        technicals: Dictionary with technical indicators

    Returns:
        Formatted technicals section string
    """
    lines = ["\n" + "="*80]
    lines.append("TECHNICAL INDICATORS")
    lines.append("="*80)

    lines.append(f"SMA(20):              {format_value(technicals.get('sma_20'), 'currency')}")
    lines.append(f"SMA(50):              {format_value(technicals.get('sma_50'), 'currency')}")
    lines.append(f"SMA(200):             {format_value(technicals.get('sma_200'), 'currency')}")

    # Price position
    price_vs_50 = technicals.get('price_vs_sma50', 'N/A')
    price_vs_200 = technicals.get('price_vs_sma200', 'N/A')
    lines.append(f"Price vs SMA(50):     {price_vs_50}")
    lines.append(f"Price vs SMA(200):    {price_vs_200}")

    # RSI
    lines.append(f"RSI(14):              {format_value(technicals.get('rsi_14'), 'number')}")

    # Volatility
    vol = technicals.get('volatility_annual')
    lines.append(f"Annual Volatility:    {format_value(vol, 'percent')}")

    return "\n".join(lines)


def format_interpretation_section(interpretation: dict) -> str:
    """
    Format the interpretation section.

    Args:
        interpretation: Dictionary with interpretation/signals

    Returns:
        Formatted interpretation section string
    """
    lines = ["\n" + "="*80]
    lines.append("INTERPRETATION & SIGNALS")
    lines.append("="*80)

    lines.append(f"Trend:                {interpretation.get('trend', 'N/A')}")
    lines.append(f"Momentum:             {interpretation.get('momentum', 'N/A')}")

    lines.append("\nOpportunity Summary:")
    lines.append("-" * 80)
    summary = interpretation.get('opportunity_summary', 'No analysis available')
    lines.append(summary)

    watch_items = interpretation.get('watch_items', [])
    if watch_items:
        lines.append("\nWatch Items:")
        for item in watch_items:
            lines.append(f"  - {item}")

    lines.append("="*80 + "\n")

    return "\n".join(lines)


def format_text_report(results: dict) -> str:
    """
    Format the complete text report.

    Args:
        results: Complete results dictionary

    Returns:
        Formatted text report
    """
    output = []

    # Disclaimer
    output.append(DISCLAIMER)

    # Header
    output.append(format_header(results['ticker']))

    # Price snapshot
    output.append(format_price_section(results['price']))

    # Fundamentals
    output.append(format_fundamentals_section(results['fundamentals']))

    # Technicals
    output.append(format_technicals_section(results['technicals']))

    # Interpretation
    output.append(format_interpretation_section(results['interpretation']))

    return "\n".join(output)
