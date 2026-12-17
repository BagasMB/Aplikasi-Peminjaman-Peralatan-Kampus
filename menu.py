from model import Peralatan

class Menu:
    def __init__(self, manajer):
        self.manajer = manajer

    @staticmethod
    def _input_teks(label):
        # mengecek input tidak boleh kosong.
        while True:
            nilai = input(f"{label}: ").strip()
            if nilai:
                return nilai
            print("[!] Input tidak boleh kosong.")

    @staticmethod
    def _input_angka(label, minimum=0):
        # mengecek angka yang di inputkan harus bilangan bulat.
        while True:
            teks = input(f"{label}: ").strip()
            try:
                nilai = int(teks)
            except ValueError:
                print("[!] Harus berupa angka bulat.")
                continue
            if nilai < minimum:
                print(f"[!] Nilai minimal {minimum}.")
                continue
            return nilai

    @staticmethod
    def _input_angka_opsional(label):
        #Enter kosong = tidak diubah (None). Selain itu harus angka >= 0.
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
        # format looping sama dengan untuk judul
        print("\n" + "=" * 44)
        print(f" {teks}")
        print("=" * 44)

    def tampilkan_menu(self):
        self._judul("PEMINJAMAN PERALATAN KAMPUS")
        print(" 1. Tambah Peralatan")
        print(" 2. Tampilkan Daftar Peralatan")
        print(" 3. Cari Peralatan")
        print(" 4. Ubah Data Peralatan")
        print(" 5. Tambah Catat Peminjaman")
        print(" 6. Tambah Catat Pengembalian")
        print(" 7. Hapus Peralatan")
        print(" 8. Lihat Riwayat Peminjaman")
        print(" 0. Keluar")

    def _cetak_tabel_peralatan(self, daftar: list[Peralatan]):
        if not daftar:
            print("Belum ada data peralatan yang tersedia.")
            return

        header = (
            f"{'KODE':<10} | {'NAMA PERALATAN':<30} | {'TERSEDIA':<10} | {'KONDISI':<14}"
        )
        garis = "-" * len(header)
        print(garis)
        print(header)
        print(garis)
        for alat in daftar:
            print(
                f"{alat.kode_alat:<10} | {alat.nama_alat:<30} | "
                f"{alat.jumlah_tersedia:<10} | {alat.kondisi:<14}"
            )
        print(garis)

    def menu_tambah(self):
        self._judul("TAMBAH PERALATAN")
        kode = self._input_teks("Kode alat").upper()
        nama = self._input_teks("Nama alat")
        jumlah = self._input_angka("Jumlah tersedia", minimum=1)
        kondisi = self._input_teks("Kondisi (mis. Baik/Rusak Ringan)")
        self.manajer.tambah_peralatan(kode, nama, jumlah, kondisi)
        print("Peralatan berhasil ditambahkan.")
        self._cetak_tabel_peralatan(self.manajer.daftar_peralatan())

    def menu_tampilkan(self):
        self._judul("DAFTAR PERALATAN")
        self._cetak_tabel_peralatan(self.manajer.daftar_peralatan())

    def menu_cari(self):
        self._judul("CARI PERALATAN")
        kata = self._input_teks("Kode atau nama alat")
        hasil = self.manajer.cari_peralatan(kata)
        if hasil:
            self._cetak_tabel_peralatan(hasil)
        else:
            print(f"Peralatan '{kata}' tidak ditemukan.")

    def menu_ubah(self):
        self._judul("UBAH DATA PERALATAN")
        self._cetak_tabel_peralatan(self.manajer.daftar_peralatan())
        kode = self._input_teks("Kode alat yang diubah").upper()
        nama = input("Nama baru (Enter = tidak diubah): ").strip() or None
        jumlah = self._input_angka_opsional("Jumlah tersedia baru")
        kondisi = input("Kondisi baru (Enter = tidak diubah): ").strip() or None
        self.manajer.ubah_peralatan(kode, nama, jumlah, kondisi)
        print("Data peralatan berhasil diubah.")
        self._cetak_tabel_peralatan(self.manajer.daftar_peralatan())

    def menu_pinjam(self):
        self._judul("TAMBAH CATAT PEMINJAMAN")
        self._cetak_tabel_peralatan(self.manajer.daftar_peralatan())
        id_pinjam = self._input_teks("ID peminjam (NIM)")
        nama = self._input_teks("Nama peminjam")
        kode = self._input_teks("Kode alat").upper()
        jumlah = self._input_angka("Jumlah dipinjam", minimum=1)
        self.manajer.catat_peminjaman(id_pinjam, nama, kode, jumlah)
        print("Peminjaman berhasil dicatat.")
        self._cetak_tabel_peralatan(self.manajer.daftar_peralatan())

    def menu_pengembalian(self):
        self._judul("TAMBAH CATAT PENGEMBALIAN")
        self._cetak_tabel_peralatan(self.manajer.daftar_peralatan())
        id_pinjam = self._input_teks("ID peminjam (NIM)")
        kode = self._input_teks("Kode alat").upper()
        self.manajer.catat_pengembalian(id_pinjam, kode)
        print("Pengembalian berhasil dicatat, stok diperbarui.")    
        self._cetak_tabel_peralatan(self.manajer.daftar_peralatan())

    def menu_hapus(self):
        self._judul("HAPUS PERALATAN")
        self._cetak_tabel_peralatan(self.manajer.daftar_peralatan())
        kode = self._input_teks("Kode alat yang dihapus").upper()
        yakin = input(f"Yakin hapus '{kode}'? (y/n): ").strip().lower()
        if yakin != "y":
            print("Penghapusan dibatalkan.")
            return
        self.manajer.hapus_peralatan(kode)
        print("Peralatan berhasil dihapus.")
        self._cetak_tabel_peralatan(self.manajer.daftar_peralatan())

    def menu_riwayat(self):
        self._judul("RIWAYAT PEMINJAMAN")
        data = self.manajer.daftar_peminjaman()
        if not data:
            print("(Belum ada peminjaman.)")
            return
        header = (
            f"{'ID PINJAM':<9} | {'NIM PEMINJAM':<15} | {'NAMA PEMINJAM':<20} | "
            f"{'KODE':<8} | {'NAMA ALAT':<28} | {'JML':<4} | {'STATUS':<12}"
        )
        garis = "-" * len(header)
        print(garis)
        print(header)
        print(garis)
        for p in data:
            print(
                f"{p.id_peminjaman:<9} | {p.id_peminjam:<15} | {p.nama_peminjam:<20} | "
                f"{p.kode_alat:<8} | {p.nama_alat:<28} | {p.jumlah:<4} | {p.status:<12}"
            )
        print(garis)

    def jalankan(self):
        aksi = {
            "1": self.menu_tambah,
            "2": self.menu_tampilkan,
            "3": self.menu_cari,
            "4": self.menu_ubah,
            "5": self.menu_pinjam,
            "6": self.menu_pengembalian,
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
            except ValueError as err:  # error aturan bisnis dari manajer
                print(f"[GAGAL] {err}")
            except (KeyboardInterrupt, EOFError):
                print("\nDibatalkan.")
