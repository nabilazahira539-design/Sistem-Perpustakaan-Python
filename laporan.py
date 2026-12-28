from transaksi import Transaksi
from buku import KelolaBuku
from anggota import KelolaAnggota

class Laporan:
    def tampilkan(self):
        buku = KelolaBuku().semua()
        anggota = KelolaAnggota().semua()
        transaksi = Transaksi().baca(__import__("pathlib").Path(__file__).parent / "data" / "peminjaman.csv")
        dipinjam = sum(1 for t in transaksi if t["status"] == "Dipinjam")
        kembali = sum(1 for t in transaksi if t["status"] == "Dikembalikan")
        print("\n========== LAPORAN PERPUSTAKAAN ==========")
        print(f"Jumlah judul buku       : {len(buku)}")
        print(f"Total stok buku         : {sum(int(b['stok']) for b in buku)}")
        print(f"Jumlah anggota          : {len(anggota)}")
        print(f"Total transaksi         : {len(transaksi)}")
        print(f"Buku sedang dipinjam    : {dipinjam}")
        print(f"Buku sudah dikembalikan : {kembali}")
        print("==========================================")
