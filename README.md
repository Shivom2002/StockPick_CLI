# Ticker Analyzer - Phase 0

A command-line tool for analyzing stock tickers with technical indicators and fundamental metrics.

## Disclaimer

**IMPORTANT:** This tool is for educational purposes only and does not constitute financial advice. Always conduct your own research and consult with a qualified financial advisor before making investment decisions.

## Features

- **Price Snapshot**: Current price, daily change, 52-week range, and volume
- **Fundamental Metrics**: Market cap, P/E ratios, profit margin, revenue growth
- **Technical Indicators**: SMA (20/50/200), RSI(14), annualized volatility
- **Interpretation**: Simple trend and momentum analysis with watch items
- **Multiple Output Formats**: Human-readable text or machine-readable JSON

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone or download this repository

2. Install required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Analyze a ticker with default settings (2-year period, daily interval):

```bash
python main.py AAPL
```

### Advanced Options

Specify custom time period:

```bash
python main.py MSFT --period 1y
```

Specify custom interval:

```bash
python main.py GOOGL --period 6mo --interval 1d
```

Get JSON output for programmatic use:

```bash
python main.py TSLA --json
```

### Command-Line Options

```
usage: main.py [-h] [--period PERIOD] [--interval INTERVAL] [--json] ticker

positional arguments:
  ticker               Stock ticker symbol (e.g., AAPL, MSFT, TSLA)

optional arguments:
  -h, --help           Show this help message and exit
  --period PERIOD      Time period for historical data (default: 2y)
                       Examples: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max
  --interval INTERVAL  Data interval (default: 1d)
                       Examples: 1d, 5d, 1wk, 1mo, 3mo
  --json               Output results in JSON format instead of formatted text
```

## Output Sections

### 1. Price Snapshot
- Current price (latest close)
- 1-day percentage change
- 52-week high/low range
- Latest trading volume

### 2. Fundamentals
- Company name and sector
- Market capitalization
- Trailing and Forward P/E ratios
- Price-to-Sales ratio
- Profit margin
- Revenue growth

### 3. Technical Indicators
- Simple Moving Averages (20, 50, 200 periods)
- Price position relative to SMAs
- Relative Strength Index (RSI with 14-period)
- Annualized volatility

### 4. Interpretation
- **Trend Analysis**:
  - Bullish: Price > SMA(200) AND SMA(50) > SMA(200)
  - Bearish: Price < SMA(200) AND SMA(50) < SMA(200)
  - Neutral: Otherwise

- **Momentum Analysis**:
  - Oversold: RSI < 30
  - Overbought: RSI > 70
  - Neutral: Otherwise

- **Opportunity Summary**: Text-based analysis combining trend, momentum, and fundamentals
- **Watch Items**: 2-4 actionable items to monitor

## Technical Details

### RSI Calculation

The RSI is calculated using Wilder's smoothing method:

1. Calculate price changes (deltas)
2. Separate into gains and losses
3. Apply exponential moving average with alpha=1/14
4. Calculate RS = avg_gain / avg_loss
5. Calculate RSI = 100 - (100 / (1 + RS))

### Data Requirements

- Minimum 2 data points required for any analysis
- SMA(200) requires at least 200 trading days
- If insufficient data for any indicator, it will display as "N/A"

### Error Handling

The tool handles various error conditions gracefully:
- Invalid ticker symbols
- Missing or incomplete data
- Network connectivity issues
- Data points below minimum requirements

## Limitations

- **Data Source**: Uses yfinance, which may have occasional gaps or delays
- **No Real-time Data**: Data may be delayed by 15+ minutes
- **Best Effort Fundamentals**: Some metrics may not be available for all tickers
- **Simple Analysis**: Uses basic rule-based interpretation (no ML/AI)
- **Not Financial Advice**: Educational tool only

## Project Structure

```
.
├── main.py              # CLI entry point
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── src/
    ├── __init__.py     # Package initialization
    ├── data.py         # Data fetching with yfinance
    ├── technicals.py   # Technical indicator calculations
    ├── fundamentals.py # Fundamental data extraction
    ├── formatters.py   # Output formatting
    └── analysis.py     # Interpretation and analysis logic
```

## Examples

### Example 1: Basic Analysis

```bash
python main.py AAPL
```

This will display a comprehensive report for Apple Inc. including all sections.

### Example 2: Short-term Analysis

```bash
python main.py MSFT --period 3mo
```

Analyze Microsoft with only 3 months of historical data.

### Example 3: JSON Output

```bash
python main.py TSLA --json > tesla_analysis.json
```

Save Tesla's analysis to a JSON file for further processing.

## Troubleshooting

### "No historical data found"
- Verify the ticker symbol is correct
- Check your internet connection
- Try a different period (e.g., --period 1y)

### "Insufficient data"
- The ticker may be newly listed
- Try a shorter period
- Some metrics may still display as N/A

### Module Import Errors
- Ensure you've installed all requirements: `pip install -r requirements.txt`
- Check that you're running Python 3.8+

## Future Enhancements (Post-Phase 0)

- DCF valuation model
- Streamlit web UI
- Additional technical indicators
- Comparison between multiple tickers
- Historical backtesting capabilities

## License

This project is for educational purposes only.

## Contributing

This is a Phase 0 educational project. Feel free to fork and extend for your own learning purposes.
