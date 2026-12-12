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