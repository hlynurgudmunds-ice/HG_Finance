# API Reference Guide for HG Finance

## What is an API Call?

**API = Application Programming Interface**

When you make an API call, you're asking a remote server to give you data. The flow is:

```
┌─────────────┐         HTTP GET         ┌─────────────┐
│  Your Code  │ ────────────────────────→ │  API Server │
│   (Python)  │                           │             │
└─────────────┘         JSON Response     └─────────────┘
       ↑                 ←─────────────────────────────┘
       │
       └── Parse JSON, use data
```

## Examples in HG Finance

### Currency Exchange (exchangerate-api.com)

```python
from src.finance.currency import CurrencyConverter

converter = CurrencyConverter()
rates = converter.get_rates("ISK")  # ← API call happens here!
# Returns: {"GBP": 0.0059, "USD": 0.0079, ...}
```

**Behind the scenes:**
```
requests.get("https://api.exchangerate-api.com/v4/latest/ISK")
↓
{"rates": {"GBP": 0.0059, "USD": 0.0079, "EUR": 0.0068, ...}}
```

### Stock Quotes (yfinance)

```python
from src.finance.stocks import StockTicker

ticker = StockTicker()
quote = ticker.get_quote("AAPL")  # ← API call here!
# Returns: {"current_price": 306.78, "change_percent": 4.22, ...}
```

## API Rate Limits

Most free APIs limit how many requests you can make:

| API | Free Tier | Limit |
|-----|-----------|-------|
| exchangerate-api.com | Yes | 1,500 requests/month |
| yfinance | Yes (unofficial) | Unlimited (but could be rate-limited) |
| Alpha Vantage | Yes (with key) | 5 calls/minute, 500/day |
| IEX Cloud | Yes (with key) | 100 messages/month |

## How Caching Works

To avoid hitting rate limits, we cache the data:

```
First call:
  Your app → API Server → Save to .exchange_rates_cache.json
                              ↓
                         (1 hour fresh)

Second call within 1 hour:
  Your app → Read from cache (no API call!)
```

## Making Your Own API Calls

Simple example with `requests`:

```python
import requests
import json

# Fetch data
response = requests.get("https://api.exchangerate-api.com/v4/latest/ISK")
data = response.json()  # Parse JSON

# Use the data
print(data["rates"]["GBP"])  # 0.0059
```

## Common HTTP Methods

| Method | Purpose | Example |
|--------|---------|---------|
| GET | Fetch data | `requests.get(url)` |
| POST | Send data | `requests.post(url, data=...)` |
| PUT | Update data | `requests.put(url, data=...)` |
| DELETE | Remove data | `requests.delete(url)` |

## Public APIs You Can Use

### Currencies
- **exchangerate-api.com** (free tier, no key)
- **fixer.io** (requires key)
- **open-exchange-rates** (requires key)

### Stocks
- **yfinance** (Python lib, free, no key) ← We use this
- **Alpha Vantage** (requires key)
- **IEX Cloud** (requires key)
- **Finnhub** (requires key)

### Other Finance Data
- **coinbase** (Crypto prices)
- **worldbank** (Economic data)
- **quandl** (Alternative data)

## Next Steps

To add more features to HG Finance:

1. **Stock ticker GUI** - Build a Tkinter interface for stock lookup
2. **Historical charts** - Plot stock prices using matplotlib
3. **Portfolio tracker** - Save and track your investments
4. **Notifications** - Alert when stock price hits target
5. **API key management** - Handle auth keys securely
