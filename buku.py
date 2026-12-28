import csv
from pathlib import Path

DATA = Path(__file__).parent / "data" / "buku.csv"

class Buku:
    def __init__(self, kode, judul, stok, kategori):
        self.kode = kode
        self.judul = judul
        self.stok = int(stok)
        self.kategori = kategori

class KelolaBuku:
    def __init__(self):
        DATA.parent.mkdir(exist_ok=True)
        if not DATA.exists():
            with DATA.open("w", newline="", encoding="utf-8") as f:
                csv.writer(f, delimiter=";").writerow(["kode", "judul", "stok", "kategori"])

    def semua(self):
        with DATA.open(newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f, delimiter=";"))

    def simpan(self, rows):
        with DATA.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["kode", "judul", "stok", "kategori"], delimiter=";")
            writer.writeheader()
            writer.writerows(rows)

    def tampilkan(self):
        rows = self.semua()
        print("\n=== DAFTAR BUKU ===")
        if not rows:
            print("Belum ada data buku.")
            return
        print(f"{'KODE':<8} {'JUDUL':<30} {'STOK':<6} KATEGORI")
        print("-" * 65)
        for r in rows:
            print(f"{r['kode']:<8} {r['judul']:<30} {r['stok']:<6} {r['kategori']}")

    def tambah(self):
        rows = self.semua()
        kode = input("Kode buku: ").strip().upper()
        if not kode or any(r["kode"] == kode for r in rows):
            print("Kode kosong atau sudah digunakan.")
            return
        judul = input("Judul buku: ").strip()
        kategori = input("Kategori (Fiksi/Nonfiksi): ").strip().title()
        if not judul or not kategori:
            print("Judul dan kategori wajib diisi.")
            return
        stok = input("Stok awal: ").strip()
        if not stok.isdigit():
            print("Stok harus berupa angka.")
            return
        rows.append({"kode": kode, "judul": judul, "stok": str(int(stok)), "kategori": kategori})
        self.simpan(rows)
        print("Data buku berhasil ditambahkan.")

    def ubah(self):
        rows = self.semua()
        kode = input("Masukkan kode buku yang akan diubah: ").strip().upper()
        for r in rows:
            if r["kode"] == kode:
                judul = input(f"Judul baru [{r['judul']}]: ").strip()
                stok = input(f"Stok baru [{r['stok']}]: ").strip()
                kategori = input(f"Kategori baru [{r['kategori']}]: ").strip().title()
                if judul: r["judul"] = judul
                if stok:
                    if not stok.isdigit():
                        print("Stok harus berupa angka."); return
                    r["stok"] = str(int(stok))
                if kategori: r["kategori"] = kategori
                self.simpan(rows)
                print("Data buku berhasil diubah.")
                return
        print("Kode buku tidak ditemukan.")

    def hapus(self):
        rows = self.semua()
        kode = input("Masukkan kode buku yang akan dihapus: ").strip().upper()
        baru = [r for r in rows if r["kode"] != kode]
        if len(baru) == len(rows):
            print("Kode buku tidak ditemukan.")
        else:
            self.simpan(baru)
            print("Data buku berhasil dihapus.")
