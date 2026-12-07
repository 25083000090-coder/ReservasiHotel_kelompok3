# SISTEM RESERVASI HOTEL — KELOMPOK 3

## 1. Nama Sistem dan Anggota Kelompok

**Nama Sistem:** Sistem Reservasi Hotel  
**Bahasa Pemrograman:** Python  
**Interface:** Command Line Interface (CLI)  
**Mata Kuliah:** Algoritma dan Struktur Data

### Anggota Kelompok

| No. | Nama Anggota | NIM | Tugas |
|---|---|---|---|
| 1 | Christiana Hilarius C. | 250830000090 | Ketua, fitur cari dan filter reservasi |
| 2 | Siti Sintia | 25083000085 | Fitur tambah reservasi dan integrasi |
| 3 | Dhiha Hermalia Putri | 25083000107 | Fitur update dan hapus reservasi |
| 4 | Fahrul Wahid Sobirin | 230830000091 | Fitur tampilkan semua reservasi dan laporan UTS |

## 2. Deskripsi Sistem

Sistem Reservasi Hotel merupakan program berbasis Python yang digunakan untuk mengelola data reservasi kamar hotel melalui terminal. Program ini dibuat untuk membantu proses pengelolaan reservasi, mulai dari penambahan data, pencarian, pembaruan, penyaringan, hingga penghapusan data reservasi.

Pengembangan sistem dilakukan secara bertahap sesuai dengan Brief Project dan Addendum 2, Addendum 3, serta Addendum 4 pada mata kuliah Algoritma dan Struktur Data.

Pada Tahap 1, data reservasi dikelola menggunakan konsep **Array of Struct**, yang diterapkan dalam Python menggunakan `list` dan `dictionary`. Selanjutnya, pada tahap pengembangan berikutnya, program dilengkapi dengan struktur data Doubly Linked List untuk menyimpan riwayat reservasi, Stack untuk proses Undo, dan Queue untuk mengelola Waiting List.

Setiap data reservasi memiliki atribut berupa kode reservasi, nama pemesan, jenis reservasi, detail reservasi, tanggal, dan status reservasi.

## 3. Fitur yang Sudah Diimplementasikan

### A. Tahap 1 — Pengelolaan Data Reservasi

Tahap pertama berfokus pada pengelolaan data reservasi menggunakan struktur data List dan Dictionary.

Fitur yang tersedia:

1. **Tambah Reservasi**  
   Menambahkan data reservasi baru dengan memasukkan kode reservasi, nama pemesan, jenis, detail, tanggal, dan status.

2. **Tampilkan Semua Reservasi**  
   Menampilkan seluruh data reservasi dalam bentuk tabel.

3. **Cari Reservasi**  
   Mencari data reservasi berdasarkan kode reservasi atau nama pemesan sesuai implementasi program.

4. **Update Reservasi**  
   Memperbarui status reservasi.

5. **Filter Reservasi**  
   Menyaring data reservasi berdasarkan status, seperti Aktif, Selesai, atau Dibatalkan.

6. **Hapus Reservasi**  
   Menghapus data reservasi berdasarkan kode reservasi.

### B. Addendum 2 — Riwayat Reservasi dengan Doubly Linked List

Pada Addendum 2, program dikembangkan dengan menambahkan fitur pencatatan riwayat aktivitas reservasi menggunakan struktur data **Doubly Linked List**.

Doubly Linked List digunakan agar setiap catatan riwayat dapat terhubung dengan data sebelumnya dan data berikutnya.

Fitur yang tersedia:

1. **Mencatat Riwayat Aktivitas**  
   Mencatat aktivitas yang terjadi pada data reservasi, seperti penambahan, perubahan, dan penghapusan.

2. **Menampilkan Seluruh Riwayat Reservasi**  
   Menampilkan catatan aktivitas yang telah tersimpan.

3. **Mencari Riwayat Berdasarkan Kode**  
   Mencari catatan riwayat berdasarkan kode reservasi.

4. **Menampilkan N Riwayat Terbaru**  
   Menampilkan sejumlah riwayat terbaru sesuai jumlah yang dimasukkan pengguna.

Setiap catatan riwayat menyimpan informasi aktivitas, kode reservasi, nama pemesan, data sebelum perubahan, data sesudah perubahan, serta nomor urut riwayat sesuai implementasi program.

### C. Addendum 3 — Undo dengan Stack

Pada Addendum 3, program dikembangkan dengan menambahkan fitur **Undo** menggunakan struktur data Stack.

Stack menerapkan prinsip LIFO (*Last In, First Out*), yaitu aktivitas terakhir yang dilakukan akan menjadi aktivitas pertama yang dibatalkan.

Fitur yang tersedia:

1. **Merekam Aksi yang Dapat Di-Undo**  
   Menyimpan informasi aksi yang dilakukan pada data reservasi.

2. **Undo Aksi Terakhir**  
   Membatalkan aksi terakhir yang masih dapat dikembalikan.

