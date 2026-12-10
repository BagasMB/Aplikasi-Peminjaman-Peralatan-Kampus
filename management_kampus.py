
from model import Peralatan, Peminjaman


class ManajemenPeminjaman:

    def __init__(self):
        self.data_peralatan = {}
        self.data_peminjaman = {}

    
    def tambah_peralatan(self, peralatan):

        kode = peralatan.kode_alat

        if kode in self.data_peralatan:
            print("Kode alat sudah tersedia!")
            return False

        if peralatan.jumlah_tersedia < 0:
            print("Jumlah tidak boleh negatif!")
            return False

        self.data_peralatan[kode] = peralatan
        print("Peralatan berhasil ditambahkan!")
        return True

    
    def tampilkan_peralatan(self):

        if not self.data_peralatan:
            print("Belum ada data peralatan.")
            return

        print("\n===== DAFTAR PERALATAN =====")

        for alat in self.data_peralatan.values():
            print(alat)

    
    def cari_peralatan(self, keyword):

        keyword = keyword.lower()
        ditemukan = False

        for alat in self.data_peralatan.values():

            if (keyword in alat.kode_alat.lower()
                    or keyword in alat.nama_alat.lower()):

                print(alat)
                ditemukan = True

        if not ditemukan:
            print("Peralatan tidak ditemukan!")

    
    def ubah_peralatan(self, kode, nama_baru,
                       jumlah_baru, kondisi_baru):

        if kode not in self.data_peralatan:
            print("Peralatan tidak ditemukan!")
            return False

        if jumlah_baru < 0:
            print("Jumlah tidak boleh negatif!")
            return False

        alat = self.data_peralatan[kode]

        alat.nama_alat = nama_baru.strip()
        alat.jumlah_tersedia = jumlah_baru
        alat.kondisi = kondisi_baru.strip()

        print("Data peralatan berhasil diubah!")
        return True

    
    def hapus_peralatan(self, kode):

        if kode not in self.data_peralatan:
            print("Peralatan tidak ditemukan!")
            return False

        for pinjam in self.data_peminjaman.values():

            if (pinjam.kode_alat == kode
                    and pinjam.status == "Dipinjam"):

                print("Alat sedang dipinjam, tidak bisa dihapus!")
                return False

        del self.data_peralatan[kode]

        print("Peralatan berhasil dihapus!")
        return True

    
    def pinjam_peralatan(self, peminjaman):

        kode = peminjaman.kode_alat
        id_pinjam = peminjaman.id_peminjaman

        if kode not in self.data_peralatan:
            print("Peralatan tidak ditemukan!")
            return False

        if id_pinjam in self.data_peminjaman:
            print("ID peminjaman sudah digunakan!")
            return False

        if peminjaman.jumlah <= 0:
            print("Jumlah harus lebih dari nol!")
            return False

        alat = self.data_peralatan[kode]

        if not alat.kurangi_stok(peminjaman.jumlah):
            print("Stok peralatan tidak mencukupi!")
            return False

        peminjaman.nama_alat = alat.nama_alat
        self.data_peminjaman[id_pinjam] = peminjaman

        print("Peminjaman berhasil dicatat!")
        print("ID Peminjaman:", id_pinjam)

        return True

    
    def kembalikan_peralatan(self, id_peminjaman, jumlah):

        if id_peminjaman not in self.data_peminjaman:
            print("ID peminjaman tidak ditemukan!")
            return False

        pinjam = self.data_peminjaman[id_peminjaman]

        if pinjam.status != "Dipinjam":
            print("Peralatan sudah dikembalikan!")
            return False

        if jumlah <= 0 or jumlah > pinjam.jumlah:
            print("Jumlah pengembalian tidak valid!")
            return False

        alat = self.data_peralatan[pinjam.kode_alat]

        alat.tambah_stok(jumlah)
        pinjam.jumlah -= jumlah

        if pinjam.jumlah == 0:
            pinjam.tandai_dikembalikan()

        print("Pengembalian berhasil dicatat!")
        print("Sisa pinjaman:", pinjam.jumlah)

        return True

    
    def tampilkan_peminjaman(self):

        if not self.data_peminjaman:
            print("Belum ada transaksi peminjaman.")
            return

        print("\n===== DATA PEMINJAMAN =====")

        for pinjam in self.data_peminjaman.values():
            print(pinjam)
