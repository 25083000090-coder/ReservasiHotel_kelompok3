
from datetime import datetime


# Node untuk menyimpan satu data riwayat
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


# Struktur data Doubly Linked List
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    # Menambahkan riwayat di bagian akhir
    def insert_akhir(self, data):
        node_baru = Node(data)

        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            node_baru.prev = self.tail
            self.tail.next = node_baru
            self.tail = node_baru


# Membuat objek Linked List riwayat
daftar_riwayat = LinkedList()

# Nomor urut riwayat
nomor_riwayat = 0


# R1: Mencatat riwayat secara otomatis
def catat_riwayat(aksi, kode, nama, nilai_lama, nilai_baru):
    global nomor_riwayat

    nomor_riwayat += 1

    riwayat = {
        "no_urut": nomor_riwayat,
        "aksi": aksi,
        "kode_reservasi": kode,
        "nama_pemesan": nama,
        "nilai_lama": nilai_lama,
        "nilai_baru": nilai_baru,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    daftar_riwayat.insert_akhir(riwayat)


# Fungsi untuk menampilkan judul kolom
def cetak_header():
    print("-" * 120)
    print(
        f"{'No':<5}"
        f"{'Waktu':<22}"
        f"{'Aksi':<16}"
        f"{'Kode':<13}"
        f"{'Nama Pemesan':<20}"
        f"{'Nilai Lama':<20}"
        f"{'Nilai Baru'}"
    )
    print("-" * 120)


# Fungsi untuk menampilkan satu data riwayat
def cetak_baris(data):
    print(
        f"{data['no_urut']:<5}"
        f"{data['waktu']:<22}"
        f"{data['aksi']:<16}"
        f"{data['kode_reservasi']:<13}"
        f"{data['nama_pemesan']:<20}"
        f"{data['nilai_lama']:<20}"
        f"{data['nilai_baru']}"
    )


# R2: Menampilkan seluruh riwayat
def tampilkan_seluruh_riwayat():
    bantu = daftar_riwayat.head

    if bantu is None:
        print("\nBelum ada riwayat.")
        return

    tambah = 0
    ubah = 0
    hapus = 0
    waiting_naik = 0

    print("\n========== SELURUH RIWAYAT RESERVASI ==========")
    cetak_header()

    while bantu is not None:
        data = bantu.data
        cetak_baris(data)

        if data["aksi"] == "TAMBAH":
            tambah += 1
        elif data["aksi"] == "UBAH_STATUS":
            ubah += 1
        elif data["aksi"] == "HAPUS":
            hapus += 1
        elif data["aksi"] == "WAITING_NAIK":
            waiting_naik += 1

        bantu = bantu.next

    print("-" * 120)
    print("\nRINGKASAN RIWAYAT")
    print("TAMBAH       :", tambah)
    print("UBAH_STATUS  :", ubah)
    print("HAPUS        :", hapus)
    print("WAITING_NAIK :", waiting_naik)
    print(
        "TOTAL        :",
        tambah + ubah + hapus + waiting_naik
    )


# R3: Mencari riwayat berdasarkan kode reservasi
def cari_riwayat():
    kode = input("\nMasukkan kode reservasi yang dicari: ").strip()

    if not kode:
        print("Kode reservasi tidak boleh kosong.")
        return

    bantu = daftar_riwayat.head
    jumlah = 0

    print("\n========== HASIL PENCARIAN RIWAYAT ==========")

    while bantu is not None:
        data = bantu.data

        if data["kode_reservasi"] == kode:
            if jumlah == 0:
                cetak_header()

            cetak_baris(data)
            jumlah += 1

        bantu = bantu.next

    if jumlah == 0:
        print(
            f"Tidak ada riwayat untuk reservasi dengan kode '{kode}'."
        )
    else:
        print("-" * 120)
        print("Jumlah riwayat ditemukan:", jumlah)


# R4: Menampilkan N riwayat terbaru
def tampilkan_riwayat_terbaru():
    if daftar_riwayat.head is None:
        print("\nBelum ada riwayat.")
        return

    try:
        jumlah = int(input("\nMasukkan jumlah riwayat terbaru: "))

        if jumlah <= 0:
            print("Jumlah riwayat harus lebih dari 0.")
            return

    except ValueError:
        print("Input harus berupa angka.")
        return

    bantu = daftar_riwayat.tail
    ditampilkan = 0

    print("\n========== RIWAYAT RESERVASI TERBARU ==========")
    cetak_header()

    while bantu is not None and ditampilkan < jumlah:
        cetak_baris(bantu.data)
        ditampilkan += 1
        bantu = bantu.prev

    print("-" * 120)
    print("Jumlah riwayat ditampilkan:", ditampilkan)
