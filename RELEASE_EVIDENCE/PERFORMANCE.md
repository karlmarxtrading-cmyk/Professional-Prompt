# Performa lokal / Local performance

ID · Chrome lokal dengan server asli, dua port loopback pada komputer dan versi browser yang sama. Lebar 390 ID dengan sentuhan dan 1440 EN. CPU dan jaringan tanpa pembatasan tambahan. Gerak dikurangi. Buka konteks baru, kemudian navigasi ulang di konteks yang sama. Cache hangat di sini berarti pengulangan, tanpa jaminan setiap berkas masuk cache. Pengukuran awal BASELINE/perf beririsan dengan audit berkas. Untuk keputusan, ukur ulang kedua situs bergantian pada jalur yang sama. Tidak ada pembuangan pencilan. Lihat medians.json untuk jumlah ulangan dan rentang. Bandingkan SX dengan MC, M01 dengan bab biasa atau MC10 yang interaktif, dan register G dengan MC10. Halaman image adalah HTML lama terbesar. SX-systems adalah HTML baru terbesar.

EN · Original preview on the same host and Chrome version. Fresh context followed by repeat navigation. No artificial CPU or network limits. Reduced motion. Initial BASELINE/perf measurements overlapped with file audits and remain separate. The decision series uses alternating baseline and candidate visits for each matched path. Ranges and repeats are in medians.json. Compare SX to MC and use MC10 for the chapter and gate register. Image and SX-systems cover the largest old and new HTML pages.

LCP and CLS are local PerformanceObserver readings before the action, after load, font readiness and 300 ms settling. Body is the sum of encodedBodySize from Resource and Navigation Timing. It may include cached resources. Actual transferSize appears separately in the CSV. Interaction proxies measure a locale change through page load, G33 input through first matching frame, or a disclosure through the second animation frame. No field CWV or INP claim. / Ukuran badan respons bisa mencakup aset cache. Transfer aktual ada di CSV. Proksi interaksi mengukur pergantian bahasa hingga load, masukan G33 hingga hasil, atau pembukaan panel hingga bingkai kedua. Tidak ada pengukuran lapangan.

