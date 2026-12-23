# FlaskSQLite_154

Aplikasi web CRUD **Daftar Buku** dengan Python Flask dan database SQLite.

## Identitas

- Nama: COANNA NAUFAL RABBANI
- NIM: 20250140154

## Fitur

- Menampilkan daftar buku dalam bentuk card
- Menambah buku baru (`/add`)
- Mengubah data buku (`/edit/<id>`)
- Menghapus buku (`/delete/<id>`)
- Database SQLite `books.db` dibuat otomatis oleh `init_db()` saat aplikasi pertama kali dijalankan

## Menjalankan

```bash
pip install -r requirements.txt
python app.py
```

Buka http://127.0.0.1:6001/

## Struktur

- `app.py` — aplikasi Flask (koneksi SQLite, route CRUD)
- `templates/index.html` — daftar buku (card + tombol aksi)
- `templates/add.html` — form tambah buku
- `templates/edit.html` — form edit buku
- `static/style.css` — tampilan aplikasi
- `screenshots/` — bukti eksekusi
- `FlaskSQLite_Naufal_154.pdf` — laporan tugas
