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
<img width="794" height="617" alt="Kalkulator & Input" src="https://github.com/user-attachments/assets/b7877dea-d4bf-4b7e-9692-10b194991e69" />

### 2. Tabel Pencatatan
<img width="796" height="618" alt="Tabel Pencatatan" src="https://github.com/user-attachments/assets/f5cb7521-0e13-4cb9-9892-c5e7dc2923e5" />

### 3. Grafik Analisis
<img width="795" height="618" alt="Grafik Analisis" src="https://github.com/user-attachments/assets/861fdd91-4cc1-46ed-a25f-bbf19fe39e26" />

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
