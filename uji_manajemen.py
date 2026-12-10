
from model import Peralatan, Peminjaman
from management_kampus import ManajemenPeminjaman

# Membuat objek manajemen
manajemen = ManajemenPeminjaman()

# 1. Menambahkan peralatan
print("\n=== TAMBAH PERALATAN ===")

alat = Peralatan("A001", "Proyektor", 5, "Baik")
manajemen.tambah_peralatan(alat)

# 2. Menampilkan peralatan
print("\n=== TAMPILKAN PERALATAN ===")
manajemen.tampilkan_peralatan()

# 3. Mencari peralatan
print("\n=== CARI PERALATAN ===")
manajemen.cari_peralatan("Proyektor")

# 4. Melakukan peminjaman
print("\n=== PEMINJAMAN ===")

pinjam = Peminjaman(
    "P001",
    "M001",
    "Andi",
    "A001",
    "Proyektor",
    2
)

manajemen.pinjam_peralatan(pinjam)

# 5. Melihat stok setelah dipinjam
print("\n=== STOK SETELAH DIPINJAM ===")
manajemen.tampilkan_peralatan()

# 6. Melihat transaksi
print("\n=== DATA TRANSAKSI ===")
manajemen.tampilkan_peminjaman()

# 7. Mengembalikan peralatan
print("\n=== PENGEMBALIAN ===")
manajemen.kembalikan_peralatan("P001", 2)

# 8. Melihat stok setelah dikembalikan
print("\n=== STOK SETELAH DIKEMBALIKAN ===")
manajemen.tampilkan_peralatan()

# 9. Melihat status transaksi
print("\n=== STATUS TRANSAKSI ===")
manajemen.tampilkan_peminjaman()

print("\n=== TES PEMINJAMAN MELEBIHI STOK ===")

pinjam_banyak = Peminjaman(
    "P002",
    "M002",
    "Budi",
    "A001",
    "Proyektor",
    10
)

manajemen.pinjam_peralatan(pinjam_banyak)

print("\n=== CEK STOK ===")
manajemen.tampilkan_peralatan()


print("\n=== TES UBAH PERALATAN ===")

manajemen.ubah_peralatan(
    "A001",
    "Proyektor Epson",
    6,
    "Baik"
)

manajemen.tampilkan_peralatan()
