# Progress 4: Simple LMS - Advanced Features & Integration

Repositori ini berisi pembaruan pada sistem **Simple LMS** dengan mengintegrasikan beberapa fitur lanjutan, yaitu:

* **Redis Caching** untuk optimasi performa API
* **MongoDB** untuk penyimpanan *activity logs*
* **Celery + RabbitMQ** untuk menjalankan *asynchronous tasks*
* **Celery Beat** untuk menjalankan task berkala
* **Flower** untuk monitoring task Celery

---

## 1. Architecture Diagram

Berikut adalah topologi arsitektur sistem Simple LMS:

```mermaid
graph TD
    Client[Client / Browser / Postman] -->|HTTP Requests| DjangoAPI[Django Ninja API]
    
    subgraph Django Ecosystem
        DjangoAPI -->|Read/Write Core Data| PostgreSQL[(PostgreSQL)]
        DjangoAPI -->|Rate Limiting & Cache| RedisCache[(Redis)]
        DjangoAPI -->|Save Activity Logs| MongoDB[(MongoDB)]
        DjangoAPI -->|Dispatch Async Tasks| CeleryBroker(RabbitMQ Broker)
    end
    
    subgraph Async Processing
        CeleryBroker -->|Consume Tasks| CeleryWorker[Celery Worker]
        CeleryBeat[Celery Beat Scheduler] -->|Periodic Trigger| CeleryBroker
        Flower[Flower UI] -.->|Monitor Queue| CeleryBroker
        CeleryWorker -->|Process: Email, CSV, dll| ExternalAPI[External Services]
    end
```

---

## 2. Caching Strategy Explanation

Sistem ini menggunakan **Redis** untuk meningkatkan performa dan keamanan API. Strategi caching yang diterapkan adalah sebagai berikut:

### a. Endpoint Caching

Endpoint `GET /api/courses` di-cache menggunakan Redis dengan masa aktif selama **15 menit**.

Request pertama akan mengambil data langsung dari **PostgreSQL**, sedangkan request berikutnya dalam rentang waktu 15 menit akan dilayani dari Redis. Hal ini dapat mengurangi beban query ke database.

### b. Cache Invalidation

Untuk mencegah data menjadi kedaluwarsa atau tidak akurat, sistem menerapkan strategi **cache invalidation**.

Ketika Instructor membuat course baru melalui endpoint:

```bash
POST /api/courses
```

maka sistem akan menghapus cache key:

```bash
all_courses_list
```

Dengan begitu, data course yang ditampilkan tetap diperbarui setelah ada perubahan.

### c. Rate Limiting

Redis juga digunakan sebagai backend untuk menyimpan jumlah request pengguna.

Setiap pengguna dibatasi maksimal:

```bash
60 request / menit
```

Jika melebihi batas tersebut, server akan mengembalikan response:

```bash
429 Too Many Requests
```

---

## 3. Integrasi MongoDB Activity Logs

MongoDB digunakan sebagai **NoSQL Document Storage** untuk menyimpan log aktivitas pengguna.

Setiap kali pengguna melakukan aktivitas tertentu, sistem akan menyimpan data log ke collection:

```bash
activity_logs
```

Contoh aktivitas yang dicatat:

* Registrasi pengguna
* Melihat profil
* Membuat course baru
* Melakukan enrollment course

Data log yang disimpan meliputi:

* `user_id`
* `username`
* `action`
* `endpoint`
* `timestamp`

Proses penyimpanan log dilakukan melalui file:

```bash
mongo_utils.py
```

---

## 4. Task Flow Documentation Celery & RabbitMQ

Sistem ini menggunakan **Celery** untuk menjalankan proses berat di background, sedangkan **RabbitMQ** digunakan sebagai message broker.

Terdapat 4 asynchronous tasks yang diterapkan:

### a. `send_enrollment_email`

Task ini dijalankan saat student melakukan pendaftaran course.

Trigger endpoint:

```bash
POST /api/courses/{id}/enroll
```

Fungsi task ini adalah mengirim email konfirmasi enrollment di background.

### b. `generate_certificate`

Task ini digunakan untuk membuat file sertifikat PDF ketika student menyelesaikan course.

### c. `export_course_report`

Task ini digunakan untuk mengekspor data laporan course ke dalam format CSV tanpa memblokir request utama.

### d. `update_course_statistics`

Task ini berjalan secara otomatis dan berkala menggunakan **Celery Beat**.

Fungsinya adalah memperbarui statistik jumlah pendaftar pada setiap course.

---

## 5. Alur Kerja Task

Alur kerja asynchronous task pada sistem:

```text
Client Request
    ↓
Django View memanggil .delay()
    ↓
Task masuk ke Queue RabbitMQ
    ↓
Django langsung memberi response ke Client
    ↓
Celery Worker mengambil Task dari RabbitMQ
    ↓
Task dieksekusi di background
```

Dengan alur ini, request utama tidak perlu menunggu proses berat selesai.

---

## 6. Cara Menjalankan Service

Seluruh environment dijalankan menggunakan **Docker Compose**.

Jalankan perintah berikut:

```bash
docker compose up --build -d
```

Setelah container berjalan, lakukan migrasi database:

```bash
docker compose exec app python manage.py migrate
```

Load data awal:

```bash
docker compose exec app python manage.py loaddata initial_data.json
```

Jika menggunakan versi Docker Compose lama, gunakan perintah berikut:

```bash
docker-compose up --build -d
docker-compose exec app python manage.py migrate
docker-compose exec app python manage.py loaddata initial_data.json
```

---

## 7. Monitoring System

Beberapa halaman monitoring yang dapat digunakan:

### Django API Docs Swagger

```bash
http://localhost:8000/api/docs
```

### Celery Monitoring Flower

```bash
http://localhost:5555
```

### RabbitMQ Management UI

```bash
http://localhost:15672
```

---

## 8. Bukti Implementasi Screenshots

### a. Bukti Docker Compose Running

![Docker Status](Screenshot%202026-06-21%20213330.png)

### b. Bukti API Swagger dan Rate Limiting

![Swagger API](Screenshot%202026-06-21%20192454.png)

### c. Bukti Task Worker dan Flower Monitoring

![Flower Dashboard](Screenshot%202026-06-21%20214505.png)

---

## 9. Fitur yang Diimplementasikan

Berikut fitur utama yang sudah diintegrasikan:

| No | Fitur                          | Teknologi         |
| -- | ------------------------------ | ----------------- |
| 1  | Course List Caching            | Redis             |
| 2  | Course Detail Caching          | Redis             |
| 3  | Cache Invalidation             | Redis             |
| 4  | Rate Limiting 60 request/menit | Redis             |
| 5  | Activity Logs                  | MongoDB           |
| 6  | Learning Analytics             | MongoDB           |
| 7  | Asynchronous Email Task        | Celery + RabbitMQ |
| 8  | Generate Certificate           | Celery            |
| 9  | Export Course Report CSV       | Celery            |
| 10 | Scheduled Course Statistics    | Celery Beat       |
| 11 | Task Monitoring                | Flower            |
| 12 | Containerized Service          | Docker Compose    |

---

## 10. Kesimpulan

Pada progress ini, sistem **Simple LMS** telah dikembangkan dengan fitur integrasi lanjutan.

Redis digunakan untuk caching dan rate limiting, MongoDB digunakan untuk menyimpan activity logs, sedangkan Celery dan RabbitMQ digunakan untuk menjalankan proses asynchronous task di background.

Dengan integrasi ini, sistem menjadi lebih optimal, terstruktur, dan siap menangani proses yang lebih kompleks tanpa membebani request utama dari pengguna.
