import csv
from pathlib import Path
from datetime import datetime

FOLDER = Path(__file__).parent / "data"
BUKU = FOLDER / "buku.csv"
ANGGOTA = FOLDER / "anggota.csv"
PINJAM = FOLDER / "peminjaman.csv"

class Transaksi:
    def __init__(self):
        FOLDER.mkdir(exist_ok=True)
        if not PINJAM.exists():
            with PINJAM.open("w", newline="", encoding="utf-8") as f:
                csv.writer(f, delimiter=";").writerow(
                    ["id_transaksi", "id_anggota", "kode_buku", "tanggal_pinjam", "tanggal_kembali", "status"]
                )

    def baca(self, path):
        with path.open(newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f, delimiter=";"))

    def tulis(self, path, rows, fields):
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields, delimiter=";")
            writer.writeheader()
            writer.writerows(rows)

    def peminjaman(self):
        buku = self.baca(BUKU)
        anggota = self.baca(ANGGOTA)
        transaksi = self.baca(PINJAM)
        if not buku or not anggota:
            print("Data buku atau anggota masih kosong."); return
        print("\n=== PEMINJAMAN BUKU ===")
        id_anggota = input("ID anggota: ").strip().upper()
        if not any(a["id_anggota"] == id_anggota for a in anggota):
            print("ID anggota tidak terdaftar."); return
        kode = input("Kode buku: ").strip().upper()
        pilihan = next((b for b in buku if b["kode"] == kode), None)
        if pilihan is None:
            print("Kode buku tidak ditemukan."); return
        if int(pilihan["stok"]) <= 0:
            print("Stok buku sedang habis."); return
        nomor = 1
        for t in transaksi:
            try: nomor = max(nomor, int(t["id_transaksi"].replace("PM", "")) + 1)
            except (ValueError, AttributeError): pass
        id_transaksi = f"PM{nomor:03d}"
        tanggal = datetime.now().strftime("%d-%m-%Y")
        transaksi.append({
            "id_transaksi": id_transaksi, "id_anggota": id_anggota,
            "kode_buku": kode, "tanggal_pinjam": tanggal,
            "tanggal_kembali": "-", "status": "Dipinjam"
        })
        pilihan["stok"] = str(int(pilihan["stok"]) - 1)
        self.tulis(BUKU, buku, ["kode", "judul", "stok", "kategori"])
        self.tulis(PINJAM, transaksi, ["id_transaksi", "id_anggota", "kode_buku", "tanggal_pinjam", "tanggal_kembali", "status"])
        print(f"Peminjaman berhasil. ID transaksi: {id_transaksi}")

    def pengembalian(self):
        transaksi = self.baca(PINJAM)
        buku = self.baca(BUKU)
        identitas = input("ID transaksi: ").strip().upper()
        for t in transaksi:
            if t["id_transaksi"] == identitas and t["status"] == "Dipinjam":
                t["status"] = "Dikembalikan"
                t["tanggal_kembali"] = datetime.now().strftime("%d-%m-%Y")
                for b in buku:
                    if b["kode"] == t["kode_buku"]:
                        b["stok"] = str(int(b["stok"]) + 1)
                        break
                self.tulis(BUKU, buku, ["kode", "judul", "stok", "kategori"])
                self.tulis(PINJAM, transaksi, ["id_transaksi", "id_anggota", "kode_buku", "tanggal_pinjam", "tanggal_kembali", "status"])
                print("Buku berhasil dikembalikan."); return
        print("Transaksi tidak ditemukan atau buku sudah dikembalikan.")

    def tampilkan(self):
        transaksi = self.baca(PINJAM)
        print("\n=== RIWAYAT PEMINJAMAN ===")
        if not transaksi:
            print("Belum ada transaksi."); return
        print(f"{'ID':<8} {'ANGGOTA':<12} {'BUKU':<10} {'PINJAM':<13} {'KEMBALI':<13} STATUS")
        print("-" * 75)
        for t in transaksi:
            print(f"{t['id_transaksi']:<8} {t['id_anggota']:<12} {t['kode_buku']:<10} {t['tanggal_pinjam']:<13} {t['tanggal_kembali']:<13} {t['status']}")
