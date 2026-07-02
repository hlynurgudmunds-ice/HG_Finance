import requests
from datetime import datetime, timedelta
from typing import Dict, Optional
import json
import os


class CurrencyConverter:
    """Fetch and cache live exchange rates from API."""

    CACHE_FILE = ".exchange_rates_cache.json"
    CACHE_DURATION = 3600  # 1 hour in seconds
    BASE_URL = "https://api.exchangerate-api.com/v4/latest/"

    def __init__(self):
        self.cache = self._load_cache()

    def _load_cache(self) -> dict:
        """Load cached exchange rates if available and fresh."""
        if os.path.exists(self.CACHE_FILE):
            try:
                with open(self.CACHE_FILE, "r") as f:
                    data = json.load(f)
                    age = datetime.now().timestamp() - data.get("timestamp", 0)
                    if age < self.CACHE_DURATION:
                        return data
            except Exception:
                pass
        return {}

    def _save_cache(self, rates: Dict[str, float], base: str) -> None:
        """Save exchange rates to local cache."""
        self.cache = {
            "rates": rates,
            "base": base,
            "timestamp": datetime.now().timestamp(),
        }
        try:
            with open(self.CACHE_FILE, "w") as f:
                json.dump(self.cache, f)
        except Exception as e:
            print(f"Could not save cache: {e}")

    def get_rates(self, base_currency: str = "ISK") -> Optional[Dict[str, float]]:
        """Fetch exchange rates for base_currency against major currencies.

        Args:
            base_currency: ISO 4217 code (e.g., 'ISK', 'EUR', 'USD')

        Returns:
            Dict with exchange rates or None if fetch fails.
        """
        cached = self.cache.get("rates", {})
        if cached and self.cache.get("base") == base_currency:
            print("[OK] Using cached exchange rates")
            return cached

        try:
            print(f"[..] Fetching live exchange rates for {base_currency}...")
            response = requests.get(f"{self.BASE_URL}{base_currency}", timeout=5)
            response.raise_for_status()
            data = response.json()
            rates = data.get("rates", {})
            self._save_cache(rates, base_currency)
            print("[OK] Exchange rates fetched")
            return rates
        except requests.exceptions.RequestException as e:
            print(f"[ERROR] Failed to fetch rates: {e}")
            if cached:
                print("  Using cached rates instead")
                return cached
            return None

    def convert(
        self,
        amount: float,
        from_currency: str,
        to_currency: str,
    ) -> Optional[float]:
        """Convert amount from one currency to another.

        Args:
            amount: Amount to convert
            from_currency: Source currency code
            to_currency: Target currency code

        Returns:
            Converted amount or None if conversion fails.
        """
        rates = self.get_rates(from_currency)
        if not rates or to_currency not in rates:
            return None
        return amount * rates[to_currency]
