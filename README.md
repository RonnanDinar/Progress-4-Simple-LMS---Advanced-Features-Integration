📄 Laporan Progress 3: Implementasi REST API & Keamanan


1. Kelengkapan API Endpoints (30%)

    Aplikasi telah mengimplementasikan seluruh endpoint utama yang diminta menggunakan Django Ninja:

    Auth: Register, Login (Token Pair), Refresh Token, dan Get Me.

    Courses: List Courses (Public) dan Create Course (Protected).

    Token: Endpoint manajemen JWT otomatis dari ninja-jwt.



2. JWT Authentication Working (20%)

    Sistem keamanan menggunakan standar JWT (JSON Web Token).

    Login: User mengirim kredensial ke /api/token/pair dan mendapatkan access serta refresh token.

    Otorisasi: Setiap request ke endpoint terproteksi wajib menyertakan Header:
    Authorization: Bearer <token_access>.



3. RBAC Implementation (15%)

    Role-Based Access Control diimplementasikan untuk membedakan hak akses antar user:

    Logic: Pengecekan dilakukan pada fungsi di api.py dengan memvalidasi atribut role pada objek user yang  terautentikasi.

    Contoh: Hanya user dengan role: "instructor" yang dapat mengeksekusi fungsi create_course. Jika student mencoba akses, sistem mengembalikan status 403 Forbidden.



4. Schema Validation (15%)

    Validasi data menggunakan Pydantic Schemas di file courses/schemas.py.

    Menjamin tipe data yang masuk (Input) dan keluar (Output) sesuai standar.

    Mencegah SQL Injection dan data kotor masuk ke database melalui validasi tipe data otomatis (string, integer, email, dll).



5. API Documentation - Swagger (10%)

    Dokumentasi interaktif dapat diakses secara real-time saat server berjalan:

    URL: http://localhost:8000/api/docs

    Fitur: Uji coba endpoint langsung, melihat skema data, dan simulasi autentikasi (tombol Authorize).



6. Postman Collection (10%)

    Telah dibuat koleksi request untuk mempermudah pengujian manual di luar browser.

    File: [postman](<Simple LMS - Ronnan.postman_collection.json>)



📸 Screenshots :

Swagger UI Utama: 
![swegger](Screenshot%202026-04-11%20163736.png)

Auth Me Success: 
![auth me](Screenshot%202026-04-11%20163956.png)

Schemas Section: 
![schemas](Screenshot%202026-04-11%20163813.png)

Postman Activity:
![alt text](<Screenshot%202026-04-11%20170551.png>) 

![alt text](<Screenshot%202026-04-11%20170544.png>) 

![alt text](<Screenshot%202026-04-11%20170558.png>)
