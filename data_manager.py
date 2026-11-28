from collections import defaultdict
from datetime import datetime
import json
import os
import shutil
import sys

# Menentukan lokasi folder agar aman saat menjadi .exe
if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(BASE_DIR, "fuelwise_records.json")
BACKUP_FILE = os.path.join(BASE_DIR, "fuelwise_records_backup.json")


class DataManager:

    def __init__(self):
        self.records = self.load_data()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as f:
                    return json.load(f)
            except Exception:
                # Jika file utama rusak, coba pulihkan dari file backup
                if os.path.exists(BACKUP_FILE):
                    try:
                        with open(BACKUP_FILE, "r") as f:
                            return json.load(f)
                    except Exception:
                        return []
                return []
        return []

    def save_data(self):
        # 1. Buat backup otomatis dari data sebelumnya jika sudah ada
        if os.path.exists(DATA_FILE):
            shutil.copy2(DATA_FILE, BACKUP_FILE)

        # 2. Tulis ke file sementara dulu agar aman jika mati lampu mendadak
        temp_file = DATA_FILE + ".tmp"
        with open(temp_file, "w") as f:
            json.dump(self.records, f, indent=4)

        # 3. Ganti file utama secara aman
        os.replace(temp_file, DATA_FILE)

    def add_record(self, tanggal, jarak, liter, harga):
        datetime.strptime(tanggal, "%Y-%m-%d")  # Validasi format tanggal
        if jarak <= 0 or liter <= 0:
            raise ValueError("Jarak dan liter harus lebih dari 0")

        km_per_liter = jarak / liter
        total_biaya = liter * harga

        record = {
            "tanggal": tanggal,
            "jarak": round(jarak, 2),
            "liter": round(liter, 2),
            "biaya": round(total_biaya, 0),
            "rasio": round(km_per_liter, 2),
        }
        self.records.append(record)
        self.records.sort(key=lambda x: x["tanggal"])
        self.save_data()
        return record

    def clear_all(self):
        self.records = []
        self.save_data()

    def get_aggregated_data(self, mode):
        grouped = defaultdict(lambda: {"jarak": 0.0, "liter": 0.0, "biaya": 0.0})
        for r in self.records:
            if mode == "Harian":
                key = r["tanggal"]
            elif mode == "Bulanan":
                key = r["tanggal"][:7]
            else:
                key = r["tanggal"][:4]

            grouped[key]["jarak"] += r["jarak"]
            grouped[key]["liter"] += r["liter"]
            grouped[key]["biaya"] += r["biaya"]

        hasil = []
        for periode in sorted(grouped.keys()):
            d = grouped[periode]
            rasio = d["jarak"] / d["liter"] if d["liter"] > 0 else 0
            hasil.append({
                "periode": periode,
                "jarak": d["jarak"],
                "liter": d["liter"],
                "rasio": rasio,
                "biaya": d["biaya"],
            })
        return hasil

    @staticmethod
    def format_rupiah(angka):
        return f"Rp {angka:,.0f}".replace(",", ".")
