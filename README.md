# StudioHive

StudioHive adalah aplikasi booking studio musik berbasis web yang dibangun menggunakan Django (Python) dan SQLite.

Aplikasi ini memungkinkan pengguna melakukan reservasi studio musik secara online, sementara admin dapat mengelola studio, slot waktu, dan booking melalui dashboard admin.

---

# Fitur Utama

## Halaman Pengguna (Public)

### Landing Page
- Hero section
- Statistik studio dan booking
- Tampilan responsive

### Daftar Studio
- Menampilkan seluruh studio musik
- Filter berdasarkan genre:
  - Rock
  - Pop
  - Jazz
  - Hip-Hop
  - Electronic

### Detail Studio
- Informasi lengkap studio
- Harga per jam
- Kapasitas studio
- Jadwal slot waktu tersedia
- Foto studio

### Booking Studio
- Form booking online
- Input:
  - Nama
  - Email
  - Nomor HP
  - Catatan tambahan
- Validasi form booking

### Konfirmasi Booking
- Halaman booking berhasil
- Informasi detail reservasi

### Halaman About
- Informasi aplikasi dan layanan

---

# Dashboard Admin

Dashboard admin hanya dapat diakses setelah login.

## Dashboard Statistik
Menampilkan:
- Total studio
- Total slot waktu
- Total booking
- Booking pending

## CRUD Studio
Admin dapat:
- Menambah studio
- Mengedit studio
- Menghapus studio
- Upload foto studio
- Mengatur status aktif studio

## CRUD Slot Waktu
Admin dapat:
- Menambah slot waktu
- Mengedit slot
- Menghapus slot
- Mengatur jadwal studio per hari

## CRUD Booking
Admin dapat:
- Melihat detail booking
- Mengubah status booking
- Menghapus booking

### Filter Status Booking
- Pending
- Confirmed
- Selesai
- Cancelled

---

# Teknologi yang Digunakan

## Backend
- Django 4.x
- Python

## Frontend
- HTML5
- CSS3
- Bootstrap 5
- Font Awesome
- Google Fonts (Inter)

## Database
- SQLite

## Authentication
- Django Built-in Authentication

---

# Arsitektur Aplikasi

StudioHive menggunakan pola arsitektur MVT (Model View Template) dari Django.

Struktur:
- Model → Mengelola data database
- View → Mengatur logika aplikasi
- Template → Menampilkan antarmuka pengguna

---

# Struktur Folder Project

```bash
studiohive/
│
├── studiohive/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── booking/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
│
├── templates/
│   ├── public/
│   ├── admin_panel/
│   └── components/
│
├── static/
│   ├── css/
│   ├── js/
│   └── img/
│
├── media/
│
├── db.sqlite3
├── manage.py
├── .gitignore
└── README.md
```

---

# Cara Menjalankan Project

## 1. Clone Repository

```bash
git clone <repository-url>
cd studiohive
```

---

## 2. Buat Virtual Environment

### Windows
```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / MacOS
```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependency

```bash
pip install django pillow
```

---

## 4. Migrasi Database

```bash
python manage.py migrate
```

---

## 5. Buat Superuser

```bash
python manage.py createsuperuser
```

---

## 6. Jalankan Server

```bash
python manage.py runserver
```

Buka browser:

```bash
http://127.0.0.1:8000
```

```bash
http://127.0.0.1:8000/admin-panel/login/
```
---

# Akun 

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | admin123 |

---

# URL Penting

| URL | Keterangan |
|------|------------|
| `/` | Landing page |
| `/about/` | Halaman about |
| `/studio/<id>/` | Detail studio |
| `/booking/<slot_id>/` | Form booking |
| `/admin-panel/login/` | Login admin |
| `/admin-panel/dashboard/` | Dashboard admin |
| `/admin-panel/studios/` | CRUD Studio |
| `/admin-panel/slots/` | CRUD Slot Waktu |
| `/admin-panel/bookings/` | CRUD Booking |

---

# Keunggulan Aplikasi

- UI responsive
- Sistem booking online
- Dashboard admin lengkap
- CRUD berjalan penuh
- Struktur project rapi
- Mudah dikembangkan
- Menggunakan Django Framework

---

# Developer

Project dibuat untuk memenuhi tugas pengembangan aplikasi web menggunakan framework Django.