| Halaman · lebar · cache / Page · width · cache | n per site | Asal / Before LCP · CLS · action | Kandidat / After LCP · CLS · action | KiB · requests before | KiB · requests after |
|---|---:|---|---|---|---|
| home 390 cold | 18 | 388.0 / 0.01 / 110.0 | 396.0 / 0.0 / 118.0 | 229.5 · 19 | 229.9 · 19 |
| home 390 warm | 18 | 110.0 / 0.0 / 111.5 | 110.0 / 0.0 / 114.5 | 229.5 · 19 | 229.9 · 19 |
| MC 390 cold | 4 | 394.0 / 0.01 / 136.0 | 382.0 / 0.01 / 137.0 | 189.6 · 16 | 190.0 · 16 |
| MC 390 warm | 4 | 84.0 / 0.0 / 125.0 | 86.0 / 0.0 / 128.0 | 189.6 · 16 | 190.0 · 16 |
| MC10 390 cold | 18 | 332.0 / 0.01 / 16.05 | 368.0 / 0.01 / 16.6 | 232.1 · 16 | 232.6 · 16 |
| MC10 390 warm | 18 | 176.0 / 0.0 / 9.6 | 204.0 / 0.0 / 9.15 | 232.1 · 16 | 232.6 · 16 |
| image 390 cold | 9 | 464 / 0.0 / 29.8 | 420 / 0.0 / 27.4 | 541.6 · 20 | 541.9 · 20 |
| image 390 warm | 9 | 124 / 0 / 14.5 | 120 / 0 / 14.8 | 541.6 · 20 | 541.9 · 20 |
| find 390 cold | 4 | 274.0 / 0.0 / 128.05 | 280.0 / 0.0 / 125.9 | 907.0 · 20 | 933.8 · 20 |
| find 390 warm | 4 | 90.0 / 0.0 / 126.95 | 76.0 / 0.0 / 126.3 | 907.0 · 20 | 933.8 · 20 |
| SX 390 cold | 4 | — | 378.0 / 0.02 / 155.5 | — | 197.9 · 16 |
| SX 390 warm | 4 | — | 106.0 / 0.0 / 143.5 | — | 197.9 · 16 |
| SX-M01 390 cold | 4 | — | 578.0 / 0.0 / 12.2 | — | 177.6 · 15 |
| SX-M01 390 warm | 4 | — | 94.0 / 0.0 / 11.75 | — | 177.6 · 15 |
| SX-G 390 cold | 4 | — | 458.0 / 0.0 / 10.05 | — | 187.8 · 15 |
| SX-G 390 warm | 4 | — | 128.0 / 0.0 / 11.45 | — | 187.8 · 15 |
| SX-systems 390 cold | 4 | — | 480.0 / 0.0 / 12.05 | — | 203.7 · 15 |
| SX-systems 390 warm | 4 | — | 124.0 / 0.0 / 9.9 | — | 203.7 · 15 |
| home 1440 cold | 9 | 444 / 0.0 / 201 | 412 / 0.0 / 194 | 246.8 · 20 | 247.3 · 20 |
| home 1440 warm | 9 | 120 / 0 / 165 | 112 / 0 / 156 | 246.8 · 20 | 247.3 · 20 |
| MC 1440 cold | 4 | 354.0 / 0.02 / 173.5 | 364.0 / 0.02 / 165.5 | 188.8 · 16 | 189.2 · 16 |
| MC 1440 warm | 4 | 88.0 / 0.0 / 152.0 | 92.0 / 0.0 / 146.5 | 188.8 · 16 | 189.2 · 16 |
| MC10 1440 cold | 9 | 396 / 0.01 / 10.6 | 364 / 0.01 / 10.4 | 229.3 · 16 | 229.7 · 16 |
| MC10 1440 warm | 9 | 180 / 0 / 11 | 184 / 0 / 9.4 | 229.3 · 16 | 229.7 · 16 |
| image 1440 cold | 9 | 464 / 0.0 / 27.3 | 492 / 0.0 / 31.9 | 728.9 · 24 | 729.2 · 24 |
| image 1440 warm | 9 | 124 / 0 / 18.2 | 116 / 0 / 18.9 | 728.9 · 24 | 729.2 · 24 |
| find 1440 cold | 4 | 330.0 / 0.0 / 127.2 | 302.0 / 0.0 / 126.3 | 907.7 · 20 | 935.0 · 20 |
| find 1440 warm | 4 | 86.0 / 0.0 / 124.8 | 76.0 / 0.0 / 126.0 | 907.7 · 20 | 935.0 · 20 |
| SX 1440 cold | 4 | — | 444.0 / 0.01 / 191.0 | — | 197.8 · 16 |
| SX 1440 warm | 4 | — | 106.0 / 0.0 / 188.0 | — | 197.8 · 16 |
| SX-M01 1440 cold | 4 | — | 456.0 / 0.01 / 9.95 | — | 176.9 · 15 |
| SX-M01 1440 warm | 4 | — | 84.0 / 0.0 / 9.75 | — | 176.9 · 15 |
| SX-G 1440 cold | 4 | — | 472.0 / 0.0 / 9.55 | — | 188.1 · 15 |
| SX-G 1440 warm | 4 | — | 116.0 / 0.0 / 9.7 | — | 188.1 · 15 |
| SX-systems 1440 cold | 4 | — | 478.0 / 0.02 / 10.65 | — | 201.8 · 15 |
| SX-systems 1440 warm | 4 | — | 120.0 / 0.0 / 10.15 | — | 201.8 · 15 |

## Penilaian / Assessment

