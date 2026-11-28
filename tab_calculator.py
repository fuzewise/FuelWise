from datetime import datetime
import tkinter as tk
from tkinter import messagebox


class CalculatorTab(tk.Frame):

    def __init__(self, parent, data_manager, theme_manager, on_data_updated):
        super().__init__(parent, padx=15, pady=15)
        self.dm = data_manager
        self.tm = theme_manager
        self.on_data_updated = on_data_updated
        self.build_ui()
        self.apply_theme()

    def build_ui(self):
        self.frame_form = tk.LabelFrame(
            self,
            text=" Catat Penggunaan BBM Riil ",
            font=("Segoe UI", 10, "bold"),
            padx=15,
            pady=15,
        )
        self.frame_form.pack(fill="x", pady=(0, 15))

        self.labels = []
        fields = [
            ("Tanggal (YYYY-MM-DD):", datetime.now().strftime("%Y-%m-%d")),
            ("Jarak Tempuh (KM):", ""),
            ("BBM Terpakai (Liter):", ""),
            ("Harga per Liter (Rp):", "10000"),
        ]
        self.entries = []

        for idx, (text, default_val) in enumerate(fields):
            lbl = tk.Label(self.frame_form, text=text, font=("Segoe UI", 9))
            lbl.grid(row=idx, column=0, sticky="w", pady=5)
            self.labels.append(lbl)

            ent = tk.Entry(self.frame_form, width=25, relief="flat", bd=4)
            if default_val:
                ent.insert(0, default_val)
            ent.grid(row=idx, column=1, padx=10, pady=5)
            self.entries.append(ent)

        self.ent_tanggal, self.ent_jarak, self.ent_liter, self.ent_harga = (
            self.entries
        )

        self.btn_frame = tk.Frame(self.frame_form)
        self.btn_frame.grid(row=4, column=0, columnspan=2, pady=12)

        self.btn_calc = tk.Button(
            self.btn_frame,
            text="Hitung Saja",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=5,
            relief="flat",
            cursor="hand2",
            command=lambda: self.proses(simpan=False),
        )
        self.btn_calc.pack(side="left", padx=5)

        self.btn_save = tk.Button(
            self.btn_frame,
            text="Hitung & Simpan ke Riwayat",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=5,
            relief="flat",
            cursor="hand2",
            command=lambda: self.proses(simpan=True),
        )
        self.btn_save.pack(side="left", padx=5)

        self.lbl_hasil = tk.Label(
            self,
            text="Hasil perhitungan akan muncul di sini.",
            font=("Segoe UI", 11, "bold"),
            pady=15,
            padx=15,
            justify="left",
        )
        self.lbl_hasil.pack(fill="x")

    def apply_theme(self):
        t = self.tm.get()
        self.configure(bg=t["bg_card"])
        self.frame_form.configure(bg=t["bg_card"], fg=t["fg_text"])
        self.btn_frame.configure(bg=t["bg_card"])

        for lbl in self.labels:
            lbl.configure(bg=t["bg_card"], fg=t["fg_text"])

        for ent in self.entries:
            ent.configure(
                bg=t["input_bg"],
                fg=t["input_fg"],
                insertbackground=t["input_fg"],
            )

        self.btn_calc.configure(bg=t["btn_secondary"])
        self.btn_save.configure(bg=t["btn_primary"])
        self.lbl_hasil.configure(bg=t["box_bg"], fg=t["box_fg"])

    def proses(self, simpan=False):
        try:
            tanggal = self.ent_tanggal.get().strip()
            jarak = float(self.ent_jarak.get())
            liter = float(self.ent_liter.get())
            harga = float(self.ent_harga.get() or 0)

            if jarak <= 0 or liter <= 0:
                raise ValueError

            rasio = jarak / liter
            biaya = liter * harga
            biaya_km = biaya / jarak

            self.lbl_hasil.config(
                text=(
                    f"Konsumsi Rata-rata : {rasio:.2f} KM/Liter\n"
                    f"Total Biaya BBM    : {self.dm.format_rupiah(biaya)}\n"
                    f"Biaya per KM       : {self.dm.format_rupiah(biaya_km)} / KM"
                )
            )

            if simpan:
                self.dm.add_record(tanggal, jarak, liter, harga)
                self.on_data_updated()
                messagebox.showinfo(
                    "Tersimpan", "Catatan BBM berhasil disimpan!"
                )

        except ValueError:
            messagebox.showerror(
                "Input Salah",
                "Pastikan format tanggal YYYY-MM-DD dan angka jarak/liter valid (> 0).",
            )
