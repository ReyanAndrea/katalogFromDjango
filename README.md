# TechKatalog — Website Katalog Sederhana Django

## Identitas

- **Nama:** REYAN ANDREA
- **NIM:** 2208107010014
- **Mata Kuliah:** Proyek Perangkat Lunak
- **Praktikum:** Week 8 — Hello Django

---

## Deskripsi Program

TechKatalog adalah website katalog produk teknologi sederhana yang dibangun menggunakan framework **Django**. Website ini menampilkan daftar produk elektronik dan aksesori komputer beserta detail spesifikasinya, serta menyediakan halaman kontak.

**Data produk bersifat hardcoded** (tidak menggunakan database) — disimpan langsung dalam `views.py`.

---

## Halaman yang Tersedia

| URL             | Halaman       | Keterangan                                 |
| --------------- | ------------- | ------------------------------------------ |
| `/`             | Homepage      | Selamat datang, produk unggulan, statistik |
| `/produk/`      | Daftar Produk | Grid semua produk (5 produk)               |
| `/produk/<id>/` | Detail Produk | Info lengkap 1 produk berdasarkan ID       |
| `/kontak/`      | Kontak        | Info kontak, jam operasional, FAQ          |

---

## Cara Menjalankan

### 1. Clone Repository Ini

```bash
git clone https://github.com/ReyanAndrea/katalogFromDjango.git
```

### 2. Install Django

```bash
pip install django
```

### 3. Masuk ke folder project

```bash
cd katalogFromDjango
```

### 4. Jalankan server

```bash
python manage.py runserver
```

### 5. Buka browser

```
http://127.0.0.1:8000/
```

---

## Struktur Folder

```
katalogFromDjango/
├── manage.py
├── README.md
├── katalog_django/         ← konfigurasi project
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── katalog/                ← aplikasi utama
    ├── views.py            ← logika + data produk
    ├── urls.py             ← routing URL
    └── templates/
        └── katalog/
            ├── base.html
            ├── homepage.html
            ├── daftar_produk.html
            ├── detail_produk.html
            └── kontak.html
```

---

## Teknologi yang Digunakan

- **Python 3.x**
- **Django 4.x / 5.x**
- **HTML5 + CSS3** (tanpa framework CSS eksternal)
- **Google Fonts** (Syne + DM Sans)
