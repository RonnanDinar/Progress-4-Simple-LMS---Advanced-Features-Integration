# Simple LMS - Progress 1: Docker & Django Foundation

Project ini adalah langkah awal pengembangan aplikasi Learning Management System (LMS) sederhana menggunakan framework Django, dengan infrastruktur yang dijalankan di atas Docker.

## 🎯 Status Progress
- [x] Dockerization (Dockerfile & docker-compose.yml)
- [x] Service Web (Django), Database (PostgreSQL), dan Cache (Redis)
- [x] Konfigurasi Database PostgreSQL
- [x] Struktur Project sesuai Best Practice (Folder `config/`)

---

## 🛠️ Cara Menjalankan Project

Ikuti langkah-langkah berikut untuk menjalankan environment development:

1. **Clone Repository**
   ```bash
   git clone <url-repository-kamu>
   cd simple-lms

2. Persiapkan Environment Variables

    Salin file .env.example menjadi .env dan sesuaikan konfigurasinya jika diperlukan.

    ```bash
    cp .env.example .env

3. Build dan Jalankan Container

    Gunakan Docker Compose untuk membangun image dan menjalankan semua services:

    ```bash
    docker-compose up -d --build

4. alankan Migrasi Database

    Lakukan migrasi untuk membuat tabel-tabel sistem di PostgreSQL:

    ```bash
    docker-compose exec app python manage.py migrate

5. Akses Aplikasi

    Buka browser dan akses alamat berikut:

    Django App: http://localhost:8000

⚙️ Environment Variables Explanation

    Project ini menggunakan file .env untuk mengelola konfigurasi sensitif. Berikut penjelasannya:

    | Variable | Deskripsi | Contoh Nilai |
    | :--- | :--- | :--- |
    | `DEBUG` | Mengaktifkan mode development (True/False) | `True` |
    | `DATABASE_URL` | Koneksi database PostgreSQL | `postgres://postgres:postgres@database:5432/lms_db` |
    | `REDIS_URL` | Koneksi caching menggunakan Redis | `redis://redis:6379/0` |




📸 Screenshots

![](Screenshot%202026-04-10%20160400.png)

Django Welcome Page

Berikut adalah tampilan halaman selamat datang Django yang menandakan aplikasi berjalan sukses dan terhubung ke database.