3. **Melihat Aksi Terakhir**  
   Menampilkan informasi aktivitas terakhir yang tersimpan dalam Stack.

4. **Mengelola Riwayat Undo**  
   Menggunakan operasi Stack seperti `push()`, `pop()`, `peek()`, `is_empty()`, dan `size()`.

Undo diterapkan pada aksi penambahan, perubahan status, dan penghapusan reservasi sesuai ketentuan program.

### D. Addendum 4 — Waiting List dengan Queue

Pada Addendum 4, program dikembangkan dengan menambahkan fitur Waiting List menggunakan struktur data **Queue**.

Queue menerapkan prinsip FIFO (*First In, First Out*), yaitu pemesan yang lebih dahulu masuk ke antrean akan mendapatkan kesempatan lebih dahulu ketika kamar tersedia.

Fitur yang tersedia:

1. **Struktur Data Queue**  
   Menggunakan class `Queue` dengan operasi `enqueue()`, `dequeue()`, `front()`, `is_empty()`, `size()`, dan `to_list()`.

2. **Pemeriksaan Ketersediaan Slot**  
   Memeriksa ketersediaan kamar berdasarkan kombinasi detail kamar dan tanggal reservasi.

3. **Daftar Waiting List**  
   Memasukkan pemesan ke dalam antrean apabila slot sudah penuh atau sudah memiliki antrean.

4. **Naikkan dari Waiting List**  
   Memproses pemesan terdepan untuk menjadi reservasi aktif ketika slot kamar sudah tersedia.

5. **Pencatatan Riwayat dan Pengosongan Stack Undo**  
   Mencatat keberhasilan kenaikan antrean dengan aksi `WAITING_NAIK` dan mengosongkan Stack Undo setelah proses kenaikan berhasil.

6. **Lihat Waiting List**  
   Menampilkan seluruh antrean berdasarkan slot kamar dan tanggal, termasuk posisi, nomor Waiting, nama pemesan, jenis, dan pemesan berikutnya.

#### Ketentuan Waiting List

- Kapasitas setiap slot menggunakan nilai `KUOTA_SLOT = 1`.
- Slot ditentukan berdasarkan kombinasi detail kamar dan tanggal.
- Reservasi berstatus Aktif dan Selesai dihitung mengisi kuota.
- Reservasi berstatus Dibatalkan tidak dihitung mengisi kuota.
- Pemesan yang masuk lebih dahulu diproses lebih dahulu.
- Pemesan tidak dapat dinaikkan jika kamar masih penuh.
- Pilihan `n` mempertahankan pemesan di posisi terdepan.
- Pilihan `t` mengeluarkan pemesan terdepan dari antrean tanpa membuat reservasi baru.
- Kenaikan yang berhasil menghasilkan reservasi baru dengan status Aktif.

## 4. Struktur Data yang Digunakan

| Struktur Data | Penerapan dalam Program |
|---|---|
| List | Menyimpan kumpulan data reservasi |
| Dictionary | Menyimpan atribut setiap data reservasi |
| Doubly Linked List | Menyimpan dan menghubungkan riwayat aktivitas reservasi |
| Stack | Mengelola pembatalan aksi terakhir atau Undo |
| Queue | Mengelola antrean Waiting List berdasarkan prinsip FIFO |

## 5. Struktur File Program

```text
ReservasiHotel_kelompok3/
│
├── main.py
├── tambah_reservasi.py
├── tampilkan_reservasi.py
├── cari_reservasi.py
├── update_reservasi.py
├── filter_reservasi.py
├── hapus_reservasi.py
├── riwayat.py
├── undo.py
├── antrean.py
├── waiting_list.py
├── README.md
└── .gitignore
```

**Keterangan:**

- `main.py`: Menampilkan menu utama dan menghubungkan seluruh fitur program.
- `tambah_reservasi.py`: Mengelola penambahan data reservasi dan pemeriksaan ketersediaan slot.
- `tampilkan_reservasi.py`: Menampilkan seluruh data reservasi.
- `cari_reservasi.py`: Mengelola pencarian data reservasi.
- `update_reservasi.py`: Mengelola perubahan status reservasi.
- `filter_reservasi.py`: Mengelola penyaringan data reservasi.
- `hapus_reservasi.py`: Mengelola penghapusan data reservasi.
- `riwayat.py`: Mengelola pencatatan dan penampilan riwayat menggunakan Doubly Linked List.
- `undo.py`: Mengelola proses Undo menggunakan Stack.
- `antrean.py`: Berisi class Queue, pengelolaan antrean, dan pemeriksaan slot.
- `waiting_list.py`: Mengelola pendaftaran, kenaikan, dan penampilan Waiting List.

## 6. Menu Program

Menu utama program terdiri dari:

