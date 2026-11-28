import tkinter as tk
from tkinter import messagebox, ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt


class LogTableTab(tk.Frame):

    def __init__(self, parent, data_manager, theme_manager, on_data_updated):
        super().__init__(parent, padx=15, pady=15)
        self.dm = data_manager
        self.tm = theme_manager
        self.on_data_updated = on_data_updated
        self.build_ui()
        self.apply_theme()

    def build_ui(self):
        self.top_bar = tk.Frame(self)
        self.top_bar.pack(fill="x", pady=(0, 10))

        self.lbl_filter = tk.Label(
            self.top_bar, text="Tampilkan Rekap:", font=("Segoe UI", 10, "bold")
        )
        self.lbl_filter.pack(side="left")

        self.filter_var = tk.StringVar(value="Harian")
        cb = ttk.Combobox(
            self.top_bar,
            textvariable=self.filter_var,
            values=["Harian", "Bulanan", "Tahunan"],
            state="readonly",
            width=15,
        )
        cb.pack(side="left", padx=10)
        cb.bind("<<ComboboxSelected>>", lambda e: self.refresh())

        self.btn_clear = tk.Button(
            self.top_bar,
            text="Hapus Semua Data",
            fg="white",
            font=("Segoe UI", 8, "bold"),
            relief="flat",
            padx=8,
            pady=3,
            cursor="hand2",
            command=self.hapus_data,
        )
        self.btn_clear.pack(side="right")

        cols = ("periode", "jarak", "liter", "rasio", "biaya")
        self.tree = ttk.Treeview(
            self, columns=cols, show="headings", height=15
        )

        headers = {
            "periode": ("Periode", 130, "center"),
            "jarak": ("Total Jarak (KM)", 120, "e"),
            "liter": ("Total BBM (Liter)", 120, "e"),
            "rasio": ("Rata-rata (KM/L)", 120, "e"),
            "biaya": ("Total Biaya", 150, "e"),
        }
        for col, (text, width, anchor) in headers.items():
            self.tree.heading(col, text=text)
            self.tree.column(col, width=width, anchor=anchor)

        self.tree.pack(fill="both", expand=True)
        self.refresh()

    def apply_theme(self):
        t = self.tm.get()
        self.configure(bg=t["bg_card"])
        self.top_bar.configure(bg=t["bg_card"])
        self.lbl_filter.configure(bg=t["bg_card"], fg=t["fg_text"])
        self.btn_clear.configure(bg=t["btn_danger"])

    def refresh(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for item in self.dm.get_aggregated_data(self.filter_var.get()):
            self.tree.insert(
                "",
                "end",
                values=(
                    item["periode"],
                    f"{item['jarak']:.1f} km",
                    f"{item['liter']:.2f} L",
                    f"{item['rasio']:.2f} km/L",
                    self.dm.format_rupiah(item["biaya"]),
                ),
            )

    def hapus_data(self):
        if messagebox.askyesno(
            "Konfirmasi", "Yakin ingin menghapus seluruh riwayat?"
        ):
            self.dm.clear_all()
            self.on_data_updated()


class ChartTab(tk.Frame):

    def __init__(self, parent, data_manager, theme_manager):
        super().__init__(parent, padx=15, pady=15)
        self.dm = data_manager
        self.tm = theme_manager
        self.build_ui()
        self.apply_theme()

    def build_ui(self):
        self.ctrl = tk.Frame(self)
        self.ctrl.pack(fill="x", pady=(0, 5))

        self.lbl_p = tk.Label(
            self.ctrl, text="Periode Grafik:", font=("Segoe UI", 9, "bold")
        )
        self.lbl_p.pack(side="left")

        self.chart_period = tk.StringVar(value="Bulanan")
        cb_p = ttk.Combobox(
            self.ctrl,
            textvariable=self.chart_period,
            values=["Harian", "Bulanan", "Tahunan"],
            state="readonly",
            width=12,
        )
        cb_p.pack(side="left", padx=8)
        cb_p.bind("<<ComboboxSelected>>", lambda e: self.refresh())

        self.lbl_m = tk.Label(
            self.ctrl, text="Metrik:", font=("Segoe UI", 9, "bold")
        )
        self.lbl_m.pack(side="left", padx=(10, 0))

        self.chart_metric = tk.StringVar(value="Total Biaya (Rp)")
        cb_m = ttk.Combobox(
            self.ctrl,
            textvariable=self.chart_metric,
            values=[
                "Total Biaya (Rp)",
                "Total BBM (Liter)",
                "Efisiensi (KM/Liter)",
            ],
            state="readonly",
            width=20,
        )
        cb_m.pack(side="left", padx=8)
        cb_m.bind("<<ComboboxSelected>>", lambda e: self.refresh())

        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)

    def apply_theme(self):
        t = self.tm.get()
        self.configure(bg=t["bg_card"])
        self.ctrl.configure(bg=t["bg_card"])
        self.lbl_p.configure(bg=t["bg_card"], fg=t["fg_text"])
        self.lbl_m.configure(bg=t["bg_card"], fg=t["fg_text"])
        self.container.configure(bg=t["bg_card"])
        self.refresh()

    def refresh(self):
        t = self.tm.get()
        for w in self.container.winfo_children():
            w.destroy()

        data = self.dm.get_aggregated_data(self.chart_period.get())
        if not data:
            tk.Label(
                self.container,
                text="Belum ada data untuk ditampilkan.\nTambahkan catatan di Tab 1.",
                bg=t["bg_card"],
                fg=t["fg_muted"],
                font=("Segoe UI", 10),
            ).pack(expand=True)
            return

        labels = [d["periode"] for d in data]
        metrik = self.chart_metric.get()

        if metrik == "Total Biaya (Rp)":
            values, warna = [d["biaya"] for d in data], "#3b82f6"
        elif metrik == "Total BBM (Liter)":
            values, warna = [d["liter"] for d in data], "#10b981"
        else:
            values, warna = [d["rasio"] for d in data], "#f59e0b"

        fig, ax = plt.subplots(figsize=(6.5, 3.6), dpi=100)
        fig.patch.set_facecolor(t["chart_bg"])
        ax.set_facecolor(t["chart_bg"])

        bars = ax.bar(labels, values, color=warna, width=0.5)
        ax.set_title(
            f"{metrik} - Rekap {self.chart_period.get()}",
            fontsize=11,
            fontweight="bold",
            color=t["chart_fg"],
        )
        ax.grid(axis="y", linestyle="--", alpha=0.3, color=t["fg_muted"])
        ax.tick_params(axis="x", colors=t["chart_fg"], rotation=25, labelsize=8)
        ax.tick_params(axis="y", colors=t["chart_fg"], labelsize=8)

        for spine in ax.spines.values():
            spine.set_edgecolor(t["fg_muted"])

        for bar in bars:
            yval = bar.get_height()
            txt = (
                f"{yval:,.0f}"
                if metrik == "Total Biaya (Rp)"
                else f"{yval:.1f}"
            )
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                yval,
                txt,
                ha="center",
                va="bottom",
                fontsize=8,
                color=t["chart_fg"],
            )

        plt.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=self.container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
        plt.close(fig)
