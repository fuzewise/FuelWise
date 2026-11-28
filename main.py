import tkinter as tk
from tkinter import ttk
from data_manager import DataManager
from tab_analytics import ChartTab, LogTableTab
from tab_calculator import CalculatorTab
from theme_manager import ThemeManager


class FuelWiseApp:

    def __init__(self, root):
        self.root = root
        self.root.title("FuelWise - Kalkulator & Pencatat BBM")
        self.root.geometry("780x570")

        self.dm = DataManager()
        self.tm = ThemeManager()

        # Header Bar
        self.header = tk.Frame(root, pady=12, padx=15)
        self.header.pack(fill="x")

        self.lbl_title = tk.Label(
            self.header,
            text="⛽ FuelWise — Fuel Consumption & Expense Tracker",
            font=("Segoe UI", 13, "bold"),
        )
        self.lbl_title.pack(side="left")

        # Tombol Toggle Dark/Light Mode di Pojok Kanan
        self.btn_theme = tk.Button(
            self.header,
            text="🌙 Dark Mode",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            padx=10,
            pady=4,
            cursor="hand2",
            command=self.toggle_theme,
        )
        self.btn_theme.pack(side="right")

        # Notebook (Tabs)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=15, pady=15)

        self.tab_calc = CalculatorTab(
            self.notebook, self.dm, self.tm, self.sync_all_views
        )
        self.tab_log = LogTableTab(
            self.notebook, self.dm, self.tm, self.sync_all_views
        )
        self.tab_chart = ChartTab(self.notebook, self.dm, self.tm)

        self.notebook.add(self.tab_calc, text="1. Kalkulator & Input")
        self.notebook.add(self.tab_log, text="2. Tabel Pencatatan")
        self.notebook.add(self.tab_chart, text="3. Grafik Analisis")

        self.apply_global_theme()

    def toggle_theme(self):
        mode = self.tm.toggle()
        if mode == "dark":
            self.btn_theme.config(text="☀️ Light Mode")
        else:
            self.btn_theme.config(text="🌙 Dark Mode")
        self.apply_global_theme()

    def apply_global_theme(self):
        t = self.tm.get()
        self.tm.apply_ttk_styles()

        self.root.configure(bg=t["bg_main"])
        self.header.configure(bg=t["bg_header"])
        self.lbl_title.configure(bg=t["bg_header"], fg=t["fg_header"])

        # Warna tombol toggle menyesuaikan kontras header
        if self.tm.current == "light":
            self.btn_theme.configure(bg="#3b82f6", fg="#ffffff")
        else:
            self.btn_theme.configure(bg="#334155", fg="#f8fafc")

        self.tab_calc.apply_theme()
        self.tab_log.apply_theme()
        self.tab_chart.apply_theme()

    def sync_all_views(self):
        self.tab_log.refresh()
        self.tab_chart.refresh()


if __name__ == "__main__":
    root = tk.Tk()
    app = FuelWiseApp(root)
    root.mainloop()
