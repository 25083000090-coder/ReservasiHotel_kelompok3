
from tambah_reservasi import tambah_reservasi
from tampilkan_reservasi import tampilkan_reservasi
from cari_reservasi import cari_reservasi
from update_reservasi import update_reservasi
from filter_reservasi import filter_reservasi
from hapus_reservasi import hapus_reservasi

# Mengimpor fungsi riwayat
from riwayat import (
    tampilkan_seluruh_riwayat,
    cari_riwayat,
    tampilkan_riwayat_terbaru
)

# Mengimpor fungsi Undo
from undo import undo_aksi, lihat_aksi_terakhir

# Mengimpor fungsi Waiting List
from waiting_list import (
    daftar_waiting_list,
    naikkan_waiting_list,
    tampilkan_waiting_list
)


def menu_uji_coba():
    daftar_reservasi = []

    while True:
        print("\n" + "=" * 50)
        print("           SISTEM RESERVASI HOTEL")
        print("=" * 50)

        print("1. Tambah Reservasi")
        print("2. Tampilkan Reservasi")
        print("3. Cari Reservasi")
        print("4. Update Reservasi")
        print("5. Filter Reservasi")
        print("6. Hapus Reservasi")

        print("-" * 50)

        print("7. Seluruh Riwayat Reservasi")
        print("8. Cari Riwayat Berdasarkan Kode")
        print("9. Tampilkan N Riwayat Terbaru")

        print("-" * 50)

        print("10. Undo Aksi Terakhir")
        print("11. Lihat Aksi Terakhir")

        print("-" * 50)

        print("12. Daftar Waiting List")
        print("13. Naikkan dari Waiting List")
        print("14. Lihat Waiting List")

        print("-" * 50)

        print("0. Keluar")
        print("=" * 50)

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tambah_reservasi(daftar_reservasi)

        elif pilihan == "2":
            tampilkan_reservasi(daftar_reservasi)

        elif pilihan == "3":
            cari_reservasi(daftar_reservasi)

        elif pilihan == "4":
            update_reservasi(daftar_reservasi)

        elif pilihan == "5":
            filter_reservasi(daftar_reservasi)

        elif pilihan == "6":
            hapus_reservasi(daftar_reservasi)

        elif pilihan == "7":
            tampilkan_seluruh_riwayat()

        elif pilihan == "8":
            cari_riwayat()

        elif pilihan == "9":
            tampilkan_riwayat_terbaru()

        elif pilihan == "10":
            undo_aksi(daftar_reservasi)

        elif pilihan == "11":
            lihat_aksi_terakhir()

        elif pilihan == "12":
            daftar_waiting_list(daftar_reservasi)

        elif pilihan == "13":
            naikkan_waiting_list(daftar_reservasi)

        elif pilihan == "14":
            tampilkan_waiting_list(daftar_reservasi)

        elif pilihan == "0":
            print("\nUji coba selesai.")
            break

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    menu_uji_coba()
