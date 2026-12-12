from riwayat import catat_riwayat


# Struktur data Stack untuk menyimpan aksi yang dapat di-Undo
class Stack:
    def _init_(self):
        self._items = []

    # Menambahkan aksi ke dalam Stack
    def push(self, item):
        self._items.append(item)

    # Mengambil dan menghapus aksi terakhir
    def pop(self):
        if self.is_empty():
            return None
        return self._items.pop()

    # Melihat aksi terakhir tanpa menghapusnya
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

    # Mengosongkan seluruh aksi Undo
    def clear(self):
        while not self.is_empty():
            self.pop()


# Stack untuk menyimpan riwayat aksi yang dapat dibatalkan
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)


# Merekam aksi yang dapat di-Undo
def rekam_undo(aksi, kode, data_pulih, posisi=None):
    entri = {
        "aksi": aksi,
        "kode_reservasi": kode,
        "data_pulih": data_pulih
    }

    if posisi is not None:
        entri["posisi"] = posisi

    stack_undo.push(entri)


# Membatalkan aksi terakhir
def undo_aksi(daftar_reservasi):
    if stack_undo.is_empty():
        print("\nTidak ada aksi yang dapat di-Undo.")
        return

    entri = stack_undo.pop()

    aksi = entri["aksi"]
    kode = entri["kode_reservasi"]
    data_pulih = entri["data_pulih"]

    nama = "-"

    # Membatalkan penambahan reservasi
    if aksi == "TAMBAH":
        for i, data in enumerate(daftar_reservasi):
            if data["kode_reservasi"] == kode:
                nama = data["nama_pemesan"]
                daftar_reservasi.pop(i)
                break

        pesan = "Penambahan reservasi dibatalkan."

    # Mengembalikan status reservasi sebelumnya
    elif aksi == "UBAH_STATUS":
        for data in daftar_reservasi:
            if data["kode_reservasi"] == kode:
                nama = data["nama_pemesan"]
                data["status"] = data_pulih
                break

        pesan = "Status reservasi berhasil dikembalikan."

    # Mengembalikan reservasi yang telah dihapus
    elif aksi == "HAPUS":
        nama = data_pulih["nama_pemesan"]
        posisi = entri["posisi"]

        daftar_reservasi.insert(posisi, data_pulih)

        pesan = "Reservasi yang dihapus berhasil dikembalikan."

    else:
        print("\nJenis aksi tidak dikenali.")
        return

    # Mencatat proses Undo ke dalam riwayat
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


# Menampilkan informasi Stack Undo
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