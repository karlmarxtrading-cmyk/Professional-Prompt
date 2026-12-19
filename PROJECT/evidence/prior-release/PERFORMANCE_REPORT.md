# Performa lokal dan penggunaan sumber daya

Pengukuran dilakukan di Windows-10-10.0.19045-SP0 dengan Chromium 159.0.8154.6. Sumber baseline adalah website yang diekstrak dari RC4. Sumber akhir memakai hash pohon 28224e71dc96e326d95b8285cdb69b81caeb3c3edd4938b995d4f3a1704d94cd.

### Perbandingan halaman

Tiga konteks browser baru untuk tiap rute dan ukuran. Server loopback tanpa pembatasan jaringan buatan. Lebar 390 piksel memakai bahasa Indonesia, 1.366 piksel memakai bahasa Inggris. Tinggi 868 piksel. Pengamatan menunggu font siap dan tambahan 780 ms. CLS menjumlahkan pergeseran tanpa input pengguna dalam jendela pengamatan. Semua nilai tabel merupakan median. Tanda garis berarti rute baru.

| Halaman | Bahasa | LCP RC4 (ms) | LCP final (ms) | CLS RC4 | CLS final | Byte RC4 | Byte final |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| home | id | 384 | 192 | 0.0143 | 0.0143 | 240874 | 254658 |
| home | en | 320 | 184 | 0.0012 | 0.0013 | 240557 | 254359 |
| academy | id | 252 | 184 | 0.0212 | 0.0078 | 170100 | 183875 |
| academy | en | 232 | 140 | 0.0118 | 0.0054 | 170223 | 184016 |
| library | id | 284 | 164 | 0.0001 | 0.0001 | 753303 | 767539 |
| library | en | 248 | 188 | 0.0006 | 0.0010 | 754011 | 768265 |
| find | id | 200 | 144 | 0.4131 | 0.0001 | 874376 | 930266 |
| find | en | 212 | 124 | 0.2070 | 0.0014 | 877187 | 931079 |
| image | id | 360 | 224 | 0.0003 | 0.0003 | 957938 | 957938 |
| image | en | 428 | 204 | 0.0012 | 0.0012 | 1847081 | 1847081 |
| prolabs | id | 188 | 132 | 0.0003 | 0.0003 | 164366 | 177878 |
| prolabs | en | 236 | 144 | 0.0008 | 0.0008 | 164470 | 177985 |
| MC | id | – | 176 | – | 0.0059 | – | 194603 |
| MC | en | – | 172 | – | 0.0210 | – | 193753 |
| MC10 | id | – | 156 | – | 0.0068 | – | 237553 |
| MC10 | en | – | 164 | – | 0.0058 | – | 234640 |
| MC16 | id | – | 144 | – | 0.0009 | – | 198151 |
| MC16 | en | – | 156 | – | 0.0012 | – | 197850 |

Perbaikan paling jelas terjadi pada stabilitas halaman Cari saat daftar hasil muncul. Pemindahan isi berkurang ketika status pemuatan mendapat ruang yang cukup. Penambahan materi juga dapat meningkatkan jumlah byte. Urutan pengukuran dan beban mesin dapat memengaruhi LCP. Data ini tidak mengukur kinerja pengguna di internet.

### Anggaran beranda dengan pembatasan sumber daya

Chromium menggunakan viewport mobile 390 × 844, rasio piksel 3, cache dinonaktifkan, CPU diperlambat 4×, latensi 150 ms, unduh 200.000 byte/detik dan unggah 93.750 byte/detik. Setiap konteks diamati selama dua detik tambahan setelah navigasi.

| Putaran | LCP (ms) | CLS | Transfer (byte) |
| --- | ---: | ---: | ---: |
| 1 | 2060 | 0 | 294474 |
| 2 | 1892 | 0 | 294474 |
| 3 | 1936 | 0 | 294474 |

Median LCP 1936 ms dan CLS 0. Transfer tertinggi 294474 byte. Ketiganya memenuhi batas 2.500 ms, 0,1 dan 600.000 byte.

### Beban terbatas dan pemulihan

Setiap putaran memeriksa respons dan hash 60 permintaan GET dari 20 dokumen lokal. Tidak ada kesimpulan tentang saturasi atau kapasitas publik.

| Klien | Waktu (detik) | Permintaan/detik | Median (ms) | p95 (ms) | Maksimum (ms) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 0.43 | 138.44 | 4.75 | 14.59 | 32.43 |
| 4 | 0.20 | 301.28 | 11.62 | 18.32 | 22.07 |
| 8 | 0.48 | 124.48 | 52.97 | 112.84 | 124.37 |

### Interaksi dan memori

Per halaman, lima kelompok masing-masing 50 perubahan filter. Setelah pembersihan memori paksa di Chromium, bandingkan kelompok pertama dan terakhir. Batas pemeriksaan lokal adalah pertumbuhan heap kurang dari 1 MiB, tambahan paling banyak 5 simpul dan 2 listener. Pengukuran ini tidak menjamin ketiadaan kebocoran dalam sesi panjang.

| Rute | Selisih heap (byte) | Selisih simpul | Selisih listener |
| --- | ---: | ---: | ---: |
| MC10 | 53312 | 0 | 0 |
| MC18 | 28960 | 0 | 0 |
| MC20 | 38352 | 0 | 0 |

Pada 8 sampel lama yang dijalankan ulang dengan CPU 4×, waktu dari Enter sampai callback frame kedua berkisar 11.9–31.0 ms. Ini pengamatan laboratorium dan tidak dapat digunakan sebagai INP lapangan.

Data mentah ada pada evidence/release/performance-before.json, performance-after.json, environment.json, evidence/browser/performance.json dan evidence/final/performance/.
