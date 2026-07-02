# HG Finance

Personal finance tools for salary conversion and stock analysis.

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# Run the salary converter
.venv\Scripts\python.exe salary_converter.py
```

## Modules

### Salary Converter

Convert salary between:
- ISK per month / year
- GBP per month / year
- USD per month / year

Uses live exchange rates fetched from [exchangerate-api.com](https://exchangerate-api.com/).

## About APIs & Data Fetching

### What is an API Call?

Yes! Fetching live exchange rates or stock prices is an **API call**. Here's the flow:

```
Your app → HTTP Request → API Server → Database → JSON Response → Your app
```

When you call `requests.get("https://api.exchangerate-api.com/v4/latest/ISK")`, you're:
1. Sending a **GET request** to their server
2. Their API returns a **JSON response** with exchange rates
3. Your app parses the JSON and uses the data

### API Tiers

Most free APIs have:
- **Rate limits** (e.g., 1500 requests/month)
- **Free tier** (limited features)
- **Paid tier** (more requests, features)

### APIs Used in This Project

#### Currency Exchange
- **exchangerate-api.com**: Free tier, no authentication needed (1500 requests/month)
- **fixer.io**: Also free tier available
- **open-exchange-rates**: Free tier with API key

#### Stock Data
For the stock ticker feature (planned):
- **yfinance** (Python library, no API key): Free, not official but very reliable
- **Alpha Vantage**: Free tier with API key (500 requests/day)
- **IEX Cloud**: Free tier with API key
- **Financial Modeling Prep**: Free tier with API key

## Next Features

- [ ] Stock ticker lookup (e.g., "AAPL", "MSFT")
- [ ] Recent trade data
- [ ] Historical price charts
- [ ] Salary comparison by country
- [ ] Export to CSV/Excel
