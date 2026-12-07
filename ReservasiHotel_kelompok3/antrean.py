
from collections import deque


# Kuota maksimal untuk satu slot
KUOTA_SLOT = 1

# Menyimpan antrean untuk setiap slot
# Key: (detail yang sudah dinormalisasi, tanggal)
# Value: objek Queue
waiting_list = {}

# Nomor waiting list berikutnya
nomor_waiting_berikutnya = 1


class Queue:
    def __init__(self):
        self._data = deque()

    def enqueue(self, item):
        self._data.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self._data.popleft()

    def front(self):
        if self.is_empty():
            return None
        return self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def to_list(self):
        return list(self._data)


def buat_kunci_slot(detail, tanggal):
    """
    Membuat kunci slot.
    Huruf besar/kecil tidak dibedakan dan
    spasi di awal/akhir diabaikan.
    """
    return (detail.strip().lower(), tanggal)


def hitung_penghuni_slot(daftar_reservasi, detail, tanggal):
    """
    Menghitung reservasi yang menempati slot.
    Status Aktif dan Selesai tetap dihitung.
    """
    jumlah = 0

    kunci_dicari = buat_kunci_slot(detail, tanggal)

    for data in daftar_reservasi:
        kunci_data = buat_kunci_slot(
            data["detail"],
            data["tanggal"]
        )

        if (
            kunci_data == kunci_dicari
            and data["status"].lower() in ["aktif", "selesai"]
        ):
            jumlah += 1

    return jumlah


def cek_slot_tersedia(daftar_reservasi, detail, tanggal):
    """
    Mengembalikan informasi ketersediaan slot:
    tersedia, jumlah penghuni, kuota, jumlah waiting list.
    """
    jumlah = hitung_penghuni_slot(
        daftar_reservasi,
        detail,
        tanggal
    )

    kunci = buat_kunci_slot(detail, tanggal)

    jumlah_waiting = 0

    if kunci in waiting_list:
        jumlah_waiting = waiting_list[kunci].size()

    tersedia = (
        jumlah < KUOTA_SLOT
        and jumlah_waiting == 0
    )

    return tersedia, jumlah, KUOTA_SLOT, jumlah_waiting
