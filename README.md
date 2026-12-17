# 📦 Aplikasi Peminjaman Peralatan Kampus

Aplikasi berbasis **Command Line Interface (CLI)** yang dibangun menggunakan bahasa pemrograman **Python** dengan paradigma **Object-Oriented Programming (OOP)**. Proyek ini disusun untuk memenuhi Ujian Akhir Semester (UAS) Mata Kuliah Pemrograman Terstruktur dengan menerapkan alur pengembangan perangkat lunak kolaboratif menggunakan Git dan GitHub.

---

## 📋 Deskripsi & Tujuan Aplikasi

Unit Sarana dan Prasarana (Sarpras) kampus menyediakan berbagai peralatan seperti proyektor, kabel HDMI, kamera, dan speaker yang dapat dipinjam oleh mahasiswa. Pencatatan yang tidak tertata rentan menyebabkan peminjaman melebihi stok dan sulitnya penelusuran riwayat peminjam.

**Tujuan aplikasi ini adalah:**
- Menyediakan aplikasi console untuk mengelola data inventaris dan peminjaman peralatan kampus secara terstruktur.
- Menerapkan konsep OOP (*Class*, *Object*, *Attribute*, *Method*) serta penyimpanan data berbasis `dictionary` Python.
- Melatih kerja kolaboratif tim melalui *branch*, *commit*, *Pull Request*, *code review*, dan *merge* di GitHub.

---

## ✨ Fitur Utama

1. **Tambah Peralatan**: Memasukkan kode alat, nama alat, jumlah tersedia, dan kondisi alat dengan validasi kode unik.
2. **Tampilkan Daftar Peralatan**: Menampilkan seluruh inventaris peralatan beserta stok dan kondisinya dalam format tabel terminal.
3. **Cari Peralatan**: Mencari peralatan secara cepat berdasarkan kata kunci kode alat maupun nama alat.
4. **Ubah Data Peralatan**: Memperbarui nama, jumlah stok tersedia, atau kondisi peralatan.
5. **Catat Peminjaman**: Mencatat transaksi peminjaman oleh mahasiswa (NIM/ID peminjam, nama peminjam, kode alat, dan jumlah) sekaligus mengurangi stok tersedia.
6. **Catat Pengembalian**: Memproses pengembalian alat berdasarkan NIM peminjam dan kode alat, serta otomatis menambah kembali stok tersedia.
7. **Hapus Peralatan**: Menghapus data peralatan dengan proteksi otomatis apabila alat masih berstatus `Dipinjam`.
8. **Lihat Riwayat Peminjaman**: Menampilkan seluruh catatan transaksi peminjaman beserta statusnya (`Dipinjam` / `Dikembalikan`).

---

## 🗂️ Struktur File & Arsitektur OOP

Kode program dipisahkan ke dalam empat modul agar tanggung jawab setiap *class* terisolasi dengan baik:

```text
Aplikasi-Peminjaman-Peralatan-Kampus/
├── main.py               # Entry point utama aplikasi
├── model.py              # Definisi class Peralatan dan Peminjaman
├── management_data.py    # Logika bisnis & manajemen data inventaris/transaksi
├── menu.py               # Antarmuka CLI & validasi input pengguna
└── README.md             # Dokumentasi proyek
```

### Rancangan Class

| Modul | Nama Class | Attribute Utama | Fungsi / Method |
| :--- | :--- | :--- | :--- |
| `model.py` | `Peralatan` | `kode_alat`, `nama_alat`, `jumlah_tersedia`, `kondisi` | `kurangi_stok()`, `tambah_stok()`, `__str__()` |
| `model.py` | `Peminjaman` | `id_peminjaman`, `id_peminjam`, `nama_peminjam`, `kode_alat`, `nama_alat`, `jumlah`, `status` | `tandai_dikembalikan()`, `__str__()` |
| `management_data.py` | `ManajemenPeminjaman` | `data_peralatan` (`dict`), `data_peminjaman` (`dict`), `_nomor_urut_pinjam` | `tambah_peralatan()`, `daftar_peralatan()`, `cari_peralatan()`, `ubah_peralatan()`, `hapus_peralatan()`, `catat_peminjaman()`, `catat_pengembalian()`, `daftar_peminjaman()` |
| `menu.py` | `Menu` | `manajer` | `jalankan()`, `tampilkan_menu()`, `menu_tambah()`, `menu_tampilkan()`, `menu_cari()`, `menu_ubah()`, `menu_pinjam()`, `menu_pengembalian()`, `menu_hapus()`, `menu_riwayat()` |

---

## 🚀 Cara Instalasi & Menjalankan Aplikasi

