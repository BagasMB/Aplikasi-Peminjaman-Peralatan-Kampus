class Peralatan:
    def __init__(self, kode_alat, nama_alat, jumlah_tersedia, kondisi):
        self.kode_alat = kode_alat
        self.nama_alat = nama_alat
        self.jumlah_tersedia = jumlah_tersedia
        self.kondisi = kondisi

    def info_peralatan(self):
        return (f"Kode: {self.kode_alat} | Nama: {self.nama_alat} | "
                f"Tersedia: {self.jumlah_tersedia} | Kondisi: {self.kondisi}")


class Peminjaman:
    def __init__(self, id_peminjam, nama_peminjam, kode_alat, jumlah):
        self.id_peminjam = id_peminjam
        self.nama_peminjam = nama_peminjam
        self.kode_alat = kode_alat
        self.jumlah = jumlah

    def info_peminjaman(self):
        return (f"ID Peminjam: {self.id_peminjam} | Nama: {self.nama_peminjam} | "
                f"Kode Alat: {self.kode_alat} | Jumlah: {self.jumlah}")