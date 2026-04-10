# Simple LMS - Progress 2: Database Design & ORM Implementation

Repository ini berisi pengerjaan Progress 2 untuk mata kuliah Pengembangan Sistem Siber (PSS). Fokus utama pada tahap ini adalah perancangan skema database menggunakan Django ORM, konfigurasi admin, dan implementasi optimasi query.

## 🎯 Target Capaian

### 1. Data Models & Relasi
Telah diimplementasikan model-model berikut dengan relasi yang tepat:
- **User**: Custom User Model menggunakan `AbstractUser` dengan field `role` (Admin, Instructor, Student).
- **Category**: Menggunakan relasi *self-referencing* untuk mendukung hirarki kategori (Parent-Child).
- **Course**: Terhubung dengan `Instructor` (User) dan `Category`.
- **Lesson**: Implementasi ordering materi menggunakan field `order`.
- **Enrollment**: Relasi Many-to-Many antara Student dan Course dengan `unique_together` constraint.
- **Progress**: Tracking status penyelesaian lesson oleh student.

### 2. Model Managers (Custom QuerySet)
Untuk memenuhi kriteria optimasi, telah dibuat custom manager:
- `Course.objects.for_listing()`: Menggunakan `select_related` untuk optimasi list view.
- `Enrollment.objects.for_student_dashboard()`: Menggunakan `prefetch_related` untuk efisiensi pengambilan data progress.

### 3. Django Admin Configuration
- **Inlines**: Penambahan `Lesson` dapat dilakukan langsung di halaman edit `Course`.
- **Filtering**: Tersedia filter berdasarkan `Category` dan `Instructor`.
- **Search**: Pencarian berdasarkan judul course dan deskripsi.

---

## 📊 Query Optimization Demo (Dokumentasi N+1)

Masalah **N+1 Query** terjadi ketika aplikasi melakukan query berulang ke database untuk mengambil data relasi di dalam loop. Kami menyelesaikan masalah ini menggunakan `select_related` (SQL JOIN).

### Hasil Perbandingan (Berdasarkan `query_test.py`):
| Metode | Jumlah Query | Penjelasan |
| :--- | :--- | :--- |
| **Tanpa Optimasi** | **1 + N** | 1 query untuk list course + N query tambahan untuk setiap instructor. |
| **Optimasi (select_related)** | **1** | Hanya 1 query SQL JOIN untuk mengambil semua data sekaligus. |

---

## 🚀 Cara Menjalankan Project

1. **Clone & Build Container**:
   ```bash
   docker-compose up -d

2. **Migrasi Database**:
    ```bash
    docker-compose exec app python manage.py migrate

3. **Load Data Fixtures (Initial Data)**:
    ```bash
    docker-compose exec app python manage.py loaddata initial_data.json

4. **Menjalankan Test Optimasi**:
    ```bash
    docker-compose exec app python query_test.py


## 📸 Dokumentasi Implementasi


![](Screenshot%202026-04-10%20203914.png)

![](Screenshot%202026-04-10%20185832.png)
![](Screenshot%202026-04-10%20185846.png)


![](Screenshot%202026-04-10%20191631.png)
![](Screenshot%202026-04-10%20191744.png)

![](Screenshot%202026-04-10%20191545.png)

![](Screenshot%202026-04-10%20203637.png)
![](Screenshot%202026-04-10%20203648.png)
![](Screenshot%202026-04-10%20203656.png)



