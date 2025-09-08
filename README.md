# Cloned Website

Website ini telah dikloning menggunakan python3-clonner.

## Cara Menjalankan

### Metode 1: Menggunakan NPM (Disarankan)

Pastikan Anda telah menginstal Node.js dan npm.

Untuk menjalankan situs dengan API server (full functionality):
```bash
npm install
npm start
```

Ini akan menjalankan dua server:
- API server di http://localhost:8001
- Web server di http://localhost:8000

Admin panel dapat diakses di: http://localhost:8000/admin/

### Metode 2: Menggunakan Python saja

Untuk menjalankan hanya web server (tanpa API):
```bash
python -m http.server 8000
```

Akses situs di: http://localhost:8000

Untuk menjalankan API server (untuk CRUD functionality):
```bash
cd admin
python api.py
```

## Struktur Direktori

- `/` - File utama website
- `/admin/` - Admin panel dan database
- `/assets/` - CSS, JS, gambar, dan aset lainnya
