"""
Analysis and interpretation module
"""

from typing import Optional


def determine_trend(technicals: dict) -> str:
    """
    Determine trend based on price position relative to SMAs.

    Args:
        technicals: Dictionary with technical indicators

    Returns:
        Trend label: 'Bullish', 'Bearish', or 'Neutral'
    """
    current_price = technicals.get('current_price')
    sma_50 = technicals.get('sma_50')
    sma_200 = technicals.get('sma_200')

    # Need both SMAs for trend determination
    if current_price is None or sma_50 is None or sma_200 is None:
        return "Neutral (insufficient data)"

    # Bullish: price > SMA200 AND SMA50 > SMA200
    if current_price > sma_200 and sma_50 > sma_200:
        return "Bullish"

    # Bearish: price < SMA200 AND SMA50 < SMA200
    if current_price < sma_200 and sma_50 < sma_200:
        return "Bearish"

    # Otherwise neutral
    return "Neutral"


def determine_momentum(technicals: dict) -> str:
    """
    Determine momentum based on RSI.

    Args:
        technicals: Dictionary with technical indicators

    Returns:
        Momentum label: 'Oversold', 'Overbought', or 'Neutral'
    """
    rsi = technicals.get('rsi_14')

    if rsi is None:
        return "Neutral (no RSI data)"

    if rsi < 30:
        return "Oversold"
    elif rsi > 70:
        return "Overbought"
    else:
        return "Neutral"


def generate_opportunity_summary(
    trend: str,
    momentum: str,
    technicals: dict,
    fundamentals: dict
) -> str:
    """
    Generate opportunity summary paragraph.

    Args:
        trend: Trend label
        momentum: Momentum label
        technicals: Technical indicators
        fundamentals: Fundamental metrics

    Returns:
        Summary paragraph
    """
    summary_parts = []

    # Trend analysis
    if "Bullish" in trend:
        summary_parts.append(
            "The stock is in a bullish trend with price trading above key moving averages."
        )
    elif "Bearish" in trend:
        summary_parts.append(
            "The stock is in a bearish trend with price trading below key moving averages."
        )
    else:
        summary_parts.append(
            "The stock is in a neutral trend with mixed signals from moving averages."
        )

    # Momentum analysis
    rsi = technicals.get('rsi_14')
    if rsi is not None:
        if "Oversold" in momentum:
            summary_parts.append(
                f"RSI at {rsi:.1f} suggests the stock may be oversold, potentially indicating a buying opportunity "
                "for contrarian investors, though further weakness is possible."
            )
        elif "Overbought" in momentum:
            summary_parts.append(
                f"RSI at {rsi:.1f} suggests the stock may be overbought, indicating potential for a pullback "
                "or consolidation in the near term."
            )
        else:
            summary_parts.append(
                f"RSI at {rsi:.1f} is in neutral territory, suggesting balanced momentum."
            )

    # Fundamental note
    trailing_pe = fundamentals.get('trailing_pe')
    revenue_growth = fundamentals.get('revenue_growth')

    if trailing_pe is not None and revenue_growth is not None:
        if trailing_pe < 15:
            summary_parts.append(
                f"With a P/E ratio of {trailing_pe:.1f}, the stock appears relatively inexpensive "
                f"and revenue growth of {revenue_growth:.1f}% suggests solid business momentum."
            )
        elif trailing_pe > 30:
            summary_parts.append(
                f"The P/E ratio of {trailing_pe:.1f} suggests premium valuation. "
                f"Revenue growth of {revenue_growth:.1f}% should be evaluated to justify the multiple."
            )
        else:
            summary_parts.append(
                f"The P/E ratio of {trailing_pe:.1f} is moderate with revenue growth at {revenue_growth:.1f}%."
            )
    elif trailing_pe is not None:
        if trailing_pe < 15:
            summary_parts.append(f"P/E ratio of {trailing_pe:.1f} suggests relatively attractive valuation.")
        elif trailing_pe > 30:
            summary_parts.append(f"P/E ratio of {trailing_pe:.1f} indicates premium valuation.")

    return " ".join(summary_parts)


def generate_watch_items(
    trend: str,
    momentum: str,
    technicals: dict,
    fundamentals: dict
) -> list:
    """
    Generate watch items based on analysis.

    Args:
        trend: Trend label
        momentum: Momentum label
        technicals: Technical indicators
        fundamentals: Fundamental metrics

    Returns:
        List of watch item strings
    """
    watch_items = []

    # Technical watch items
    price = technicals.get('current_price')
    sma_200 = technicals.get('sma_200')
    sma_50 = technicals.get('sma_50')
    rsi = technicals.get('rsi_14')

    if price and sma_200:
        if price < sma_200:
            watch_items.append(
                f"Watch for price reclaiming SMA(200) at ${sma_200:.2f} for bullish trend confirmation"
            )
        elif price > sma_200 and sma_50 and sma_50 < sma_200:
            watch_items.append(
                f"Watch for SMA(50) crossing above SMA(200) for golden cross signal"
            )

    if rsi is not None:
        if rsi < 50:
            watch_items.append("Watch for RSI crossing above 50 for momentum shift to bullish")
        elif rsi > 70:
            watch_items.append("Watch for RSI retreating below 70 to signal cooling overbought conditions")

    # Fundamental watch items
    if fundamentals.get('trailing_pe') and fundamentals.get('revenue_growth'):
        watch_items.append("Monitor upcoming earnings reports for revenue growth sustainability")

    # Volatility watch
    vol = technicals.get('volatility_annual')
    if vol and vol > 40:
        watch_items.append(
            f"High volatility ({vol:.1f}%) suggests increased risk - consider position sizing accordingly"
        )

    # Ensure we have at least 2-3 watch items
    if len(watch_items) < 2:
        watch_items.append("Monitor overall market conditions and sector performance")

    return watch_items[:4]  # Limit to top 4 items


def analyze_ticker(technicals: dict, fundamentals: dict) -> dict:
    """
    Perform complete analysis and generate interpretation.

    Args:
        technicals: Technical indicators dictionary
        fundamentals: Fundamental metrics dictionary

    Returns:
        Dictionary with interpretation and signals
    """
    # Determine trend and momentum
    trend = determine_trend(technicals)
    momentum = determine_momentum(technicals)

    # Generate opportunity summary
    opportunity_summary = generate_opportunity_summary(
        trend, momentum, technicals, fundamentals
    )

    # Generate watch items
    watch_items = generate_watch_items(
        trend, momentum, technicals, fundamentals
    )

    return {
        "trend": trend,
        "momentum": momentum,
        "opportunity_summary": opportunity_summary,
        "watch_items": watch_items
    }
