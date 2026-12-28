import csv
from pathlib import Path

DATA = Path(__file__).parent / "data" / "anggota.csv"

class Anggota:
    def __init__(self, id_anggota, nama, kelas):
        self.id_anggota = id_anggota
        self.nama = nama
        self.kelas = kelas

class KelolaAnggota:
    def __init__(self):
        DATA.parent.mkdir(exist_ok=True)
        if not DATA.exists():
            with DATA.open("w", newline="", encoding="utf-8") as f:
                csv.writer(f, delimiter=";").writerow(["id_anggota", "nama", "kelas"])

    def semua(self):
        with DATA.open(newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f, delimiter=";"))

    def simpan(self, rows):
        with DATA.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["id_anggota", "nama", "kelas"], delimiter=";")
            writer.writeheader()
            writer.writerows(rows)

    def tampilkan(self):
        rows = self.semua()
        print("\n=== DATA ANGGOTA ===")
        if not rows:
            print("Belum ada data anggota."); return
        print(f"{'ID':<12} {'NAMA':<28} KELAS")
        print("-" * 55)
        for r in rows:
            print(f"{r['id_anggota']:<12} {r['nama']:<28} {r['kelas']}")

    def tambah(self):
        rows = self.semua()
        identitas = input("ID anggota: ").strip().upper()
        if not identitas or any(r["id_anggota"] == identitas for r in rows):
            print("ID kosong atau sudah digunakan."); return
        nama = input("Nama anggota: ").strip()
        kelas = input("Kelas/Prodi: ").strip()
        if not nama or not kelas:
            print("Nama dan kelas/prodi wajib diisi."); return
        rows.append({"id_anggota": identitas, "nama": nama, "kelas": kelas})
        self.simpan(rows)
        print("Data anggota berhasil ditambahkan.")

    def ubah(self):
        rows = self.semua()
        identitas = input("Masukkan ID anggota yang akan diubah: ").strip().upper()
        for r in rows:
            if r["id_anggota"] == identitas:
                nama = input(f"Nama baru [{r['nama']}]: ").strip()
                kelas = input(f"Kelas/Prodi baru [{r['kelas']}]: ").strip()
                if nama: r["nama"] = nama
                if kelas: r["kelas"] = kelas
                self.simpan(rows)
                print("Data anggota berhasil diubah."); return
        print("ID anggota tidak ditemukan.")

    def hapus(self):
        rows = self.semua()
        identitas = input("Masukkan ID anggota yang akan dihapus: ").strip().upper()
        baru = [r for r in rows if r["id_anggota"] != identitas]
        if len(baru) == len(rows):
            print("ID anggota tidak ditemukan.")
        else:
            self.simpan(baru)
            print("Data anggota berhasil dihapus.")
