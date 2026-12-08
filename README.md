# 📦 Sistem Peminjaman Peralatan Kampus

Aplikasi berbasis _Command Line Interface_ (CLI) yang dibangun menggunakan bahasa pemrograman **Python** dengan paradigma **Object-Oriented Programming (OOP)**. Proyek ini disusun untuk memenuhi tugas **Ujian Akhir Semester (UAS)** dengan menerapkan alur pengembangan perangkat lunak kolaboratif menggunakan **Git** dan **GitHub**.

---

## 📋 Deskripsi & Tujuan Aplikasi

Unit Sarana dan Prasarana (Sarpras) kampus sering menghadapi kendala dalam pencatatan sirkulasi peminjaman peralatan seperti proyektor, kabel HDMI, kamera, dan speaker oleh mahasiswa. Pencatatan manual rentan menyebabkan ketidaksesuaian stok maupun kehilangan riwayat transaksi.

**Tujuan aplikasi ini adalah:**

- Menyediakan sistem pencatatan inventaris peralatan kampus yang terstruktur.
- Memantau ketersediaan stok peralatan secara otomatis saat terjadi peminjaman dan pengembalian.
- Mencegah penghapusan data peralatan yang statusnya masih sedang dipinjam.
- Menerapkan konsep OOP (Class, Object, Attribute, Method) dan pengelolaan data berbasis `dictionary` Python.

---

## ✨ Fitur Utama

1. **Tampilkan Daftar Peralatan:** Menampilkan seluruh inventaris alat beserta kode, nama, stok tersedia, dan kondisi dalam format tabel terminal.
2. **Tambah Data Peralatan:** Menambahkan inventaris peralatan baru dengan validasi kode unik dan jumlah stok tidak negatif.
3. **Cari Peralatan:** Pencarian data peralatan secara cepat berdasarkan kata kunci **kode alat** maupun **nama alat**.
4. **Ubah Data Peralatan:** Memperbarui nama alat, jumlah stok tersedia, atau kondisi peralatan.
5. **Hapus Data Peralatan:** Menghapus peralatan dari daftar dengan proteksi otomatis apabila alat masih berstatus _Dipinjam_.
6. **Catat Peminjaman:** Mencatat transaksi peminjaman oleh mahasiswa (NIM/ID, nama, kode alat, jumlah) sekaligus mengurangi stok tersedia.
7. **Catat Pengembalian:** Memproses pengembalian alat berdasarkan ID peminjaman dan otomatis mengembalikan stok ke inventaris.
8. **Riwayat Peminjaman:** Menampilkan seluruh catatan transaksi peminjaman beserta statusnya (`Dipinjam` / `Dikembalikan`).

---

## 🗂️ Struktur File & Arsitektur OOP

Kode program dipisahkan ke dalam beberapa modul agar tanggung jawab setiap _class_ terisolasi dengan baik:

```text
peminjaman-peralatan-kampus/
├── README.md           # Dokumentasi proyek dan panduan penggunaan
├── main.py             # Titik masuk aplikasi (entry point) & inisialisasi data dummy
├── model.py            # Definisi class entitas data (Peralatan & Peminjaman)
├── manajemen_data.py   # Pengelola logika CRUD & transaksi berbasis dictionary
└── menu.py             # Antarmuka pengguna berbasis terminal/console
```

### Rancangan Class

| Modul               | Nama Class            | Tanggung Jawab Utama                                                                                                                      |
| :------------------ | :-------------------- | :---------------------------------------------------------------------------------------------------------------------------------------- |
| `model.py`          | `Peralatan`           | Merepresentasikan objek alat (`kode_alat`, `nama_alat`, `jumlah_tersedia`, `kondisi`) serta method `kurangi_stok()` dan `tambah_stok()`.  |
| `model.py`          | `Peminjaman`          | Merepresentasikan objek transaksi (`id_peminjaman`, `id_peminjam`, `nama_peminjam`, `kode_alat`, `jumlah`, `status`).                     |
| `manajemen_data.py` | `ManajemenPeminjaman` | Menyimpan objek ke dalam `dict` (`daftar_peralatan` & `daftar_peminjaman`) serta menjalankan validasi CRUD, peminjaman, dan pengembalian. |
| `menu.py`           | `MenuAplikasi`        | Menampilkan menu interaktif (0–8), memvalidasi input pengguna agar tidak _crash_, dan merender tabel output.                              |

---

## 🚀 Cara Instalasi & Menjalankan Aplikasi

### Prasyarat

- **Python 3.10** atau versi yang lebih baru telah terpasang di komputer.
- **Git** untuk melakukan _clone_ repository.

