class Peralatan:

    def __init__(self, kode_alat: str, nama_alat: str, jumlah_tersedia: int, kondisi: str = "Baik"):
        self.kode_alat = kode_alat.strip().upper()
        self.nama_alat = nama_alat.strip()
        self.jumlah_tersedia = int(jumlah_tersedia)
        self.kondisi = kondisi.strip() if kondisi.strip() else "Baik"

    def kurangi_stok(self, jumlah: int) -> bool:
        """Mengurangi jumlah stok tersedia saat peralatan dipinjam."""
        if jumlah <= 0 or jumlah > self.jumlah_tersedia:
            return False
        self.jumlah_tersedia -= jumlah
        return True

    def tambah_stok(self, jumlah: int) -> None:
        """Menambah kembali jumlah stok tersedia saat peralatan dikembalikan."""
        if jumlah > 0:
            self.jumlah_tersedia += jumlah

    def __str__(self) -> str:
        return (
            f"[{self.kode_alat}] {self.nama_alat} | "
            f"Tersedia: {self.jumlah_tersedia} | Kondisi: {self.kondisi}")


class Peminjaman:

    def __init__(
        self,
        id_peminjaman: str,
        id_peminjam: str,
        nama_peminjam: str,
        kode_alat: str,
        nama_alat: str,
        jumlah: int,
        status: str = "Dipinjam",
    ):
        self.id_peminjaman = id_peminjaman.strip().upper()
        self.id_peminjam = id_peminjam.strip()
        self.nama_peminjam = nama_peminjam.strip()
        self.kode_alat = kode_alat.strip().upper()
        self.nama_alat = nama_alat.strip()
        self.jumlah = int(jumlah)
        self.status = status

    def tandai_dikembalikan(self) -> None:
        """Mengubah status transaksi menjadi sudah dikembalikan."""
        self.status = "Dikembalikan"

    def __str__(self) -> str:
        return (f"[{self.id_peminjaman}] {self.nama_peminjam} ({self.id_peminjam}) -> "
                f"{self.nama_alat} [{self.kode_alat}] x{self.jumlah} | Status: {self.status}")