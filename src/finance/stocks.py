try:
    import yfinance
    YFINANCE_AVAILABLE = True
except ImportError:
    YFINANCE_AVAILABLE = False


class StockTicker:
    """Fetch stock data by ticker symbol (e.g., 'AAPL', 'MSFT')."""

    def __init__(self):
        if not YFINANCE_AVAILABLE:
            raise ImportError(
                "yfinance not installed. Run: pip install yfinance"
            )

    def get_quote(self, ticker: str) -> dict:
        """Get current stock price and info for a ticker.

        Args:
            ticker: Stock ticker symbol (e.g., 'AAPL', 'MSFT')

        Returns:
            Dict with current price, change, volume, etc.
        """
        ticker_obj = yfinance.Ticker(ticker)
        data = ticker_obj.info

        return {
            "symbol": ticker.upper(),
            "name": data.get("longName", "N/A"),
            "current_price": data.get("currentPrice", data.get("regularMarketPrice", None)),
            "currency": data.get("currency", "USD"),
            "change": data.get("regularMarketChange", None),
            "change_percent": data.get("regularMarketChangePercent", None),
            "volume": data.get("volume", None),
            "market_cap": data.get("marketCap", None),
            "pe_ratio": data.get("trailingPE", None),
        }

    def get_historical(self, ticker: str, period: str = "1mo") -> dict:
        """Get historical price data for a ticker.

        Args:
            ticker: Stock ticker symbol
            period: Time period ('1d', '5d', '1mo', '3mo', '1y', etc.)

        Returns:
            Dict with dates and prices (OHLCV data).
        """
        ticker_obj = yfinance.Ticker(ticker)
        hist = ticker_obj.history(period=period)

        return {
            "symbol": ticker.upper(),
            "period": period,
            "data": hist,
        }
