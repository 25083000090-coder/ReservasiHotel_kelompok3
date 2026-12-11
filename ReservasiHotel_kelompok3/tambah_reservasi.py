
from undo import rekam_undo
from datetime import datetime
from riwayat import catat_riwayat
from antrean import cek_slot_tersedia


def tambah_reservasi(daftar_reservasi):
    print("\n=== TAMBAH RESERVASI KAMAR HOTEL ===")

    kode = input("Masukkan kode reservasi: ").strip()

    if len(kode) < 3:
        print("Kode reservasi minimal 3 karakter.")
        return

    for data in daftar_reservasi:
        if data["kode_reservasi"].lower() == kode.lower():
            print("Kode reservasi sudah digunakan.")
            return

    nama = input("Masukkan nama pemesan: ").strip()

    if not nama:
        print("Nama pemesan tidak boleh kosong.")
        return

    jenis_kamar = input(
        "Jenis kamar (Standard/Deluxe/Suite): "
    ).strip().title()

    if jenis_kamar not in ["Standard", "Deluxe", "Suite"]:
        print("Jenis kamar tidak valid.")
        return

    nomor_kamar = input("Masukkan nomor kamar: ").strip()

    if not nomor_kamar:
        print("Nomor kamar tidak boleh kosong.")
        return

    tanggal = input(
        "Masukkan tanggal reservasi (YYYY-MM-DD): "
    ).strip()

    try:
        datetime.strptime(tanggal, "%Y-%m-%d")
    except ValueError:
        print("Format tanggal tidak valid. Gunakan YYYY-MM-DD.")
        return

    # Membuat data reservasi
    reservasi = {
        "kode_reservasi": kode,
        "nama_pemesan": nama,
        "jenis": "Ruangan",
        "detail": f"Kamar {jenis_kamar} nomor {nomor_kamar}",
        "tanggal": tanggal,
        "status": "Aktif"
    }

    # Pemeriksaan ketersediaan slot (Q2)
    tersedia, jumlah, kuota, jumlah_waiting = (
        cek_slot_tersedia(
            daftar_reservasi,
            reservasi["detail"],
            reservasi["tanggal"]
        )
    )

    if not tersedia:

        if jumlah >= kuota:
            print(
                f"Slot {reservasi['detail']} pada "
                f"{tanggal} tidak tersedia "
                f"(terisi {jumlah} dari {kuota}). "
                "Gunakan menu Daftar waiting list."
            )

        else:
            print(
                f"Slot {reservasi['detail']} pada "
                f"{tanggal} tidak tersedia "
                f"(ada {jumlah_waiting} pemesan "
                "di waiting list). "
                "Gunakan menu Daftar waiting list."
            )

        return

    # Menambahkan reservasi ke daftar
    daftar_reservasi.append(reservasi)

    # Mencatat riwayat penambahan reservasi
    ringkasan = (
        f"{reservasi['jenis']}; "
        f"{reservasi['tanggal']}; "
        f"{reservasi['detail']}"
    )

    catat_riwayat(
        "TAMBAH",
        kode,
        nama,
        "-",
        ringkasan
    )

    # Merekam aksi untuk fitur Undo
    rekam_undo(
        "TAMBAH",
        kode,
        "-"
    )

    print(
        f"Reservasi {kode} atas nama {nama} "
        "berhasil ditambahkan."
    )