### Langkah Menjalankan

1. **Clone repository ini ke komputer lokal:**

```bash
git clone https://github.com/<username-leader>/<nama-repository>.git
```

2. **Masuk ke direktori proyek:**

```bash
cd <nama-repository>
```

3. **Jalankan program utama:**

```bash
python main.py
```

_(Catatan: Pada beberapa sistem Linux/macOS, gunakan perintah `python3 main.py`)_

---

## 👥 Anggota Kelompok 3 & Pembagian Peran

| No  | Nama Anggota               | NIM              | Peran                        | Branch Git                   | File Tanggung Jawab    |
| :-: | :------------------------- | :--------------- | :--------------------------- | :--------------------------- | :--------------------- |
|  1  | _Bagas Mahardika Budiarto_ | _21106232610022_ | Developer 1 / Leader         | `main` & `feature/integrasi` | `main.py`, `README.md` |
|  2  | _Najwa Yusril Labiibah_    | _21106232610059_ | Developer 2 (Model)          | `Developer 2`                | `model.py`             |
|  3  | _[Isi Nama Anggota 3]_     | _[NIM]_          | Developer 3 (Manajemen Data) | `Developer 3`                | `manajemen_data.py`    |
|  4  | _[Isi Nama Anggota 4]_     | _[NIM]_          | Developer 4 (Antarmuka Menu) | `Developer 4`                | `menu.py`              |

---

## 🔀 Alur Kolaborasi Git & GitHub

Pengembangan dilakukan dengan menerapkan praktik kolaborasi Git sebagai berikut:

- **Branching:** Setiap anggota bekerja pada _branch_ masing-masing sebelum digabungkan ke `main`.
- **Pull Request & Code Review:** Setiap fitur diajukan melalui _Pull Request_ dan ditinjau oleh _Leader_ sebelum di-_merge_.
- **Simulasi Merge Conflict:** Dilakukan pada _branch_ latihan dengan mengubah baris yang sama pada file dokumentasi, kemudian diselesaikan secara manual dan di-_commit_ kembali.
- **Simulasi Rollback:** Pembatalan perubahan lokal yang belum di-_commit_ didemonstrasikan menggunakan perintah `git restore <nama_file>`.

---

## 🧪 Ringkasan Skenario Pengujian

Aplikasi telah diuji menggunakan data contoh (_dummy_) dengan skenario kondisi normal maupun penanganan input tidak valid:

|  Kode Uji  | Skenario Pengujian         | Input / Kondisi                                | Hasil yang Diharapkan                                                |   Status    |
| :--------: | :------------------------- | :--------------------------------------------- | :------------------------------------------------------------------- | :---------: |
| **UJI-01** | Tambah peralatan baru      | Kode `ALT005`, Nama `Tripod Kamera`, Stok `4`  | Data tersimpan dan muncul di daftar peralatan                        | ✅ Berhasil |
| **UJI-02** | Tambah peralatan duplikat  | Kode `ALT001` (sudah ada)                      | Sistem menolak dengan pesan kode sudah terdaftar                     | ✅ Berhasil |
| **UJI-03** | Pencarian peralatan        | Kata kunci `"HDMI"` atau `"ALT002"`            | Menampilkan data `Kabel HDMI 10 Meter`                               | ✅ Berhasil |
| **UJI-04** | Peminjaman stok mencukupi  | Pinjam `ALT002` sebanyak `2` unit              | Transaksi tercatat (`PJM002`), stok berkurang dari `12` menjadi `10` | ✅ Berhasil |
| **UJI-05** | Peminjaman melebihi stok   | Pinjam `ALT003` (stok `3`) sebanyak `5` unit   | Sistem menolak dengan pesan stok tidak mencukupi                     | ✅ Berhasil |
| **UJI-06** | Pengembalian peralatan     | Kembalikan ID `PJM001` (`ALT001` x1)           | Status berubah menjadi `Dikembalikan`, stok `ALT001` bertambah `1`   | ✅ Berhasil |
| **UJI-07** | Hapus alat sedang dipinjam | Hapus kode alat dengan status aktif `Dipinjam` | Sistem menolak penghapusan hingga alat dikembalikan                  | ✅ Berhasil |
| **UJI-08** | Validasi input menu/angka  | Memasukkan huruf pada input jumlah/menu        | Sistem menampilkan peringatan tanpa menghentikan program (_crash_)   | ✅ Berhasil |

---

> **Catatan:** Data mahasiswa dan peralatan yang terdapat di dalam program ini merupakan data contoh (_dummy_) untuk keperluan simulasi akademik.
