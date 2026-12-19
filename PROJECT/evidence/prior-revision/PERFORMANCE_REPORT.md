# Performa lokal dan penggunaan sumber daya

Pengukuran dilakukan di Windows-10-10.0.19045-SP0 dengan Chromium 159.0.8154.6. Sumber baseline adalah website yang diekstrak dari RC4. Revisi memakai hash pohon 92686d65d007bcbeb48d03a599076fac67a7c42e9913f5a4652d4665f62945a0.

### Perbandingan halaman

Tiga konteks browser baru untuk tiap rute dan ukuran. Server loopback tanpa pembatasan jaringan buatan. Lebar 390 piksel memakai bahasa Indonesia, 1.366 piksel memakai bahasa Inggris. Tinggi 868 piksel. Pengamatan menunggu font siap dan tambahan 780 ms. CLS menjumlahkan pergeseran tanpa input pengguna dalam jendela pengamatan. Semua nilai tabel merupakan median. Tanda garis berarti rute baru.

| Halaman | Bahasa | LCP RC4 (ms) | LCP revisi (ms) | CLS RC4 | CLS revisi | Byte RC4 | Byte revisi |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| home | id | 384 | 316 | 0.0143 | 0.0143 | 240874 | 254658 |
| home | en | 320 | 392 | 0.0012 | 0.0013 | 240557 | 254359 |
| academy | id | 252 | 204 | 0.0212 | 0.0078 | 170100 | 183875 |
| academy | en | 232 | 200 | 0.0118 | 0.0057 | 170223 | 184016 |
| library | id | 284 | 256 | 0.0001 | 0.0001 | 753303 | 767539 |
| library | en | 248 | 200 | 0.0006 | 0.0009 | 754011 | 768265 |
| find | id | 200 | 164 | 0.4131 | 0.0001 | 874376 | 930266 |
| find | en | 212 | 152 | 0.2070 | 0.0014 | 877187 | 931079 |
| image | id | 360 | 344 | 0.0003 | 0.0003 | 957938 | 957938 |
| image | en | 428 | 356 | 0.0012 | 0.0012 | 1847081 | 1847081 |
| prolabs | id | 188 | 220 | 0.0003 | 0.0003 | 164366 | 177878 |
| prolabs | en | 236 | 192 | 0.0008 | 0.0008 | 164470 | 177985 |
| MC | id | – | 260 | – | 0.0059 | – | 194603 |
| MC | en | – | 264 | – | 0.0210 | – | 193753 |
| MC10 | id | – | 252 | – | 0.0068 | – | 237553 |
| MC10 | en | – | 220 | – | 0.0058 | – | 234640 |
| MC16 | id | – | 196 | – | 0.0009 | – | 198151 |
| MC16 | en | – | 200 | – | 0.0009 | – | 197850 |

Perbaikan paling jelas terjadi pada stabilitas halaman Cari saat daftar hasil muncul. Pemindahan isi berkurang ketika status pemuatan mendapat ruang yang cukup. Penambahan materi juga dapat meningkatkan jumlah byte. Urutan pengukuran dan beban mesin dapat memengaruhi LCP. Data ini tidak mengukur kinerja pengguna di internet.

### Anggaran beranda dengan pembatasan sumber daya

Chromium menggunakan viewport mobile 390 × 844, rasio piksel 3, cache dinonaktifkan, CPU diperlambat 4×, latensi 150 ms, unduh 200.000 byte/detik dan unggah 93.750 byte/detik. Setiap konteks diamati selama dua detik tambahan setelah navigasi.

| Putaran | LCP (ms) | CLS | Transfer (byte) |
| --- | ---: | ---: | ---: |
| 1 | 2356 | 0 | 294474 |
| 2 | 2204 | 0 | 294474 |
| 3 | 2080 | 0 | 294474 |

Median LCP 2204 ms dan CLS 0. Transfer tertinggi 294474 byte. Ketiganya memenuhi batas 2.500 ms, 0,1 dan 600.000 byte.

### Beban terbatas dan pemulihan

Setiap putaran memeriksa respons dan hash 60 permintaan GET dari 20 dokumen lokal. Tidak ada kesimpulan tentang saturasi atau kapasitas publik.

| Klien | Waktu (detik) | Permintaan/detik | Median (ms) | p95 (ms) | Maksimum (ms) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 1.22 | 49.08 | 10.97 | 59.01 | 108.74 |
| 4 | 0.65 | 92.25 | 33.51 | 70.39 | 81.49 |
| 8 | 0.92 | 65.40 | 119.84 | 176.75 | 195.89 |

### Interaksi dan memori

Per halaman, lima kelompok masing-masing 50 perubahan filter. Setelah pembersihan memori paksa di Chromium, bandingkan kelompok pertama dan terakhir. Batas pemeriksaan lokal adalah pertumbuhan heap kurang dari 1 MiB, tambahan paling banyak 5 simpul dan 2 listener. Pengukuran ini tidak menjamin ketiadaan kebocoran dalam sesi panjang.

| Rute | Selisih heap (byte) | Selisih simpul | Selisih listener |
| --- | ---: | ---: | ---: |
| MC10 | 52236 | 0 | 0 |
| MC18 | 29068 | 0 | 0 |
| MC20 | 38324 | 0 | 0 |

Pada 8 sampel lama yang dijalankan ulang dengan CPU 4×, waktu dari Enter sampai callback frame kedua berkisar 15.2–41.7 ms. Ini pengamatan laboratorium dan tidak dapat digunakan sebagai INP lapangan.

Data mentah ada pada evidence/release/performance-before.json, performance-after.json, environment.json, evidence/browser/performance.json dan evidence/final/performance/.

### Dua halaman yang berubah sejak FINAL

Perbandingan langsung terhadap kedua halaman Atlas Metode dari FINAL. Tiga pengamatan loopback per bahasa dan versi. Hash respons HTML acuan dan revisi dicocokkan terhadap daftar perbedaan. Ada tambahan teks dan komponen buka-tutup bawaan.

| Bahasa | LCP FINAL → revisi (ms) | CLS FINAL → revisi | Transfer FINAL → revisi (byte) | Permintaan FINAL → revisi |
| --- | ---: | ---: | ---: | ---: |
| id | 248 → 312 | 0.02177 → 0.01463 | 223535 → 239441 | 14 → 14 |
| en | 240 → 260 | 0.00582 → 0.00523 | 221431 → 237157 | 14 → 14 |

Median LCP lokal meningkat pada dua sampel. Muatan HTML bertambah sekitar 16 KB per rute. Jumlah permintaan tetap dan tidak ada pengambilan video. Hasil ini tidak memisahkan efek konten dari variasi beban mesin. Rincian ada di evidence/revision/performance-atlas-before.json dan performance-atlas-after.json.

