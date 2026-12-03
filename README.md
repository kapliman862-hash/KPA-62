# Personal Finance Tracker — Telegram Bot & Web Dashboard

Aplikasi pencatatan keuangan pribadi berbasis **FastAPI**, **SQLite**, **Telegram Bot API**, **APScheduler (WIB)**, dan **Web Dashboard** modern (Tailwind CSS + Chart.js).

## Fitur Utama

1. **Telegram Bot Bahasa Indonesia**
   - Catat transaksi langsung tanpa perintah, misalnya:
     - `Makan siang 20 ribu`
     - `Beli kopi 15.000`
     - `Bensin 50 ribu`
     - `Gaji 3 juta`
     - `Dapat uang tambahan 500 ribu`
   - Mendukung perintah: `/start`, `/menu`, `/catat`, `/saldo`, `/hariini`, `/minggu`, `/bulan`, `/riwayat`, `/hapus`, `/edit`, `/laporan`, `/target`, `/bantuan`.
2. **Web Dashboard Real-Time (`http://127.0.0.1:8080`)**
   - Ringkasan Keuangan: Total Pemasukan, Total Pengeluaran, Saldo Saat Ini, Sisa Anggaran Bulanan.
   - 5 Grafik Interaktif: Pengeluaran Harian, Mingguan, Bulanan, Diagram Kategori, dan Perbandingan Pemasukan vs Pengeluaran.
   - Riwayat Transaksi dengan filter, pencarian, edit, dan konfirmasi hapus.
   - Analisis Keuangan: Kategori terbesar, rata-rata harian, hari tertinggi, persentase kategori, perbandingan bulan lalu.
   - Pengaturan: Profil, Target Anggaran, Telegram Bot, Notifikasi Otomatis, dan Kategori Kustom.
3. **Laporan Otomatis Telegram (Zona Waktu `Asia/Jakarta` / WIB)**
   - Harian: setiap pukul **21.00 WIB**
   - Mingguan: setiap hari **Minggu pukul 20.00 WIB**
   - Bulanan: **tanggal terakhir setiap bulan pukul 20.00 WIB**

## Struktur Database (`data/finance.db`)

- `users`
- `transactions`
- `categories`
- `budgets`
- `telegram_settings`
- `notification_settings`

## Cara Konfigurasi Telegram Bot

1. Buka `@BotFather` di Telegram, buat bot baru (`/newbot`), lalu salin **Bot Token**.
2. Dapatkan **Telegram User ID** Anda (misal melalui `@userinfobot`).
3. Buka file `.env` di root proyek dan isi:
   ```env
   TELEGRAM_BOT_TOKEN=token_bot_anda_disini
   ALLOWED_TELEGRAM_USER_IDS=123456789
   ```
4. Restart server agar bot mulai polling secara otomatis.
5. Kirim `/start` ke bot Anda di Telegram.

## Cara Menjalankan Aplikasi

### Mode Normal
```powershell
.\venv\Scripts\python.exe run.py
```

### Mode Auto-Restart (Direkomendasikan)
```powershell
.\start_server.ps1
```

Akses Web Dashboard di: **http://127.0.0.1:8080**

## Pengujian

```powershell
.\venv\Scripts\python.exe -m pytest -v
```
