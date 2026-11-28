# ⛽ FuelWise — Fuel Consumption & Expense Tracker

**FuelWise** adalah aplikasi desktop berbasis Python untuk menghitung efisiensi konsumsi bahan bakar (KM/L) serta mencatat dan memantau riwayat pengeluaran BBM kendaraan Anda secara berkala.

---

## ✨ Fitur Utama

* **Kalkulator & Pencatatan BBM:** Hitung estimasi konsumsi BBM secara cepat (*Hitung Saja*) atau langsung simpan riwayat penggunaan berdasarkan tanggal, jarak tempuh (KM), volume BBM (Liter), dan harga per liter (Rp).
* **Tabel Rekapitulasi Otomatis:** Pantau riwayat pengisian beserta total jarak tempuh, total liter, rata-rata efisiensi (KM/L), dan total pengeluaran berdasarkan rekap harian atau periode tertentu.
* **Grafik Analisis Visual:** Visualisasikan tren pengeluaran (Rp) maupun efisiensi bahan bakar secara bulanan untuk membantu evaluasi biaya operasional kendaraan.
* **Dukungan Dark Mode & Light Mode:** Ubah tampilan antarmuka secara instan antara mode terang dan mode gelap melalui tombol tema di pojok kanan atas.

---

## 📸 Tampilan Aplikasi

### 1. Kalkulator & Input
![Kalkulator & Input](https://github.com)

### 2. Tabel Pencatatan
![Tabel Pencatatan](https://github.com)

### 3. Grafik Analisis
![Grafik Analisis](https://github.com)

---

## 📂 Struktur Proyek

```text
FuelWise/
├── main.py             # Entry point aplikasi & pengaturan header/tema
├── theme_manager.py    # Pengelola palet warna Light & Dark Mode
├── data_manager.py     # Manajemen penyimpanan & pengolahan data riwayat BBM
├── tab_calculator.py   # Antarmuka & logika Tab 1 (Kalkulator & Input)
├── tab_analytics.py    # Antarmuka & logika Tab 2 (Tabel) dan Tab 3 (Grafik)
└── FuelWise.spec       # Konfigurasi build executable (PyInstaller)
```

---

## 🚀 Cara Menjalankan

1. **Clone repositori ini:**
   ```bash
   git clone https://github.com
   cd FuelWise
   ```

2. **Pastikan Python sudah terinstal** (disarankan Python 3.8 ke atas), lalu instal pustaka tambahan jika diperlukan (misalnya `matplotlib` untuk grafik):
   ```bash
   pip install matplotlib
   ```

3. **Jalankan aplikasi:**
   ```bash
   python main.py
   ```
