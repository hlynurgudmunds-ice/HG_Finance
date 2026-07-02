import tkinter as tk
from tkinter import ttk, messagebox
from src.finance.salary import SalaryConverter


class SalaryConverterApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("HG Salary Converter")
        self.root.geometry("700x700")
        self.converter = SalaryConverter()
        self._build_ui()

    def _format_number(self, value: str) -> str:
        """Format number with commas for thousands."""
        if not value:
            return ""
        try:
            num = float(value.replace(",", ""))
            if num >= 1000:
                return f"{num:,.0f}"
            return value.replace(",", "")
        except ValueError:
            return value

    def _on_amount_change(self, *args):
        """Format the amount field with commas as user types."""
        current = self.amount_var.get()
        formatted = self._format_number(current)
        if formatted != current and formatted:
            self.amount_var.set(formatted)

    def _build_ui(self):
        main_frame = ttk.Frame(self.root, padding=12)
        main_frame.pack(fill="both", expand=True)

        title = ttk.Label(main_frame, text="Salary Converter", font=("Arial", 14, "bold"))
        title.pack(pady=10)

        subtitle = ttk.Label(
            main_frame,
            text="Enter salary in any currency/period and see all conversions",
            font=("Arial", 10),
        )
        subtitle.pack(pady=(0, 20))

        input_frame = ttk.LabelFrame(main_frame, text="Input", padding=10)
        input_frame.pack(fill="x", padx=5, pady=5)

        ttk.Label(input_frame, text="Amount").grid(row=0, column=0, sticky="w")
        self.amount_var = tk.StringVar(value="100000")
        self.amount_var.trace("w", self._on_amount_change)
        amount_entry = ttk.Entry(input_frame, textvariable=self.amount_var, width=20)
        amount_entry.grid(row=0, column=1, sticky="w", padx=10)
        amount_entry.bind("<Return>", lambda e: self._convert())

        ttk.Label(input_frame, text="Currency & Period").grid(row=1, column=0, sticky="w")
        self.currency_var = tk.StringVar(value="isk_month")
        currency_menu = ttk.Combobox(
            input_frame,
            textvariable=self.currency_var,
            values=[
                "isk_month",
                "isk_year",
                "gbp_month",
                "gbp_year",
                "usd_month",
                "usd_year",
            ],
            state="readonly",
            width=18,
        )
        currency_menu.grid(row=1, column=1, sticky="w", padx=10)
        currency_menu.bind("<Return>", lambda e: self._convert())

        ttk.Button(input_frame, text="Convert", command=self._convert).grid(
            row=2, column=0, columnspan=2, pady=10, sticky="ew"
        )

        rates_frame = ttk.LabelFrame(main_frame, text="Live Exchange Rates", padding=10)
        rates_frame.pack(fill="x", padx=5, pady=5)

        self.rates_text = tk.Text(rates_frame, height=3, width=60, state="disabled", wrap="word")
        self.rates_text.pack(fill="x")

        output_frame = ttk.LabelFrame(main_frame, text="Results", padding=10)
        output_frame.pack(fill="both", expand=True, padx=5, pady=5)

        self.output_text = tk.Text(
            output_frame, height=15, width=60, state="disabled", wrap="word"
        )
        self.output_text.pack(fill="both", expand=True)

    def _display_rates(self) -> None:
        """Display the current exchange rates."""
        try:
            rates = self.converter.converter.get_rates("ISK")
            if rates:
                gbp_rate = rates.get("GBP", 0)
                usd_rate = rates.get("USD", 0)
                
                rates_text = (
                    f"1 ISK = {gbp_rate:.6f} GBP  |  "
                    f"1 ISK = {usd_rate:.6f} USD  |  "
                    f"1 GBP = {1/gbp_rate:.4f} ISK  |  "
                    f"1 USD = {1/usd_rate:.4f} ISK"
                )
                
                self.rates_text.config(state="normal")
                self.rates_text.delete("1.0", tk.END)
                self.rates_text.insert("1.0", rates_text)
                self.rates_text.config(state="disabled")
        except Exception:
            pass

    def _convert(self) -> None:
        try:
            amount_str = self.amount_var.get().replace(",", "")
            amount = float(amount_str)
        except ValueError:
            messagebox.showerror("Invalid input", "Amount must be a number")
            return

        currency = self.currency_var.get()

        try:
            if currency == "isk_month":
                result = self.converter.isk_month_to_all(amount)
            elif currency == "isk_year":
                result = self.converter.isk_year_to_all(amount)
            elif currency == "gbp_month":
                result = self.converter.gbp_month_to_all(amount)
            elif currency == "gbp_year":
                result = self.converter.gbp_year_to_all(amount)
            elif currency == "usd_month":
                result = self.converter.usd_month_to_all(amount)
            else:  # usd_year
                result = self.converter.usd_year_to_all(amount)

            self._display_results(result)
            self._display_rates()
        except Exception as e:
            messagebox.showerror("Conversion Error", str(e))

    def _display_results(self, result: dict) -> None:
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", tk.END)

        lines = [
            "=" * 50,
            "SALARY CONVERSION RESULTS",
            "=" * 50,
            "",
            "ICELAND (ISK)",
            f"  Per Month:  {result['isk_per_month']:>15,.2f} kr",
            f"  Per Year:   {result['isk_per_year']:>15,.2f} kr",
            "",
            "UNITED KINGDOM (GBP)",
            f"  Per Month:  {result['gbp_per_month']:>15,.2f} £",
            f"  Per Year:   {result['gbp_per_year']:>15,.2f} £",
            "",
            "UNITED STATES (USD)",
            f"  Per Month:  {result['usd_per_month']:>15,.2f} $",
            f"  Per Year:   {result['usd_per_year']:>15,.2f} $",
            "",
            "=" * 50,
        ]

        output_text = "\n".join(lines)
        self.output_text.insert("1.0", output_text)
        self.output_text.config(state="disabled")

    def run(self) -> None:
        self.root.mainloop()
