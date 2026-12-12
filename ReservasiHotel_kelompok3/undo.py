
from riwayat import catat_riwayat


# ==========================================
# STRUKTUR DATA STACK
# ==========================================

class Stack:
    def __init__(self):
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
        self._items.clear()


# Stack untuk menyimpan aksi yang dapat dibatalkan
stack_undo = Stack()


# ==========================================
# MEREKAM AKSI UNDO
# ==========================================

def rekam_undo(aksi, kode, data_pulih, posisi=None):
    entri = {
        "aksi": aksi,
        "kode_reservasi": kode,
        "data_pulih": data_pulih
    }

    if posisi is not None:
        entri["posisi"] = posisi

    stack_undo.push(entri)


# ==========================================
# MEMBATALKAN AKSI TERAKHIR
# ==========================================

def undo_aksi(daftar_reservasi):

    if stack_undo.is_empty():
        print("\nTidak ada aksi yang dapat di-Undo.")
        return

    entri = stack_undo.pop()

    aksi = entri["aksi"]
    kode = entri["kode_reservasi"]
    data_pulih = entri["data_pulih"]

    nama = "-"
    pesan = ""

    # --------------------------------------
    # UNDO TAMBAH RESERVASI
    # --------------------------------------

    if aksi == "TAMBAH":

        for i, data in enumerate(daftar_reservasi):
            if data["kode_reservasi"] == kode:
                nama = data["nama_pemesan"]
                daftar_reservasi.pop(i)
                break

        pesan = "Penambahan reservasi dibatalkan."

    # --------------------------------------
    # UNDO UBAH STATUS
    # --------------------------------------

    elif aksi == "UBAH_STATUS":

        for data in daftar_reservasi:
            if data["kode_reservasi"] == kode:
                nama = data["nama_pemesan"]
                data["status"] = data_pulih
                break

        pesan = "Status reservasi berhasil dikembalikan."

    # --------------------------------------
    # UNDO HAPUS RESERVASI
    # --------------------------------------

    elif aksi == "HAPUS":

        nama = data_pulih["nama_pemesan"]
        posisi = entri["posisi"]

        daftar_reservasi.insert(posisi, data_pulih)

        pesan = "Reservasi yang dihapus berhasil dikembalikan."

    # --------------------------------------
    # UNDO WAITING NAIK
    # --------------------------------------

    elif aksi == "WAITING_NAIK":

        import antrean

        reservasi = data_pulih["reservasi"]
        pemesan = data_pulih["waiting"]
        kunci = data_pulih["kunci"]

        # Menghapus reservasi yang baru dibuat
        ditemukan = False

        for i, data in enumerate(daftar_reservasi):
            if data["kode_reservasi"] == kode:
                nama = data["nama_pemesan"]
                daftar_reservasi.pop(i)
                ditemukan = True
                break

        if not ditemukan:
            print(
                "\nReservasi tidak ditemukan. "
                "Undo tidak dapat dilakukan."
            )
            stack_undo.push(entri)
            return

        # Membuat antrean jika belum tersedia
        if kunci not in antrean.waiting_list:
            antrean.waiting_list[kunci] = antrean.Queue()

        queue_lama = antrean.waiting_list[kunci]

        # Mengambil pemesan yang masih menunggu
        daftar_lama = queue_lama.to_list()

        # Membuat antrean baru
        queue_baru = antrean.Queue()

        # Mengembalikan pemesan ke posisi terdepan
        queue_baru.enqueue(pemesan)

        # Mengembalikan pemesan lain sesuai urutan
        for data in daftar_lama:
            queue_baru.enqueue(data)

        antrean.waiting_list[kunci] = queue_baru

        pesan = (
            "Reservasi berhasil dibatalkan dan pemesan "
            "dikembalikan ke posisi terdepan Waiting List."
        )

    # --------------------------------------
    # JENIS AKSI TIDAK DIKENALI
    # --------------------------------------

    else:
        print("\nJenis aksi tidak dikenali.")
        stack_undo.push(entri)
        return

    # --------------------------------------
    # MENCATAT RIWAYAT UNDO
    # --------------------------------------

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


# ==========================================
# MELIHAT INFORMASI STACK UNDO
# ==========================================

def lihat_aksi_terakhir():

    print("\n=== INFORMASI STACK UNDO ===")

    print(
        f"Jumlah aksi yang dapat di-Undo: "
        f"{stack_undo.size()}"
    )

    if stack_undo.is_empty():
        print("Belum ada aksi yang dapat dibatalkan.")

    else:
        aksi = stack_undo.peek()

        print("Aksi terakhir:")
        print(f"Jenis aksi: {aksi['aksi']}")
        print(f"Kode reservasi: {aksi['kode_reservasi']}")
