# Panduan Deploy Cloud FinTrack (24 Jam Online)

Folder proyek ini sudah siap untuk dipublikasikan ke **Render**, **Railway**, atau **VPS Docker**.

## 1. Environment Variables Wajib di Cloud
Saat deploy di Render / Railway, masukkan environment variables berikut (jangan upload file `.env` ke repo publik):
- `SECRET_KEY`: string acak panjang (di Render otomatis dibuat dari `render.yaml`)
- `TIMEZONE`: `Asia/Jakarta`
- `TELEGRAM_BOT_TOKEN`: token bot dari `@BotFather`
- `ALLOWED_TELEGRAM_USERNAMES`: `rzaaaazaar`
- `GEMINI_API_KEY`: *(opsional)* API key Gemini jika ingin AI Update Harga memakai Gemini

## 2. Deploy via Render.com (Gratis)
1. Upload folder `personal-finance-tracker` ke GitHub repository pribadi Anda.
2. Buka https://render.com → **New +** → **Blueprint** (atau **Web Service**).
3. Hubungkan repository GitHub Anda (`render.yaml` akan terdeteksi otomatis).
4. Isi `TELEGRAM_BOT_TOKEN` pada halaman Environment Variables, lalu klik **Apply / Deploy**.
5. Setelah selesai, akses aplikasi di: `https://<nama-service>.onrender.com/finance-keuangan-harian`.

*(Catatan: Untuk penyimpanan permanen SQLite di cloud, disarankan memakai Persistent Disk pada path `/app/data` atau menghubungkan `DATABASE_URL` ke PostgreSQL).*

## 3. Deploy via Railway.app
1. Upload proyek ke GitHub (atau gunakan Railway CLI).
2. Di Railway: **New Project** → **Deploy from GitHub repo**.
3. `Dockerfile` & `Procfile` akan terdeteksi otomatis.
4. Tambahkan Environment Variables di tab **Variables**, lalu generate public domain di **Settings → Networking**.
