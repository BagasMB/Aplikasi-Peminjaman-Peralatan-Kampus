"""menu.py - DEVELOPER 4
Class Menu: antarmuka console yang menghubungkan pilihan pengguna
dengan method di ManajemenPeminjaman (manajemen_data.py).

Pembagian tugas:
  - menu.py     : tampilan, membaca input, validasi input (format), memanggil manajer
  - manajemen_data.py : aturan bisnis (stok cukup, alat tidak boleh dihapus saat dipinjam)
"""


class Menu:
    def __init__(self, manajer):
        self.manajer = manajer

    # ---------- helper input ----------
    @staticmethod
    def _input_teks(label):
        """Minta teks, ulangi sampai tidak kosong."""
        while True:
            nilai = input(f"{label}: ").strip()
            if nilai:
                return nilai
            print("  [!] Input tidak boleh kosong.")

    @staticmethod
    def _input_angka(label, minimum=0):
        """Minta bilangan bulat >= minimum, ulangi sampai valid."""
        while True:
            teks = input(f"{label}: ").strip()
            try:
                nilai = int(teks)
            except ValueError:
                print("  [!] Harus berupa angka bulat.")
                continue
            if nilai < minimum:
                print(f"  [!] Nilai minimal {minimum}.")
                continue
            return nilai

    @staticmethod
    def _input_angka_opsional(label):
        """Enter kosong = tidak diubah (None). Selain itu harus angka >= 0."""
        while True:
            teks = input(f"{label} (Enter = tidak diubah): ").strip()
            if not teks:
                return None
            try:
                nilai = int(teks)
            except ValueError:
                print("  [!] Harus berupa angka bulat.")
                continue
            if nilai < 0:
                print("  [!] Nilai tidak boleh negatif.")
                continue
            return nilai

    @staticmethod
    def _judul(teks):
        print("\n" + "=" * 44)
        print(f" {teks}")
        print("=" * 44)

    # ---------- tampilan ----------
    def tampilkan_menu(self):
        self._judul("PEMINJAMAN PERALATAN KAMPUS")
        print(" 1. Tambah Peralatan")
        print(" 2. Tampilkan Daftar Peralatan")
        print(" 3. Cari Peralatan")
        print(" 4. Ubah Data Peralatan")
        print(" 5. Catat Peminjaman")
        print(" 6. Catat Pengembalian")
        print(" 7. Hapus Peralatan")
        print(" 8. Lihat Riwayat Peminjaman")
        print(" 0. Keluar")

    def _cetak_alat(self, daftar):
        if not daftar:
            print("  (Tidak ada data peralatan.)")
            return
        print(f"{'KODE':<8}{'NAMA':<20}{'TERSEDIA':<10}KONDISI")
        print("-" * 46)
        for alat in daftar:
            print(alat)

    # ---------- aksi menu ----------
    def menu_tambah(self):
        self._judul("TAMBAH PERALATAN")
        kode = self._input_teks("Kode alat").upper()
        nama = self._input_teks("Nama alat")
        jumlah = self._input_angka("Jumlah tersedia", minimum=1)
        kondisi = self._input_teks("Kondisi (mis. Baik/Rusak Ringan)")
        self.manajer.tambah_peralatan(kode, nama, jumlah, kondisi)
        print("  Peralatan berhasil ditambahkan.")

    def menu_tampilkan(self):
        self._judul("DAFTAR PERALATAN")
        self._cetak_alat(self.manajer.daftar_peralatan())

    def menu_cari(self):
        self._judul("CARI PERALATAN")
        kata = self._input_teks("Kode atau nama alat")
        hasil = self.manajer.cari_peralatan(kata)
        if hasil:
            self._cetak_alat(hasil)
        else:
            print(f"  Peralatan '{kata}' tidak ditemukan.")

    def menu_ubah(self):
        self._judul("UBAH DATA PERALATAN")
        kode = self._input_teks("Kode alat yang diubah").upper()
        if not self.manajer.cari_peralatan(kode):
            raise ValueError(f"Alat dengan kode '{kode}' tidak ditemukan.")
        nama = input("Nama baru (Enter = tidak diubah): ").strip() or None
        jumlah = self._input_angka_opsional("Jumlah tersedia baru")
        kondisi = input("Kondisi baru (Enter = tidak diubah): ").strip() or None
        self.manajer.ubah_peralatan(kode, nama, jumlah, kondisi)
        print("  Data peralatan berhasil diubah.")

    def menu_pinjam(self):
        self._judul("CATAT PEMINJAMAN")
        id_pinjam = self._input_teks("ID peminjam (NIM)")
        nama = self._input_teks("Nama peminjam")
        kode = self._input_teks("Kode alat").upper()
        jumlah = self._input_angka("Jumlah dipinjam", minimum=1)
        self.manajer.catat_peminjaman(id_pinjam, nama, kode, jumlah)
        print("  Peminjaman berhasil dicatat.")

    def menu_kembali(self):
        self._judul("CATAT PENGEMBALIAN")
        id_pinjam = self._input_teks("ID peminjam (NIM)")
        kode = self._input_teks("Kode alat").upper()
        self.manajer.catat_pengembalian(id_pinjam, kode)
        print("  Pengembalian berhasil dicatat, stok diperbarui.")

    def menu_hapus(self):
        self._judul("HAPUS PERALATAN")
        kode = self._input_teks("Kode alat yang dihapus").upper()
        yakin = input(f"Yakin hapus '{kode}'? (y/n): ").strip().lower()
        if yakin != "y":
            print("  Penghapusan dibatalkan.")
            return
        self.manajer.hapus_peralatan(kode)
        print("  Peralatan berhasil dihapus.")

    def menu_riwayat(self):
        self._judul("RIWAYAT PEMINJAMAN")
        data = self.manajer.daftar_peminjaman()
        if not data:
            print("  (Belum ada peminjaman.)")
            return
        print(f"{'ID':<10}{'NAMA':<16}{'KODE':<8}{'JUMLAH':<8}STATUS")
        print("-" * 52)
        for p in data:
            print(p)

    # ---------- loop utama ----------
    def jalankan(self):
        aksi = {
            "1": self.menu_tambah,
            "2": self.menu_tampilkan,
            "3": self.menu_cari,
            "4": self.menu_ubah,
            "5": self.menu_pinjam,
            "6": self.menu_kembali,
            "7": self.menu_hapus,
            "8": self.menu_riwayat,
        }
        while True:
            self.tampilkan_menu()
            pilihan = input("Pilih menu: ").strip()
            if pilihan == "0":
                print("Terima kasih. Program selesai.")
                break
            fungsi = aksi.get(pilihan)
            if fungsi is None:
                print("  [!] Pilihan tidak valid, coba lagi.")
                continue
            try:
                fungsi()
            except ValueError as err:       # error aturan bisnis dari manajer
                print(f"  [GAGAL] {err}")
            except (KeyboardInterrupt, EOFError):
                print("\n  Dibatalkan.")
