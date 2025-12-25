#!/usr/bin/env python3
"""
Ticker Analyzer - Phase 0
CLI tool for analyzing stock tickers
"""

import sys
import json
import argparse
from datetime import datetime

from src.data import fetch_ticker_data, validate_ticker_data
from src.technicals import calculate_all_technicals
from src.fundamentals import extract_fundamentals, extract_price_info
from src.analysis import analyze_ticker
from src.formatters import format_text_report


def analyze_ticker_main(ticker: str, period: str = "2y", interval: str = "1d") -> dict:
    """
    Main analysis function that coordinates all modules.

    Args:
        ticker: Stock ticker symbol
        period: Time period for historical data
        interval: Data interval

    Returns:
        Dictionary with complete analysis results

    Raises:
        ValueError: If ticker is invalid or data cannot be fetched
    """
    # Fetch data
    history, info, error = fetch_ticker_data(ticker, period, interval)

    if error:
        raise ValueError(error)

    # Validate data
    is_valid, warning = validate_ticker_data(history)
    if not is_valid:
        raise ValueError(warning)

    # Extract price info
    price_info = extract_price_info(history, info)

    # Extract fundamentals
    fundamentals = extract_fundamentals(info)

    # Calculate technicals
    technicals = calculate_all_technicals(history)

    # Perform analysis
    interpretation = analyze_ticker(technicals, fundamentals)

    # Compile results
    results = {
        "ticker": ticker.upper(),
        "timestamp": datetime.now().isoformat(),
        "period": period,
        "interval": interval,
        "data_points": len(history),
        "warning": warning,
        "price": price_info,
        "fundamentals": fundamentals,
        "technicals": technicals,
        "interpretation": interpretation
    }

    return results


def main():
    """
    CLI entry point.
    """
    parser = argparse.ArgumentParser(
        description="Ticker Analyzer - Phase 0: Educational stock analysis tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py AAPL
  python main.py MSFT --period 1y
  python main.py TSLA --json
  python main.py GOOGL --period 6mo --interval 1d

Note: This tool is for educational purposes only and does not constitute financial advice.
        """
    )

    parser.add_argument(
        "ticker",
        type=str,
        help="Stock ticker symbol (e.g., AAPL, MSFT, TSLA)"
    )

    parser.add_argument(
        "--period",
        type=str,
        default="2y",
        help="Time period for historical data (default: 2y). Examples: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max"
    )

    parser.add_argument(
        "--interval",
        type=str,
        default="1d",
        help="Data interval (default: 1d). Examples: 1d, 5d, 1wk, 1mo, 3mo"
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results in JSON format instead of formatted text"
    )

    args = parser.parse_args()

    try:
        # Analyze ticker
        results = analyze_ticker_main(args.ticker, args.period, args.interval)

        # Output results
        if args.json:
            # JSON output (machine-readable)
            print(json.dumps(results, indent=2, default=str))
        else:
            # Text output (human-readable)
            report = format_text_report(results)
            print(report)

            # Show warning if data is limited
            if results.get('warning'):
                print(f"\nWARNING: {results['warning']}\n")

        sys.exit(0)

    except ValueError as e:
        print(f"\nERROR: {str(e)}\n", file=sys.stderr)
        sys.exit(1)

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.\n", file=sys.stderr)
        sys.exit(130)

    except Exception as e:
        print(f"\nUNEXPECTED ERROR: {str(e)}\n", file=sys.stderr)
        print("Please check your internet connection and try again.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