### Prasyarat
- **Python 3.10** atau versi yang lebih baru telah terpasang di komputer.
- **Git** untuk melakukan *clone repository*.

### Langkah Menjalankan

1. **Clone repository** ini ke komputer lokal:
   ```bash
   git clone https://github.com/username/Aplikasi-Peminjaman-Peralatan-Kampus.git
   ```

2. **Masuk ke direktori proyek**:
   ```bash
   cd Aplikasi-Peminjaman-Peralatan-Kampus
   ```

3. **Jalankan program utama**:
   ```bash
   python main.py
   ```
   *(Catatan: Pada beberapa sistem Linux/macOS, gunakan perintah `python3 main.py`)*

---

## 👥 Anggota Kelompok 3 & Pembagian Tugas

| No | Nama Anggota | NIM | Peran | Branch Git | File Tanggung Jawab |
| :---: | :--- | :---: | :--- | :--- | :--- |
| 1 | Bagas Mahardika Budiharto | 21106232610022 | Developer 1 / Leader | `main` | `main.py`, `README.md`, integrasi & review PR |
| 2 | Najwa Yusril Labiibah | 21106232610059 | Developer 2 | `Developer-2` | `model.py` (class `Peralatan` & `Peminjaman`) |
| 3 | Wahyu Surya Raharjo | 21106232610085 | Developer 3 | `Developer-3` | `management_data.py` (class `ManajemenPeminjaman`) |
| 4 | Alexandre Marvel Christiano | 21106232610009 | Developer 4 | `Developer-4` | `menu.py` (class `Menu` & validasi input) |

---

## 🔀 Alur Kolaborasi Git & GitHub

Pengembangan dilakukan secara kolaboratif dengan menerapkan alur kerja Git berikut:
- **Branching**: Setiap developer mengembangkan fitur pada *branch* masing-masing agar *branch* `main` tetap stabil.
- **Pull Request & Code Review**: Perubahan diajukan melalui *Pull Request* dan diperiksa kesesuaian nama *class*, *method*, serta fungsionalitasnya oleh Leader sebelum di-*merge*.
- **Simulasi Merge Conflict**: Dilakukan pada *branch* latihan (`latihan/konflik-a` dan `latihan/konflik-b`) dengan mengubah baris yang sama secara berbeda, lalu diselesaikan secara manual dan di-*commit* kembali.
- **Simulasi Rollback / Restore**: Pembatalan perubahan yang belum di-*commit* didemonstrasikan menggunakan `git restore <nama_file>`, serta pemulihan dari *commit* sebelumnya menggunakan `git restore --source=<hash-commit> <nama_file>`.

---

## 🧪 Ringkasan Skenario Pengujian

Aplikasi telah diuji menggunakan data contoh (*dummy*) pada skenario normal maupun penanganan kondisi tidak valid:

| No | Skenario Pengujian | Hasil yang Diharapkan | Status |
| :---: | :--- | :--- | :---: |
| 1 | Tambah alat baru `ALT005` | Data alat baru tersimpan di *dictionary* | ✅ Sesuai |
| 2 | Tambah kode duplikat `ALT001` | Ditolak dengan pesan `[GAGAL] kode sudah tersedia` | ✅ Sesuai |
| 3 | Cari kata kunci `"kamera"` | Menampilkan `Kamera DSLR Canon EOS (ALT003)` | ✅ Sesuai |
| 4 | Cari kata kunci `"drone"` | Menampilkan pesan peralatan tidak ditemukan | ✅ Sesuai |
| 5 | Ubah stok `ALT002` menjadi `10` (nama & kondisi di-Enter) | Stok `ALT002` berubah menjadi `10`, nama & kondisi tetap | ✅ Sesuai |
| 6 | Pinjam `ALT003` sebanyak `2` unit | Peminjaman tercatat (`PJM002`), sisa stok `ALT003` menjadi `1` | ✅ Sesuai |
| 7 | Pinjam `ALT003` sebanyak `5` unit (melebihi stok) | Ditolak dengan pesan `[GAGAL] stok tidak mencukupi` | ✅ Sesuai |
| 8 | Hapus `ALT001` yang masih dipinjam | Ditolak dengan pesan `[GAGAL] alat sedang dipinjam` | ✅ Sesuai |
| 9 | Catat pengembalian NIM `230101001` untuk `ALT001` | Status `PJM001` menjadi `Dikembalikan`, stok `ALT001` kembali `5` | ✅ Sesuai |
| 10 | Hapus `ALT004` yang tidak sedang dipinjam | Data `ALT004` berhasil dihapus dari daftar | ✅ Sesuai |

> **Catatan**: Seluruh data mahasiswa dan peralatan di dalam aplikasi ini merupakan data contoh (*dummy*) untuk keperluan simulasi akademik.