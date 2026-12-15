from model import Peralatan, Peminjaman


class ManajemenPeminjaman:

    def __init__(self):
        self.data_peralatan = {}
        self.data_peminjaman = {}
        self._nomor_urut_pinjam = 1

    def tambah_peralatan(self, kode, nama, jumlah, kondisi="Baik"):
        alat = Peralatan(kode, nama, jumlah, kondisi)

        if alat.kode_alat in self.data_peralatan:
            raise ValueError(f"Kode alat '{alat.kode_alat}' sudah tersedia!")

        if alat.jumlah_tersedia <= 0:
            raise ValueError("Jumlah peralatan harus lebih dari 0!")

        self.data_peralatan[alat.kode_alat] = alat
        return alat

    def daftar_peralatan(self):
        return list(self.data_peralatan.values())

    def cari_peralatan(self, keyword):
        kata = keyword.strip().lower()
        return [
            alat for alat in self.data_peralatan.values()
            if kata in alat.kode_alat.lower() or kata in alat.nama_alat.lower()
        ]

    def ubah_peralatan(self, kode, nama_baru, jumlah_baru, kondisi_baru):
        kode = kode.strip().upper()
        if kode not in self.data_peralatan:
            raise ValueError("Peralatan tidak ditemukan!")

        if jumlah_baru is not None and jumlah_baru < 0:
            raise ValueError("Jumlah tidak boleh negatif!")

        alat = self.data_peralatan[kode]
        if nama_baru:
            alat.nama_alat = nama_baru.strip()
        if jumlah_baru is not None:
            alat.jumlah_tersedia = int(jumlah_baru)
        if kondisi_baru:
            alat.kondisi = kondisi_baru.strip()
        return alat
        
    def hapus_peralatan(self, kode):
        kode = kode.strip().upper()
        if kode not in self.data_peralatan:
            raise ValueError(f"Peralatan '{kode}' tidak ditemukan!")

        for pinjam in self.data_peminjaman.values():
            if pinjam.kode_alat == kode and pinjam.status == "Dipinjam":
                raise ValueError("Alat sedang dipinjam, tidak bisa dihapus!")

        del self.data_peralatan[kode]

    def catat_peminjaman(self, id_peminjam, nama_peminjam, kode_alat, jumlah):
        kode = kode_alat.strip().upper()
        if kode not in self.data_peralatan:
            raise ValueError(f"Peralatan dengan kode '{kode}' tidak ditemukan!")

        if jumlah <= 0:
            raise ValueError("Jumlah pinjam harus lebih dari 0!")

        alat = self.data_peralatan[kode]
        if not alat.kurangi_stok(jumlah):
            raise ValueError(
                f"Stok '{alat.nama_alat}' tidak mencukupi (tersedia: {alat.jumlah_tersedia})!"
            )

        id_peminjaman = f"PJM{self._nomor_urut_pinjam:03d}"
        self._nomor_urut_pinjam += 1

        peminjaman = Peminjaman(
            id_peminjaman=id_peminjaman,
            id_peminjam=id_peminjam,
            nama_peminjam=nama_peminjam,
            kode_alat=kode,
            nama_alat=alat.nama_alat,
            jumlah=jumlah,
        )
        self.data_peminjaman[id_peminjaman] = peminjaman
        return peminjaman

    def catat_pengembalian(self, id_peminjam, kode_alat):
        nim = id_peminjam.strip()
        kode = kode_alat.strip().upper()

        transaksi_aktif = None
        for pinjam in self.data_peminjaman.values():
            if (
                pinjam.id_peminjam == nim
                and pinjam.kode_alat == kode
                and pinjam.status == "Dipinjam"
            ):
                transaksi_aktif = pinjam
                break

        if transaksi_aktif is None:
            raise ValueError(
                f"Tidak ada peminjaman aktif untuk NIM '{nim}' dengan kode alat '{kode}'!"
            )

        if kode in self.data_peralatan:
            self.data_peralatan[kode].tambah_stok(transaksi_aktif.jumlah)

        transaksi_aktif.tandai_dikembalikan()
        return transaksi_aktif

    def daftar_peminjaman(self):
        return list(self.data_peminjaman.values())