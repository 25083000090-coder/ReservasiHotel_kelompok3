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

# ==========================================
# Q4 - NAIKKAN DARI WAITING LIST
# ==========================================

def naikkan_waiting_list(daftar_reservasi):
    print("\n=== NAIKKAN DARI WAITING LIST ===")

    detail = input("Masukkan detail slot: ").strip()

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

    kunci = antrean.buat_kunci_slot(detail, tanggal)

    if kunci not in antrean.waiting_list:
        print(
            f"Tidak ada waiting list untuk slot "
            f"{detail} pada {tanggal}."
        )
        return

    queue = antrean.waiting_list[kunci]

    if queue.is_empty():
        print(
            f"Tidak ada waiting list untuk slot "
            f"{detail} pada {tanggal}."
        )
        return

    jumlah = antrean.hitung_penghuni_slot(
        daftar_reservasi,
        detail,
        tanggal
    )

    if jumlah >= antrean.KUOTA_SLOT:
        print(
            f"Slot {detail} pada {tanggal} masih penuh "
            f"(terisi {jumlah} dari {antrean.KUOTA_SLOT})."
        )
        return

    pemesan = queue.front()

    print("\n=== PEMESAN TERDEPAN ===")
    print(f"No. Waiting : {pemesan['no_waiting']}")
    print(f"Nama        : {pemesan['nama_pemesan']}")
    print(f"Jenis       : {pemesan['jenis']}")
    print(f"Detail      : {pemesan['detail']}")
    print(f"Tanggal     : {pemesan['tanggal']}")

    while True:
        pilihan = input(
            "\nPilih tindakan (y = naikkan, "
            "t = tidak jadi, n = kembali): "
        ).strip().lower()

        if pilihan in ["y", "t", "n"]:
            break

        print("Pilihan hanya boleh y, t, atau n.")

    if pilihan == "n":
        print(
            f"Proses dibatalkan. Pemesan "
            f"{pemesan['nama_pemesan']} tetap berada "
            "di urutan terdepan."
        )
        return

    if pilihan == "t":
        queue.dequeue()

        print(
            f"Pemesan {pemesan['nama_pemesan']} "
            "dikeluarkan dari waiting list (tidak jadi)."
        )
        return

    # Validasi kode reservasi sebelum dequeue
    while True:
        kode = input(
            "Masukkan kode reservasi baru "
            "(atau ketik batal): "
        ).strip()

        if kode.lower() == "batal":
            print("Proses dibatalkan.")
            return

        if len(kode) < 3:
            print("Kode reservasi minimal 3 karakter.")
            continue

        duplikat = any(
            data["kode_reservasi"].lower() == kode.lower()
            for data in daftar_reservasi
        )

        if duplikat:
            print("Kode reservasi sudah digunakan.")
            continue

        break

    # Membuat reservasi baru
    reservasi_baru = {
        "kode_reservasi": kode,
        "nama_pemesan": pemesan["nama_pemesan"],
        "jenis": pemesan["jenis"],
        "detail": pemesan["detail"],
        "tanggal": pemesan["tanggal"],
        "status": "Aktif"
    }

    # Pemesan dikeluarkan setelah validasi berhasil
    queue.dequeue()

    # Memasukkan reservasi ke daftar utama
    daftar_reservasi.append(reservasi_baru)

    # Mencatat riwayat WAITING_NAIK
    ringkasan = (
        f"{reservasi_baru['jenis']}; "
        f"{reservasi_baru['tanggal']}; "
        f"{reservasi_baru['detail']}"
    )

    catat_riwayat(
        "WAITING_NAIK",
        kode,
        pemesan["nama_pemesan"],
        "-",
        ringkasan
    )

    # Mengosongkan Stack Undo
    stack_undo.clear()

    print(
        f"\nPemesan {pemesan['nama_pemesan']} "
        f"dinaikkan dari waiting list: "
        f"reservasi {kode} untuk {detail} "
        f"pada {tanggal} berstatus Aktif."
    )

# ==========================================
# Q4 - NAIKKAN DARI WAITING LIST
# ==========================================

