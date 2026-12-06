# KasKelas - Aplikasi Manajemen Uang Kas Kelas

## Deskripsi
**KasKelas** adalah aplikasi web berbasis Python yang dirancang untuk memudahkan bendahara kelas dalam mencatat, mengelola, dan memantau arus pemasukan serta pengeluaran uang kas secara transparan, rapi, dan akurat.

## Fitur Utama
* **Autentikasi Pengguna:** Sistem *login* aman menggunakan *session* agar hanya bendahara/admin yang dapat mengelola data keuangan.
* **Catat Transaksi:** Menambahkan data pemasukan (iuran kas) maupun pengeluaran kas dengan keterangan dan nominal yang jelas.
* **Kalkulasi Saldo Otomatis:** Menghitung total pemasukan, total pengeluaran, dan sisa saldo kas secara otomatis dan *real-time*.
* **Riwayat Transaksi:** Menampilkan daftar catatan keuangan yang tersimpan rapi di halaman *dashboard*.
* **Penyimpanan Permanen:** Menyimpan seluruh data transaksi dan akun pengguna menggunakan database SQLite.
* **Validasi Input:** Mencegah penyimpanan data yang kosong atau tidak valid agar data di database tetap bersih.

## Teknologi yang Digunakan
* **Python** (Bahasa pemrograman utama)
* **Flask** (Framework pengembangan aplikasi web)
* **SQLite** (Database lokal untuk penyimpanan data)
* **HTML / CSS** (Antarmuka tampilan halaman web)

## Struktur Proyek
* `main.py` — Program utama aplikasi yang mengatur *routing*, autentikasi, logika perhitungan saldo, dan koneksi database.
* `database.db` — File database SQLite tempat penyimpanan data pengguna dan transaksi kas.
* `templates/` — Berisi file tampilan halaman web (`login.html`, `dashboard.html`, dan halaman form transaksi).
* `static/` — Berisi file pendukung tampilan seperti stylesheet CSS.

## Cara Menjalankan
1. Pastikan **Python** sudah terpasang di komputer Anda.
2. Pasang *library* Flask yang diperlukan melalui terminal dengan perintah:
   ```bash
   pip install flask
