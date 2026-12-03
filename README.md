# Jam Dunia

Aplikasi web Flask untuk melihat waktu saat ini di berbagai zona waktu IANA. Daftar zona waktu berasal dari Python `zoneinfo`; jam dan tanggal ditampilkan di browser agar terus diperbarui setiap detik.

## Menjalankan lokal

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
flask --app app run --debug
```

Buka `http://127.0.0.1:5000`.

## Deploy ke Vercel

Impor repository ini di Vercel dan deploy. Vercel akan mendeteksi aplikasi Flask pada `app.py` dan memasang dependensi dari `requirements.txt`.
