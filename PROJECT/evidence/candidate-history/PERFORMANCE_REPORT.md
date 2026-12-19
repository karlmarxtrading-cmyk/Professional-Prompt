# Performa lokal

Kandidat fa30417d4153f482fa63db3e1ee80915efd4e21e0cf0d205a607b5526009ac78. Sistem Windows-10-10.0.19045-SP0, Chromium 159.0.8154.6. Detail tiga kunjungan dingin terpisah ke beranda ada di evidence/browser/performance.json. LCP median 2160 ms, CLS median 0.00000, transfer maksimum 295,811 byte. Batas kontrak masing-masing 2.500 ms, 0,1 dan 600.000 byte. Lihat pengukuran tambahan 18 kombinasi halaman dan bahasa di evidence/release/performance-after.json.

## Atlas sebelum dan sesudah

Pembacaan innerText pada 36 kartu meminta teks berlayout saat pemuatan. Pemeriksaan akses pada sesi terpisah mencatat 36 pembacaan awal di versi lama dan nol setelah perubahan. Pencarian kini membaca textContent setelah masukan pertama yang berisi teks. Penanganan pageshow dibatasi pada pemulihan riwayat. Dua sumber daya yang tidak dipakai di Atlas, demos.css dan academy.js, tidak lagi dimuat di kedua bahasa. Seluruh 36 kartu dan 21 latihan tetap tersedia. Uji diagnostik membandingkan indeks hasil lima kueri, termasuk hasil kosong dan reset.

Untuk setiap bahasa, ukur enam rangkaian berpasangan. Urutan awal dan akhir berselang-seling. Setiap konteks baru melakukan satu kunjungan dingin dan satu kunjungan ulang pada server HTTP lokal. Lebar 390 untuk ID dan 1.366 untuk EN. Timings dalam milidetik. Pengamatan menunggu font dan 800 ms. Pengukuran CDP tiap navigasi dan semua permintaan tersedia dalam evidence/release7/atlas.json. Kunjungan ulang belum tentu dilayani cache.

| Bahasa | Kondisi | Situs | LCP | CLS | Byte | Permintaan | DOM | Skrip | Layout | Hitung gaya | Blok >50 ms |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| id | cold | before | 720 | 0.0143 | 239441 | 14 | 1279 | 14.6 | 318.7 | 75.3 | 0.0 |
| id | cold | after | 668 | 0.0143 | 233363 | 12 | 1277 | 8.9 | 315.4 | 75.9 | 0.0 |
| id | revisit | before | 192 | 0.0000 | 0 | 14 | 1279 | 8.6 | 55.0 | 29.9 | 1.0 |
| id | revisit | after | 168 | 0.0052 | 0 | 12 | 1277 | 3.1 | 39.8 | 30.7 | 0.0 |
| en | cold | before | 882 | 0.0051 | 237157 | 14 | 1279 | 13.1 | 336.0 | 80.8 | 0.0 |
| en | cold | after | 732 | 0.0051 | 231073 | 12 | 1277 | 11.5 | 343.8 | 71.4 | 0.0 |
| en | revisit | before | 150 | 0.0000 | 0 | 14 | 1279 | 7.1 | 34.2 | 22.8 | 0.0 |
| en | revisit | after | 150 | 0.0000 | 0 | 12 | 1277 | 2.7 | 25.4 | 19.7 | 0.0 |

Perubahan dingin ID menghasilkan selisih LCP -52 ms dan transfer -6078 byte. Selisih positif berarti kenaikan.

Perubahan dingin EN menghasilkan selisih LCP -150 ms dan transfer -6084 byte. Selisih positif berarti kenaikan.
\nSaat tes lain aktif, tiga pengukuran awal memberi LCP 2.800, 3.608 dan 2.520 ms, melampaui batas. Keduanya dipertahankan di evidence/release7/interim/home-under-load*.json. Pengukuran terakhir memakai parameter kontrak yang sama. Interpretasikan hasil beserta variasi beban mesin.

Tidak ada permintaan MP4 otomatis pada sampel Atlas dan pengujian awal galeri. Pengukuran loopback dapat dipengaruhi penjadwalan CPU, sistem berkas, cache dan proses browser. Pengurangan pembacaan teks dan permintaan dapat diperiksa langsung. Pengaruh masing-masing perubahan terhadap LCP historis tidak dapat dipisahkan secara pasti.

Web root berisi 3180 berkas dengan ukuran 148,982,353 byte. Berkas terbesar field/VID017.mp4 berukuran 6,551,222 byte. Batas unggah, biaya dan kapasitas layanan produksi menunggu persetujuan host. Hasil lokal tidak memberi jaminan kapasitas produksi.
