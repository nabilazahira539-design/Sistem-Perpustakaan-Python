from buku import KelolaBuku
from anggota import KelolaAnggota
from transaksi import Transaksi
from laporan import Laporan

def jeda():
    input("\nTekan Enter untuk kembali ke menu...")

def menu_buku(app):
    while True:
        print("\n--- KELOLA DATA BUKU ---")
        print("1. Tampilkan buku\n2. Tambah buku\n3. Ubah buku\n4. Hapus buku\n0. Kembali")
        pilih = input("Pilih menu: ").strip()
        if pilih == "1": app.tampilkan(); jeda()
        elif pilih == "2": app.tambah(); jeda()
        elif pilih == "3": app.ubah(); jeda()
        elif pilih == "4": app.hapus(); jeda()
        elif pilih == "0": break
        else: print("Pilihan tidak valid.")

def menu_anggota(app):
    while True:
        print("\n--- KELOLA DATA ANGGOTA ---")
        print("1. Tampilkan anggota\n2. Tambah anggota\n3. Ubah anggota\n4. Hapus anggota\n0. Kembali")
        pilih = input("Pilih menu: ").strip()
        if pilih == "1": app.tampilkan(); jeda()
        elif pilih == "2": app.tambah(); jeda()
        elif pilih == "3": app.ubah(); jeda()
        elif pilih == "4": app.hapus(); jeda()
        elif pilih == "0": break
        else: print("Pilihan tidak valid.")

def main():
    buku = KelolaBuku()
    anggota = KelolaAnggota()
    transaksi = Transaksi()
    laporan = Laporan()
    while True:
        print("\n====================================")
        print("       SISTEM PERPUSTAKAAN")
        print("====================================")
        print("1. Data Buku")
        print("2. Data Anggota")
        print("3. Peminjaman Buku")
        print("4. Pengembalian Buku")
        print("5. Riwayat Peminjaman")
        print("6. Laporan Perpustakaan")
        print("0. Keluar")
        pilih = input("Pilih menu: ").strip()
        if pilih == "1": menu_buku(buku)
        elif pilih == "2": menu_anggota(anggota)
        elif pilih == "3": transaksi.peminjaman(); jeda()
        elif pilih == "4": transaksi.pengembalian(); jeda()
        elif pilih == "5": transaksi.tampilkan(); jeda()
        elif pilih == "6": laporan.tampilkan(); jeda()
        elif pilih == "0":
            print("Terima kasih telah menggunakan Sistem Perpustakaan.")
            break
        else: print("Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main()
