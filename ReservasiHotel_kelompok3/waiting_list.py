import antrean
from datetime import datetime
from riwayat import catat_riwayat
from undo import stack_undo


# ==========================================
# Q3 - DAFTAR WAITING LIST
# ==========================================

def daftar_waiting_list(daftar_reservasi):
    print("\n=== DAFTAR WAITING LIST ===")

    nama = input("Masukkan nama pemesan: ").strip()

    if not nama:
        print("Nama pemesan tidak boleh kosong.")
        return

    jenis = input("Jenis (Ruangan/Tiket): ").strip().title()

    if jenis not in ["Ruangan", "Tiket"]:
        print("Jenis hanya boleh diisi Ruangan atau Tiket.")
        return

    detail = input("Masukkan detail: ").strip()

    if not detail:
        print("Detail tidak boleh kosong.")
        return

    tanggal = input("Masukkan tanggal (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(tanggal, "%Y-%m-%d")
    except ValueError:
        print(
            "Format tanggal salah. Gunakan format "
            "YYYY-MM-DD, contoh: 2026-10-15."
        )
        return

    tersedia, jumlah, kuota, jumlah_waiting = (
        antrean.cek_slot_tersedia(
            daftar_reservasi,
            detail,
            tanggal
        )
    )

    if tersedia:
        print(
            f"Slot {detail} pada {tanggal} masih tersedia. "
            "Gunakan menu Tambah reservasi."
        )
        return

    kunci = antrean.buat_kunci_slot(detail, tanggal)

    if kunci not in antrean.waiting_list:
        antrean.waiting_list[kunci] = antrean.Queue()

    queue = antrean.waiting_list[kunci]

    data_waiting = {
        "no_waiting": antrean.nomor_waiting_berikutnya,
        "nama_pemesan": nama,
        "jenis": jenis,
        "detail": detail,
        "tanggal": tanggal
    }

    queue.enqueue(data_waiting)

    posisi = queue.size()
    nomor = antrean.nomor_waiting_berikutnya

    antrean.nomor_waiting_berikutnya += 1

    print(
        f"\nPemesan {nama} masuk waiting list untuk "
        f"{detail} pada {tanggal} "
        f"(no. waiting {nomor}, posisi {posisi})."
    )

