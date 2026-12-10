from management_kampus import ManajemenPeminjaman
from menu import Menu

def data_dummy(manajemen: ManajemenPeminjaman):
  # Sebagai data awalan kita menggunakan data dummy.
  manajemen.tambah_peralatan("ALT001", "Proyektor Epson EB-X500", 5, "Baik")
  manajemen.tambah_peralatan("ALT002", "Kabel HDMI 10 Meter", 12, "Baik")
  manajemen.tambah_peralatan("ALT003", "Kamera DSLR Canon EOS", 3, "Baik")
  manajemen.tambah_peralatan("ALT004", "Speaker Portable Wireless", 2, "Rusak Ringan")

  # Contoh 1 transaksi aktif (ALT001 otomatis berkurang menjadi 4 unit)
  manajemen.catat_peminjaman("230101001", "Budi Santoso", "ALT001", 1)

def main():
  manajemen = ManajemenPeminjaman()
  data_dummy(manajemen)

  aplikasi = Menu(manajemen)
  try:
    aplikasi.jalankan()
  except KeyboardInterrupt:
    print("\nClose Apps")

if __name__ == "__main__":
  main()