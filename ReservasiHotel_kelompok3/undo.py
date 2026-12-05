
# Class Stack untuk menyimpan aksi yang bisa di-Undo

from riwayat import catat_riwayat


class Stack:
    def __init__(self):
        self._items = []

    # Menambahkan aksi ke bagian atas Stack
    def push(self, item):
        self._items.append(item)

    # Mengambil dan menghapus aksi paling atas
    def pop(self):
        if self.is_empty():
            return None
        return self._items.pop()

    # Melihat aksi paling atas tanpa menghapusnya
    def peek(self):
        if self.is_empty():
            return None
        return self._items[-1]

    # Memeriksa apakah Stack kosong
    def is_empty(self):
        return len(self._items) == 0

    # Menghitung jumlah aksi dalam Stack
    def size(self):
        return len(self._items)


# Membuat objek Stack untuk menyimpan aksi Undo
stack_undo = Stack()


# Fungsi untuk merekam aksi yang bisa dibatalkan
def rekam_undo(aksi, kode, data_pulih, posisi=None):
    entri = {
        "aksi": aksi,
        "kode_reservasi": kode,
        "data_pulih": data_pulih
    }

    # Posisi digunakan untuk aksi HAPUS
    if posisi is not None:
        entri["posisi"] = posisi

    stack_undo.push(entri)


# Fungsi untuk membatalkan aksi terakhir
def undo_aksi(daftar_reservasi):
    if stack_undo.is_empty():
        print("Tidak ada aksi yang dapat di-Undo.")
        return

    # Mengambil aksi terakhir dari Stack
    entri = stack_undo.pop()

    aksi = entri["aksi"]
    kode = entri["kode_reservasi"]
    data_pulih = entri["data_pulih"]

    nama = "-"

    # Undo aksi TAMBAH
    if aksi == "TAMBAH":
        for indeks, data in enumerate(daftar_reservasi):
            if data["kode_reservasi"].lower() == kode.lower():
                nama = data["nama_pemesan"]
                daftar_reservasi.pop(indeks)
                break

        pesan = "Penambahan reservasi dibatalkan."

    # Undo aksi UBAH_STATUS
    elif aksi == "UBAH_STATUS":
        for data in daftar_reservasi:
            if data["kode_reservasi"].lower() == kode.lower():
                nama = data["nama_pemesan"]
                data["status"] = data_pulih
                break

        pesan = "Status reservasi berhasil dikembalikan."

    # Undo aksi HAPUS
    elif aksi == "HAPUS":
        nama = data_pulih["nama_pemesan"]

        posisi = entri["posisi"]

        daftar_reservasi.insert(posisi, data_pulih)

        pesan = "Reservasi yang dihapus berhasil dikembalikan."

    else:
        print("Jenis aksi tidak dikenali.")
        return

    # Mencatat proses Undo ke Linked List riwayat
    catat_riwayat(
        "UNDO",
        kode,
        nama,
        aksi,
        "Aksi berhasil dibatalkan"
    )

    print(f"\n{pesan}")
    print(f"Kode reservasi: {kode}")
    print(f"Aksi dibatalkan: {aksi}")


# Fungsi untuk melihat jumlah dan aksi terakhir
def lihat_aksi_terakhir():
    print("\n=== INFORMASI STACK UNDO ===")

    print(f"Jumlah aksi yang dapat di-Undo: {stack_undo.size()}")

    if stack_undo.is_empty():
        print("Belum ada aksi yang dapat dibatalkan.")
    else:
        aksi = stack_undo.peek()

        print("Aksi terakhir:")
        print(f"Jenis aksi: {aksi['aksi']}")
        print(f"Kode reservasi: {aksi['kode_reservasi']}")