ID · Median LCP dingin beranda 390 naik 388 → 396 ms, sedangkan 1440 turun 444 → 412 ms. Bab 10 pada 390 naik 332 → 368 ms dan studio gambar 1440 naik 464 → 492 ms. Jumlah permintaan median tetap. Perbedaan tidak konsisten antarulangan. Pada 16 kunjungan ulang terpisah dengan cache yang dipertahankan, LCP bab 10 justru 254 → 210 ms dan beranda 100 → 96 ms. Hasil ini tidak menjamin setiap kunjungan lebih cepat. Median LCP rute baru 378–578 ms saat dingin, CLS ≤0,02 setelah pembulatan dan proksi interaksi ≤191 ms. Indeks pencarian global bertambah sekitar 27 KiB. Indeks isi per bahasa 121–130 KiB hanya diminta ketika pencarian peta digunakan.

EN · Cold home LCP medians changed from 388 to 396 ms at 390 and 444 to 412 ms at 1440. Mobile chapter 10 rose from 332 to 368 ms and the desktop image studio from 464 to 492 ms. Median request counts held steady. Direction varied across repeats. A separate 16-repeat warm-cache check reversed the chapter result, 254 to 210 ms, with home at 100 to 96 ms. Individual visits can still be slower. New-route cold medians were 378–578 ms LCP, rounded CLS ≤0.02 and interaction proxies ≤191 ms. Global search grew by about 27 KiB. Map content search loads a 121–130 KiB locale index only on demand.


### Putaran / Series

ID · Ada 416 navigasi dalam perbandingan utama. Empat sesi per kombinasi, ditambah lima sesi pada home, image dan MC10. Untuk menyelidiki variasi di 390, tambahkan sembilan pasangan pada port yang sama untuk home dan MC10, ganti akar di antara konteks browser baru, dan pastikan penanda versi ada atau tidak sesuai situs. Jumlah per baris sama pada kedua situs. Kunjungan awal saat M01 ada terpisah di CSV. Pengamatan tambahan stability.json memakai konteks tetap per situs, satu pemanasan bernomor nol dan 16 pengulangan per halaman per situs dalam urutan acak berbenih tetap. Hasilnya dilaporkan terpisah dari median utama.

EN · The comparison includes 416 navigations. Each combination has four sessions plus five more for home, image and MC10. Nine additional paired sessions for 390 home and MC10 shared one origin, changing the server root between fresh contexts and asserting which site was loaded. Sample counts match within rows. Initial M01 runs remain separate in the CSV. A separate stability.json experiment used persistent contexts with one priming visit numbered zero and 16 warm repeats per site and route in seeded random order. Its measurements are outside the main medians.

- paired.json · 224, additional.json · 100, desktop.json · 20, confirm.json · 72.
- stability.json · 68, including 4 priming visits. In this test the MC10 paragraph was the same LCP target. / Paragraf LCP bab 10 tetap sama dalam uji ini.
- M01 BASELINE/perf.json · 60.
- Saat pengukuran tambahan, beberapa observasi tidak mengembalikan LCP atau mengalami timeout. Simpan log percobaan dan ulangi blok berpasangan yang tidak selesai. Jika pengamat belum mengirim hasil, tunggu secara terbatas sesudah 300 ms tanpa mengubah nilai startTime. / Supplemental attempts without LCP or with a timeout are preserved in LOGS/repeat.log, LOGS/confirm*.log and LOGS/desktop.log. Incomplete pairs were rerun. Supplemental probes allow bounded extra waiting for an observer entry after 300 ms without altering the measured startTime.
- MC10 390 cold · median selisih per pasangan / median paired difference +12 ms, 10 of 18 slower. Image 1440 cold · 6 of 9 slower, paired interaction median +1.7 ms. MC10 390 warm · main median 176 → 204 ms, separate steady series 254 → 210 ms. Home 390 language-to-load · cold proxy 110 → 118 ms, steady 93.5 → 95 ms. Cold desktop home proxy 201 → 194 ms. Website local load and interaction variance remains material. These observations cannot exclude small costs or predict slower devices.
- Konten tambahan terisolasi pada 100 halaman, indeks global dan tautan pintasan. Tambahan CSS sempit berlaku di shell lama. Tidak ada skrip SX atau indeks isi SX yang diminta beranda. / New material lives on 100 pages, with global search entries and short discovery links. The narrow-screen CSS applies in the shared shell. Home requests neither SX scripts nor the dedicated map index.
