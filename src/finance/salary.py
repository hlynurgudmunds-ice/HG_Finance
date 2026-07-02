from src.finance.currency import CurrencyConverter


class SalaryConverter:
    """Convert salary amounts across different currencies and time periods."""

    def __init__(self):
        self.converter = CurrencyConverter()
        self._rates = None

    def _ensure_rates(self) -> bool:
        """Load exchange rates if not already loaded."""
        if self._rates is None:
            self._rates = self.converter.get_rates("ISK")
        return self._rates is not None

    def isk_month_to_all(self, isk_per_month: float) -> dict:
        """Convert ISK per month to all other formats."""
        if not self._ensure_rates():
            raise ValueError("Could not fetch exchange rates")

        isk_per_year = isk_per_month * 12
        gbp_per_year = self.converter.convert(isk_per_year, "ISK", "GBP")
        gbp_per_month = gbp_per_year / 12 if gbp_per_year else None
        usd_per_year = self.converter.convert(isk_per_year, "ISK", "USD")
        usd_per_month = usd_per_year / 12 if usd_per_year else None

        return {
            "isk_per_month": isk_per_month,
            "isk_per_year": isk_per_year,
            "gbp_per_month": gbp_per_month,
            "gbp_per_year": gbp_per_year,
            "usd_per_month": usd_per_month,
            "usd_per_year": usd_per_year,
        }

    def isk_year_to_all(self, isk_per_year: float) -> dict:
        """Convert ISK per year to all other formats."""
        isk_per_month = isk_per_year / 12
        return self.isk_month_to_all(isk_per_month)

    def gbp_month_to_all(self, gbp_per_month: float) -> dict:
        """Convert GBP per month to all other formats."""
        if not self._ensure_rates():
            raise ValueError("Could not fetch exchange rates")

        gbp_per_year = gbp_per_month * 12
        isk_per_year = self.converter.convert(gbp_per_year, "GBP", "ISK")
        isk_per_month = isk_per_year / 12 if isk_per_year else None
        usd_per_year = self.converter.convert(gbp_per_year, "GBP", "USD")
        usd_per_month = usd_per_year / 12 if usd_per_year else None

        return {
            "isk_per_month": isk_per_month,
            "isk_per_year": isk_per_year,
            "gbp_per_month": gbp_per_month,
            "gbp_per_year": gbp_per_year,
            "usd_per_month": usd_per_month,
            "usd_per_year": usd_per_year,
        }

    def gbp_year_to_all(self, gbp_per_year: float) -> dict:
        """Convert GBP per year to all other formats."""
        gbp_per_month = gbp_per_year / 12
        return self.gbp_month_to_all(gbp_per_month)

    def usd_month_to_all(self, usd_per_month: float) -> dict:
        """Convert USD per month to all other formats."""
        if not self._ensure_rates():
            raise ValueError("Could not fetch exchange rates")

        usd_per_year = usd_per_month * 12
        isk_per_year = self.converter.convert(usd_per_year, "USD", "ISK")
        isk_per_month = isk_per_year / 12 if isk_per_year else None
        gbp_per_year = self.converter.convert(usd_per_year, "USD", "GBP")
        gbp_per_month = gbp_per_year / 12 if gbp_per_year else None

        return {
            "isk_per_month": isk_per_month,
            "isk_per_year": isk_per_year,
            "gbp_per_month": gbp_per_month,
            "gbp_per_year": gbp_per_year,
            "usd_per_month": usd_per_month,
            "usd_per_year": usd_per_year,
        }

    def usd_year_to_all(self, usd_per_year: float) -> dict:
        """Convert USD per year to all other formats."""
        usd_per_month = usd_per_year / 12
        return self.usd_month_to_all(usd_per_month)