def naikkan_waiting_list(daftar_reservasi):
    print("\n=== NAIKKAN DARI WAITING LIST ===")

    detail = input("Masukkan detail slot: ").strip()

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

    kunci = antrean.buat_kunci_slot(detail, tanggal)

    if kunci not in antrean.waiting_list:
        print(
            f"Tidak ada waiting list untuk slot "
            f"{detail} pada {tanggal}."
        )
        return

    queue = antrean.waiting_list[kunci]

    if queue.is_empty():
        print(
            f"Tidak ada waiting list untuk slot "
            f"{detail} pada {tanggal}."
        )
        return

    jumlah = antrean.hitung_penghuni_slot(
        daftar_reservasi,
        detail,
        tanggal
    )

    if jumlah >= antrean.KUOTA_SLOT:
        print(
            f"Slot {detail} pada {tanggal} masih penuh "
            f"(terisi {jumlah} dari {antrean.KUOTA_SLOT})."
        )
        return

    pemesan = queue.front()

    print("\n=== PEMESAN TERDEPAN ===")
    print(f"No. Waiting : {pemesan['no_waiting']}")
    print(f"Nama        : {pemesan['nama_pemesan']}")
    print(f"Jenis       : {pemesan['jenis']}")
    print(f"Detail      : {pemesan['detail']}")
    print(f"Tanggal     : {pemesan['tanggal']}")

    while True:
        pilihan = input(
            "\nPilih tindakan (y = naikkan, "
            "t = tidak jadi, n = kembali): "
        ).strip().lower()

        if pilihan in ["y", "t", "n"]:
            break

        print("Pilihan hanya boleh y, t, atau n.")

    if pilihan == "n":
        print(
            f"Proses dibatalkan. Pemesan "
            f"{pemesan['nama_pemesan']} tetap berada "
            "di urutan terdepan."
        )
        return

    if pilihan == "t":
        queue.dequeue()

        print(
            f"Pemesan {pemesan['nama_pemesan']} "
            "dikeluarkan dari waiting list (tidak jadi)."
        )
        return

    # Validasi kode reservasi sebelum dequeue
    while True:
        kode = input(
            "Masukkan kode reservasi baru "
            "(atau ketik batal): "
        ).strip()

        if kode.lower() == "batal":
            print("Proses dibatalkan.")
            return

        if len(kode) < 3:
            print("Kode reservasi minimal 3 karakter.")
            continue

        duplikat = any(
            data["kode_reservasi"].lower() == kode.lower()
            for data in daftar_reservasi
        )

        if duplikat:
            print("Kode reservasi sudah digunakan.")
            continue

        break

    # Membuat reservasi baru
    reservasi_baru = {
        "kode_reservasi": kode,
        "nama_pemesan": pemesan["nama_pemesan"],
        "jenis": pemesan["jenis"],
        "detail": pemesan["detail"],
        "tanggal": pemesan["tanggal"],
        "status": "Aktif"
    }

    # Pemesan dikeluarkan setelah validasi berhasil
    queue.dequeue()

    # Memasukkan reservasi ke daftar utama
    daftar_reservasi.append(reservasi_baru)

    # Mencatat riwayat WAITING_NAIK
    ringkasan = (
        f"{reservasi_baru['jenis']}; "
        f"{reservasi_baru['tanggal']}; "
        f"{reservasi_baru['detail']}"
    )

    catat_riwayat(
        "WAITING_NAIK",
        kode,
        pemesan["nama_pemesan"],
        "-",
        ringkasan
    )

    # Mengosongkan Stack Undo
    stack_undo.clear()

    print(
        f"\nPemesan {pemesan['nama_pemesan']} "
        f"dinaikkan dari waiting list: "
        f"reservasi {kode} untuk {detail} "
        f"pada {tanggal} berstatus Aktif."
    )

# ==========================================
# Q6 - LIHAT WAITING LIST
# ==========================================

def tampilkan_waiting_list(daftar_reservasi):
    print("\n=== SELURUH WAITING LIST ===")

    ada_data = False

    for kunci, queue in antrean.waiting_list.items():

        if queue.is_empty():
            continue

        ada_data = True

        daftar = queue.to_list()
        pemesan_depan = queue.front()

        detail = pemesan_depan["detail"]
        tanggal = pemesan_depan["tanggal"]

        jumlah = antrean.hitung_penghuni_slot(
            daftar_reservasi,
            detail,
            tanggal
        )

        print("\n" + "=" * 70)
        print(
            f"Slot: {detail} pada {tanggal} "
            f"(kuota {antrean.KUOTA_SLOT}, "
            f"terisi {jumlah}, menunggu {queue.size()})"
        )
        print("=" * 70)

        print(
            f"{'Posisi':<10}"
            f"{'No. Waiting':<15}"
            f"{'Nama Pemesan':<25}"
            f"{'Jenis':<15}"
        )

        print("-" * 70)

        for posisi, data in enumerate(daftar, start=1):
            print(
                f"{posisi:<10}"
                f"{data['no_waiting']:<15}"
                f"{data['nama_pemesan']:<25}"
                f"{data['jenis']:<15}"
            )

        print("-" * 70)

        print(
            f"Berikutnya: {queue.front()['nama_pemesan']}."
        )

    if not ada_data:
        print("Belum ada waiting list.")