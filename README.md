# Todo List REST API

REST API untuk mengelola daftar tugas (Todo List) yang dibangun menggunakan Python dan FastAPI. Project ini menyediakan sistem registrasi pengguna, login menggunakan JWT, serta pengelolaan tugas dengan autentikasi dan otorisasi pengguna.

## Fitur Utama

- Register pengguna.
- Login pengguna.
- Autentikasi menggunakan JSON Web Token (JWT).
- Create Todo (membuat tugas).
- Read Todo (melihat daftar dan detail tugas).
- Update Todo (memperbarui tugas).
- Delete Todo (menghapus tugas).
- Pagination untuk membatasi jumlah data.
- Filtering berdasarkan status penyelesaian tugas.
- Validasi input.
- Pembatasan akses berdasarkan kepemilikan tugas.

## Teknologi yang Digunakan

- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite
- PyJWT
- Uvicorn
- Pydantic

## Struktur Project

todo-list-api/
├── routers/
│ ├── **init**.py
│ ├── auth.py
│ └── todos.py
├── .gitignore
├── README.md
├── database.py
├── dependencies.py
├── main.py
├── models.py
├── schemas.py
├── security.py
└── requirements.txt

## Instalasi dan Menjalankan Project

### 1. Clone Repository

```bash
git clone URL_REPOSITORY_KAMU
cd todo-list-api
```

### 2. Membuat Virtual Environment

```bash
python -m venv .venv
```

### 3. Mengaktifkan Virtual Environment

Untuk Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalasi Dependency

pip install -r requirements.txt

### 5. Konfigurasi Environment

Buat file `.env` dan isi konfigurasi sesuai kebutuhan aplikasi, termasuk SECRET_KEY dan konfigurasi JWT.

Jangan membagikan SECRET_KEY kepada orang lain.

### 6. Menjalankan Server

```bash
python -m uvicorn main:app --reload
```

Server berjalan pada:

```text
http://127.0.0.1:8000
```

## Dokumentasi API

Dokumentasi interaktif tersedia melalui Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Daftar Endpoint

### Authentication

| Method | Endpoint  | Fungsi              |
| ------ | --------- | ------------------- |
| POST   | /register | Registrasi pengguna |
| POST   | /login    | Login pengguna      |

### Todo

| Method | Endpoint         | Fungsi               |
| ------ | ---------------- | -------------------- |
| POST   | /todos/          | Membuat tugas        |
| GET    | /todos/          | Melihat daftar tugas |
| GET    | /todos/{todo_id} | Melihat detail tugas |
| PUT    | /todos/{todo_id} | Memperbarui tugas    |
| DELETE | /todos/{todo_id} | Menghapus tugas      |

## Pagination dan Filtering

Endpoint GET `/todos/` mendukung parameter:

- `page`: Nomor halaman.
- `limit`: Jumlah maksimal data per halaman, antara 1 sampai 100.
- `is_completed`: Filter status tugas (`true` atau `false`).

Contoh penggunaan:

```text
/todos/?page=1&limit=10&is_completed=false
```

## Keamanan

- Password disimpan dalam bentuk hash.
- Autentikasi menggunakan JWT.
- Endpoint Todo memerlukan token autentikasi.
- Pengguna hanya dapat mengakses tugas miliknya sendiri.
- File `.env` dikecualikan dari Git melalui `.gitignore`.

## Pengujian

Pengujian dilakukan melalui Swagger UI, meliputi:

- Register dan Login.
- Pengujian CRUD Todo.
- Pagination dan Filtering.
- Validasi parameter.
- Pengujian akses tanpa token.
- Pengujian akses lintas pengguna.
- Pengujian Update dan Delete lintas pengguna.

## Status Project

Fitur utama Todo List REST API telah selesai diimplementasikan dan diuji melalui Swagger UI.