| Nomor | Menu |
|---|---|
| 1 | Tambah Reservasi |
| 2 | Tampilkan Reservasi |
| 3 | Cari Reservasi |
| 4 | Update Reservasi |
| 5 | Filter Reservasi |
| 6 | Hapus Reservasi |
| 7 | Seluruh Riwayat Reservasi |
| 8 | Cari Riwayat Berdasarkan Kode |
| 9 | Tampilkan N Riwayat Terbaru |
| 10 | Undo Aksi Terakhir |
| 11 | Lihat Aksi Terakhir |
| 12 | Daftar Waiting List |
| 13 | Naikkan dari Waiting List |
| 14 | Lihat Waiting List |
| 0 | Keluar |

## 7. Cara Menjalankan Program

### Persyaratan

- Python sudah terpasang pada komputer.
- Visual Studio Code atau editor kode lainnya.
- Repository proyek sudah diunduh atau di-clone dari GitHub.

### Langkah Menjalankan Program

**1. Clone repository**

```bash
git clone https://github.com/25083000090-coder/ReservasiHotel_kelompok3.git
```

**2. Masuk ke folder repository**

```bash
cd ReservasiHotel_kelompok3
```

**3. Jalankan program utama**

```bash
python main.py
```

Setelah program dijalankan, menu utama Sistem Reservasi Hotel akan ditampilkan pada terminal. Pengguna dapat memilih nomor menu sesuai fitur yang ingin digunakan.

## 8. Pembagian Tugas dan Pengelolaan Branch

Setiap anggota kelompok mengerjakan fitur sesuai pembagian tugas menggunakan branch masing-masing. Penggunaan branch bertujuan agar pengerjaan fitur lebih terstruktur dan perubahan kode dapat diperiksa sebelum digabungkan.



Pengembangan Addendum 2, Addendum 3, dan Addendum 4 dilakukan dengan mengintegrasikan fitur riwayat, Undo, dan Waiting List ke dalam program utama. Riwayat kontribusi pengembangan dapat dilihat melalui commit history repository GitHub.

### Alur Kolaborasi Git dan GitHub

1. Setiap anggota mengerjakan fitur pada branch masing-masing.
2. Perubahan kode disimpan menggunakan `git add` dan `git commit`.
3. Perubahan dikirim ke GitHub menggunakan `git push`.
4. Pull Request (PR) dibuat untuk mengajukan penggabungan perubahan ke branch tujuan.
5. Perubahan diperiksa sebelum digabungkan ke branch `develop`.
6. Branch `develop` digunakan sebagai branch integrasi untuk menggabungkan fitur yang sudah selesai.
7. Setelah seluruh fitur selesai diperiksa dan diuji, perubahan dari `develop` dapat digabungkan ke `main`.

## 9. Pengujian Program

Pengujian dilakukan untuk memastikan setiap fitur dapat berjalan sesuai dengan kebutuhan program.

Pengujian meliputi:

- Penambahan, penampilan, pencarian, pembaruan, penyaringan, dan penghapusan reservasi.
- Pencatatan serta pencarian riwayat reservasi.
- Penampilan sejumlah riwayat terbaru.
- Pembatalan aksi terakhir menggunakan Stack Undo.
- Pemeriksaan ketersediaan slot kamar berdasarkan tanggal.
- Penolakan reservasi ketika slot sudah penuh.
- Pendaftaran dan penampilan Waiting List.
- Penerapan urutan FIFO pada antrean.
- Proses menaikkan pemesan menjadi reservasi aktif.
- Pemeriksaan riwayat `WAITING_NAIK` dan pengosongan Stack Undo setelah kenaikan berhasil.

Hasil pengujian dilakukan melalui terminal menggunakan program utama `python main.py`.

## 10. Kesimpulan

Pengembangan Sistem Reservasi Hotel dilakukan secara bertahap dari Tahap 1 sampai Addendum 4. Pada tahap awal, program menyediakan fitur pengelolaan data reservasi menggunakan List dan Dictionary. Selanjutnya, Doubly Linked List digunakan untuk mengelola riwayat aktivitas, Stack digunakan untuk proses Undo, dan Queue digunakan untuk mengelola Waiting List.

Dengan penambahan fitur Waiting List, sistem tidak hanya dapat mengelola data reservasi, tetapi juga mengatur antrean pemesan ketika kamar sudah penuh. Penerapan prinsip FIFO membantu memastikan pemesan yang lebih dahulu masuk antrean mendapatkan kesempatan lebih dahulu ketika kamar tersedia.

Melalui proyek ini, kelompok menerapkan beberapa konsep struktur data dan mengembangkan program secara bertahap menggunakan Python serta GitHub sebagai media kolaborasi.

---

**Repository:** [ReservasiHotel_kelompok3](https://github.com/25083000090-coder/ReservasiHotel_kelompok3)

**Proyek Mata Kuliah Algoritma dan Struktur Data**  
**Sistem Informasi — FTI Unmer Malang**  
**Tahun Akademik 2026/2027**