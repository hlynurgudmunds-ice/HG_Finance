import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkFont
from src.finance.salary import SalaryConverter


class SalaryConverterApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("HG Salary Converter")
        self.root.geometry("900x1000")
        self.root.resizable(True, True)
        self.converter = SalaryConverter()
        self.dark_mode = False
        self.month_vals = {}
        self.year_vals = {}
        self._setup_styles()
        self._build_ui()
        self._update_colors()

    def _setup_styles(self):
        """Configure color schemes and fonts."""
        self.colors = {
            "light": {
                "bg": "#f8f9fa",
                "fg": "#2c3e50",
                "accent": "#3498db",
                "accent_light": "#ecf0f1",
                "isk_bg": "#fef3e6",
                "gbp_bg": "#e8f4f8",
                "usd_bg": "#f0e8f8",
                "border": "#bdc3c7",
                "text_primary": "#2c3e50",
                "text_secondary": "#7f8c8d",
            },
            "dark": {
                "bg": "#2c3e50",
                "fg": "#ecf0f1",
                "accent": "#3498db",
                "accent_light": "#34495e",
                "isk_bg": "#5d4e37",
                "gbp_bg": "#2c4a5f",
                "usd_bg": "#3d2c5f",
                "border": "#7f8c8d",
                "text_primary": "#ecf0f1",
                "text_secondary": "#bdc3c7",
            },
        }

        self.fonts = {
            "title": tkFont.Font(family="Segoe UI", size=16, weight="bold"),
            "heading": tkFont.Font(family="Segoe UI", size=12, weight="bold"),
            "normal": tkFont.Font(family="Segoe UI", size=10),
            "small": tkFont.Font(family="Segoe UI", size=9),
            "mono": tkFont.Font(family="Courier", size=10),
        }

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

    def _update_colors(self):
        """Apply the current color scheme."""
        mode = "dark" if self.dark_mode else "light"
        colors = self.colors[mode]

        self.root.config(bg=colors["bg"])
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TFrame", background=colors["bg"])
        style.configure("TLabel", background=colors["bg"], foreground=colors["text_primary"])
        style.configure("TLabelFrame", background=colors["bg"], foreground=colors["text_primary"])
        style.configure("TButton", background=colors["accent"], foreground="white")
        style.map("TButton", background=[("active", "#2980b9")])

    def _copy_to_clipboard(self, text: str):
        """Copy text to clipboard."""
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.root.update()
        messagebox.showinfo("Copied", "Value copied to clipboard!")

    def _build_ui(self):
        mode = "dark" if self.dark_mode else "light"
        colors = self.colors[mode]

        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill="both", expand=True, padx=0, pady=0)

        # Header with title
        header_frame = tk.Frame(main_frame, bg=colors["accent"], height=80)
        header_frame.pack(fill="x", padx=0, pady=0)
        header_frame.pack_propagate(False)

        title_label = tk.Label(
            header_frame,
            text="💰 Salary Converter",
            font=self.fonts["title"],
            bg=colors["accent"],
            fg="white",
        )
        title_label.pack(pady=15)

        # Main content frame
        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Input section
        input_frame = tk.Frame(content_frame, bg=colors["accent_light"], relief="flat", bd=1)
        input_frame.pack(fill="x", pady=(0, 15))

        input_inner = ttk.Frame(input_frame)
        input_inner.pack(fill="x", padx=15, pady=15)

        ttk.Label(input_inner, text="Amount", font=self.fonts["heading"]).grid(
            row=0, column=0, sticky="w", pady=(0, 8)
        )

        self.amount_var = tk.StringVar(value="100000")
        self.amount_var.trace("w", self._on_amount_change)
        amount_entry = ttk.Entry(input_inner, textvariable=self.amount_var, width=30, font=self.fonts["normal"])
        amount_entry.grid(row=0, column=1, sticky="ew", padx=(10, 0))
        amount_entry.bind("<Return>", lambda e: self._convert())

        ttk.Label(input_inner, text="Currency & Period", font=self.fonts["heading"]).grid(
            row=1, column=0, sticky="w", pady=(15, 8)
        )

        self.currency_var = tk.StringVar(value="ISK per month")
        currency_menu = ttk.Combobox(
            input_inner,
            textvariable=self.currency_var,
            values=[
                "ISK per month",
                "ISK per year",
                "GBP per month",
                "GBP per year",
                "USD per month",
                "USD per year",
            ],
            state="readonly",
            width=27,
            font=self.fonts["normal"],
        )
        currency_menu.grid(row=1, column=1, sticky="ew", padx=(10, 0))
        currency_menu.bind("<Return>", lambda e: self._convert())

        # Map display names back to codes
        self.currency_map = {
            "ISK per month": "isk_month",
            "ISK per year": "isk_year",
            "GBP per month": "gbp_month",
            "GBP per year": "gbp_year",
            "USD per month": "usd_month",
            "USD per year": "usd_year",
        }

        input_inner.columnconfigure(1, weight=1)

        # Quick presets
        preset_frame = ttk.Frame(content_frame)
        preset_frame.pack(fill="x", pady=(0, 15))

        ttk.Label(preset_frame, text="Quick presets:", font=self.fonts["small"]).pack(side="left", padx=(0, 10))

        presets = [
            ("🇮🇸 Min wage", "isk_month", 200000),
            ("🇮🇸 Med salary", "isk_month", 500000),
            ("🇬🇧 £30k/yr", "gbp_year", 30000),
            ("🇺🇸 $60k/yr", "usd_year", 60000),
        ]

        for label, currency, amount in presets:
            ttk.Button(
                preset_frame,
                text=label,
                command=lambda c=currency, a=amount: self._set_preset(c, a),
            ).pack(side="left", padx=3)

        # Convert button (larger, prominent)
        btn_frame = ttk.Frame(content_frame)
        btn_frame.pack(fill="x", pady=(0, 20))

        convert_btn = tk.Button(
            btn_frame,
            text="CONVERT",
            command=self._convert,
            bg=colors["accent"],
            fg="white",
            font=tkFont.Font(family="Segoe UI", size=11, weight="bold"),
            height=2,
            cursor="hand2",
        )
        convert_btn.pack(fill="x")

        # Exchange rates display
        rates_frame = tk.Frame(content_frame, bg=colors["accent_light"], relief="flat", bd=1)
        rates_frame.pack(fill="x", pady=(0, 15))

        rates_inner = ttk.Frame(rates_frame)
        rates_inner.pack(fill="x", padx=15, pady=12)

        ttk.Label(rates_inner, text="📊 Live Exchange Rates", font=self.fonts["heading"]).pack(anchor="w", pady=(0, 8))

        self.rates_text = tk.Text(
            rates_inner,
            height=2,
            width=60,
            state="disabled",
            wrap="word",
            font=self.fonts["mono"],
            bg=colors["bg"],
            fg=colors["text_primary"],
            relief="flat",
            bd=0,
        )
        self.rates_text.pack(fill="x")

        # Results section
        results_label = ttk.Label(content_frame, text="Conversion Results", font=self.fonts["heading"])
        results_label.pack(anchor="w", pady=(20, 10))

        # ISK Results
        self._create_currency_section(content_frame, "ISK", "kr", colors["isk_bg"], "isk")

        # GBP Results
        self._create_currency_section(content_frame, "GBP", "£", colors["gbp_bg"], "gbp")

        # USD Results
        self._create_currency_section(content_frame, "USD", "$", colors["usd_bg"], "usd")

        # Theme toggle at bottom
        toggle_frame = ttk.Frame(content_frame)
        toggle_frame.pack(fill="x", pady=(20, 0))

        ttk.Button(
            toggle_frame,
            text="🌙 Dark Mode" if not self.dark_mode else "☀️ Light Mode",
            command=self._toggle_theme,
        ).pack(side="right")

    def _create_currency_section(self, parent, currency: str, symbol: str, bg_color: str, key: str):
        """Create a currency result section."""
        mode = "dark" if self.dark_mode else "light"
        colors = self.colors[mode]

        section = tk.Frame(parent, bg=bg_color, relief="flat", bd=1, padx=15, pady=12)
        section.pack(fill="x", pady=8)

        title = tk.Label(
            section,
            text=f"{currency} - {symbol}",
            font=self.fonts["heading"],
            bg=bg_color,
            fg=colors["text_primary"],
        )
        title.pack(anchor="w", pady=(0, 10))

        # Per month
        month_frame = tk.Frame(section, bg=bg_color)
        month_frame.pack(fill="x", pady=4)

        month_label = tk.Label(month_frame, text="Per Month:", font=self.fonts["normal"], bg=bg_color, width=12)
        month_label.pack(side="left", padx=(0, 10))

        month_value = tk.Label(
            month_frame,
            text="--",
            font=self.fonts["mono"],
            bg=bg_color,
            fg=colors["accent"],
        )
        month_value.pack(side="left", padx=(10, 5))
        self.month_vals[key] = month_value

        ttk.Button(
            month_frame,
            text="Copy",
            command=lambda w=month_value: self._copy_to_clipboard(w.cget("text")),
        ).pack(side="left", padx=2)

        # Per year
        year_frame = tk.Frame(section, bg=bg_color)
        year_frame.pack(fill="x", pady=4)

        year_label = tk.Label(year_frame, text="Per Year:", font=self.fonts["normal"], bg=bg_color, width=12)
        year_label.pack(side="left", padx=(0, 10))

        year_value = tk.Label(
            year_frame,
            text="--",
            font=self.fonts["mono"],
            bg=bg_color,
            fg=colors["accent"],
        )
        year_value.pack(side="left", padx=(10, 5))
        self.year_vals[key] = year_value

        ttk.Button(
            year_frame,
            text="Copy",
            command=lambda w=year_value: self._copy_to_clipboard(w.cget("text")),
        ).pack(side="left", padx=2)

    def _set_preset(self, currency: str, amount: float):
        """Set a preset amount and currency."""
        # Find display name from code
        for display, code in self.currency_map.items():
            if code == currency:
                self.currency_var.set(display)
                break

        self.amount_var.set(f"{amount:,.0f}")
        self._convert()

    def _toggle_theme(self):
        """Toggle between dark and light mode."""
        self.dark_mode = not self.dark_mode
        self._update_colors()

        # Rebuild UI with new colors
        for widget in self.root.winfo_children():
            widget.destroy()

        self._build_ui()
        self._convert()

    def _convert(self) -> None:
        try:
            amount_str = self.amount_var.get().replace(",", "")
            amount = float(amount_str)
        except ValueError:
            messagebox.showerror("Invalid input", "Amount must be a number")
            return

        currency_display = self.currency_var.get()
        currency = self.currency_map.get(currency_display, "isk_month")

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
        """Update all result labels with values."""
        if self.month_vals.get("isk"):
            val = result["isk_per_month"]
            self.month_vals["isk"].config(text=f"{val:,.2f} kr" if val else "--")

        if self.year_vals.get("isk"):
            val = result["isk_per_year"]
            self.year_vals["isk"].config(text=f"{val:,.2f} kr" if val else "--")

        if self.month_vals.get("gbp"):
            val = result["gbp_per_month"]
            self.month_vals["gbp"].config(text=f"{val:,.2f} £" if val else "--")

        if self.year_vals.get("gbp"):
            val = result["gbp_per_year"]
            self.year_vals["gbp"].config(text=f"{val:,.2f} £" if val else "--")

        if self.month_vals.get("usd"):
            val = result["usd_per_month"]
            self.month_vals["usd"].config(text=f"{val:,.2f} $" if val else "--")

        if self.year_vals.get("usd"):
            val = result["usd_per_year"]
            self.year_vals["usd"].config(text=f"{val:,.2f} $" if val else "--")

    def _display_rates(self) -> None:
        """Display the current exchange rates."""
        try:
            rates = self.converter.converter.get_rates("ISK")
            if rates:
                gbp_rate = rates.get("GBP", 0)
                usd_rate = rates.get("USD", 0)

                rates_text = (
                    f"1 ISK = {gbp_rate:.6f} GBP  |  1 ISK = {usd_rate:.6f} USD  |  "
                    f"1 GBP = {1/gbp_rate:.4f} ISK  |  1 USD = {1/usd_rate:.4f} ISK"
                )

                self.rates_text.config(state="normal")
                self.rates_text.delete("1.0", tk.END)
                self.rates_text.insert("1.0", rates_text)
                self.rates_text.config(state="disabled")
        except Exception:
            pass

    def run(self) -> None:
        self.root.mainloop()
