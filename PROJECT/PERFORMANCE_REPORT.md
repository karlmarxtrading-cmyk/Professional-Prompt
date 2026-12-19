# Performa lokal

Pengukuran untuk 89164589931f063e904125affa85404188d356f2150708d9436497c8790466d9. Hasil hanya berlaku untuk pengujian halaman lokal dalam profil yang disebutkan.

| Pengukuran beranda | LCP (ms) | CLS | Transfer (byte) |
|---|---:|---:|---:|
| Kunjungan 1 | 2108 | 0.00000 | 296458 |
| Kunjungan 2 | 1928 | 0.00000 | 296458 |
| Kunjungan 3 | 2140 | 0.00000 | 296458 |

LCP median 2108 ms, CLS median 0.00000, transfer maksimum 296458 byte. Batas kontrak berurutan 2.500 ms, 0,1 dan 600.000 byte. Sumber di evidence/browser/performance.json. Kandidat sebelumnya mencatat 2.160 ms, 0 dan 295.811 byte. Kedua putaran terpisah dan dapat dipengaruhi beban mesin.

## Atlas, kunjungan dingin dan berulang

| Bahasa | Cache | Situs | LCP median (ms) | CLS | Transfer (byte) | Permintaan |
|---|---|---|---:|---:|---:|---:|
| id | cold | before | 184 | 0.0143 | 233363 | 12 |
| id | cold | after | 182 | 0.0143 | 234034 | 12 |
| id | revisit | before | 66 | 0.0000 | 0 | 12 |
| id | revisit | after | 66 | 0.0000 | 0 | 12 |
| en | cold | before | 188 | 0.0054 | 231073 | 12 |
| en | cold | after | 190 | 0.0054 | 231744 | 12 |
| en | revisit | before | 80 | 0.0000 | 0 | 12 |
| en | revisit | after | 70 | 0.0000 | 0 | 12 |

Sebanyak 48 pengamatan berselang-seling membandingkan situs dari RELEASE_CANDIDATE (before) dan revisi (after). Lihat evidence/release8/atlas.json dan pengukuran tambahan di evidence/release/performance-after.json. Nilai ini berlaku pada mesin lokal. Belum ada pengujian kapasitas host produksi.
