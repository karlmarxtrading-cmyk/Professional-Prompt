# QA revisi FINAL · 14 Desember 2026

**Keputusan lokal** — Situs dapat ditinjau dari server privat. Penerimaan produksi publik tetap **HOLD**. Tidak ada penerbitan, penambahan media belajar, pengunduhan model atau panggilan berbayar.

## Apa yang berubah sejak FINAL

| Pengukuran | FINAL | Revisi |
| --- | ---: | ---: |
| Berkas website | 3.180 | 3.180 |
| HTML / pasang rute ID–EN | 1.772 / 886 | 1.772 / 886 |
| Media pada register lokal | 902 | 902, seluruh hash tetap |
| Latihan keputusan tambahan di Atlas Metode | 0 | 21 pasang |
| Kontrak pembelajaran dengan bukti yang dipertahankan | 159 | 159 |
| NEW-SRC02, antrean berkas | 2.225 | 1.152 |
| NEW-SRC04, bagian terjemahan unik tanpa keputusan | 9.033 | 3.926 |
| Inventaris proyek | 85 PASS, 12 BLOCKED, 3 digantikan | 85 PASS, 12 BLOCKED, 3 digantikan |

Tiga target kuantitas yang digantikan oleh pemilik tetap tercatat FAIL dalam riwayat RC4. Tidak ada gerbang baru yang dinyatakan lulus dalam inventaris proyek. Dua antrean sumber bertumpang tindih dan menggunakan satuan berbeda. Lihat SOURCE_REVIEW.md untuk cakupan dan kekurangan. GO_HOLD.md memerinci semua penghalang.

## Integritas paket dan perubahan terukur

Sumber utama berupa HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_FINAL.zip dengan SHA-256 c4beda74c1bbe80fa21caff17477009e5207ed079c2beb349fe115430f737470. Pembacaan ulang memeriksa 7.180 anggota ZIP dan seluruh 7.179 baris manifes. Bukti pemeriksaan ada di evidence/revision/baseline.json dan diff.json. Sebanyak 883 salinan berkas riwayat yang tercatat di manifes diperiksa kembali pada evidence/prior-release. Di dalamnya tersedia laporan QA sebelum revisi.

Hash pohon website revisi adalah 92686d65d007bcbeb48d03a599076fac67a7c42e9913f5a4652d4665f62945a0. Sebanyak 3.178 berkas identik. Perbedaan hanya ada di methods/index.html dan en/methods/index.html. Pemeriksa menghapus tepat satu salinan dari setiap sisipan yang dihasilkan ulang dalam memori. Kedua halaman asli pulih sampai tingkat byte. Skrip, tampilan dasar, data, proyek, unduhan dan aset situs tidak berubah. Perbandingan RC4 pada evidence/release/integrity.json tetap tersedia terpisah.

## Pengujian ulang

| Kelompok | Hasil terukur | Bukti dalam evidence/ |
| --- | --- | --- |
| Konten dan rute | 1.772 HTML, semua noindex. Pemeriksaan statis tautan, ID dan fragmen. 26.684 ID lama RC4 dipertahankan. | static-results.json, release/integrity.json |
| Alur belajar | 348 kunjungan pada 12 kombinasi layar, bahasa dan tema. Tidak ada galat pada catatan perjalanan. | release/journeys.json |
| Interaksi Masterclass | 80 kunjungan interaktif, 96 pemeriksaan salin dan unduh, alur gagal serta pemulihan. | release/interactions.json, release/early-search.json |
| Tampilan dan akses | 210 pemeriksaan keterbacaan, 84 pemeriksaan axe pada Masterclass, 28 perbandingan visual dengan RC4. | release/readability.json, release/visual.json |
| Keyboard dan sentuh | 18.990 sasaran terjangkau dari 18.990 yang diukur di 324 keadaan. 51 keadaan sentuh. | final/parity/keyboard.json, final/parity/touch.json |
| Atlas Metode | 336 pemeriksaan atas 21 latihan, 16 kombinasi. 42 perpindahan ID–EN dan EN–ID mempertahankan fragmen, parameter, status kontrol dan fokus. | revision/checks.json, revision/navigation.json |
| Mesin browser | Chromium, WebKit dan Firefox. 56 pemeriksaan inti dan 36 pemeriksaan khusus. Firefox memerlukan proses lokal di luar sandbox. | browser/engines.json, release/engines.json, revision/sandbox-checks.json |
| Materi lama | Salin 444 prompt, 20 proyek, 80 pemeriksaan demo dan 80 pemeriksaan laboratorium. | browser/copy-integrity.json, final/tests/projects.json, final/browser/demos.json, final/browser/labs.json |
| Kinerja | Beranda dengan pembatasan, median LCP 2.204 ms, CLS 0 dan 294.474 byte per putaran. Atlas menambah sekitar 16 KB per rute. Median LCP Atlas lokal naik 248 → 312 ms dalam bahasa Indonesia dan 240 → 260 ms dalam bahasa Inggris. | browser/performance.json, revision/performance-atlas-before.json, revision/performance-atlas-after.json |
| Server privat | 25 pengamatan HTTP lokal, tiga kelompok uji beban dan 16 sampel aksesibilitas browser. | release/environment.json |
| Integritas keputusan | 100 gerbang proyek, 8 syarat mutu dan 50 kriteria audit dibandingkan terpisah. 159 pasangan alamat kontrak tetap sama. | revision/gates.csv, release/retained-work-orders.csv |

Satu pemeriksaan menunjukkan keberhasilan hanya dalam lingkup sampelnya. Waktu lokal dipengaruhi beban mesin. Lonjakan waktu muat di Atlas tercatat di PERFORMANCE_REPORT.md. Tidak dilakukan uji penerimaan pengguna, perangkat fisik, penyimakan dengan pembaca layar, persetujuan manusia atas terjemahan atau uji host publik.

## Video dan hak

- Seluruh 90 MP4 dibaca ulang untuk menghitung frame. Empat klip dari 74 klip yang diuji pada laju 2× melaporkan masing-masing satu frame terlewat. Sesudah uji khusus 14 klip, seluruh 74 diputar ulang hingga akhir pada laju 1× tanpa laporan frame terlewat. Semua 74 permintaan Range diperiksa. Lihat final/curated-browser/video.json dan replay.json serta revision/replay-first.json.
- Dalam pemutaran berpasangan pada laju normal, peramban menghitung 48 dan 47 frame untuk V05B dan V34B. Saat diputar sendiri, masing-masing tepat 41 frame, sesuai FFprobe. Penyebab perbedaan penghitung belum dipastikan. Dua rekaman layar juga diuji secara terpisah sampai selesai dengan 203 dan 209 frame. Lihat revision/ffprobe.csv dan revision/frames.json.
- Enam dan delapan klip lainnya diuji pada kecepatan normal dengan perbandingan jumlah frame. Lihat final/final-review/normal-playback.json dan final/rc4/normal-playback.json. Tidak ada klaim bahwa setiap perangkat akan menghasilkan kinerja yang sama.
- Seluruh 902 baris memiliki bukti penggunaan lokal. Kolom public_authorization tetap WITHHELD. Ketentuan suara, musik, sosok, merek dan publikasi ada pada MEDIA_RIGHTS_REGISTER.csv. Ringkasan per kategori ada di revision/rights.csv.

## Cara menilai bukti

Hasil uji utama dipautkan oleh evidence/release/verified-results.csv dan pemeriksaan revisi oleh evidence/revision/checksums.csv. commands.json di evidence/release berisi catatan pelaksanaan terpilih untuk pengulangan yang selesai, dengan waktu UTC dan jalur kerja yang dinormalisasi. Catatan masalah dan uji ulang dipisah pada DEFECT_REGISTER.csv. Berkas pilot, tangkapan sebelum perbaikan dan hasil sandbox disimpan untuk diagnosis. Periksa label versi atau hash situs sebelum memakai hasil mentah. Data lama dalam evidence/rc4, evidence/prior-release dan bukti akuisisi tidak dijadikan hasil pengujian baru.

Kandidat di evidence/release/clean-install.json dibangun ulang setelah ekstraksi dan melewati 58 kunjungan. Salinan smoke.json berasal dari pengamatan yang sama. Hash dan jumlah anggota kandidat mendahului dokumen penutup. Proses qa/package.py final mengulang pemeriksaan CRC, setiap hash anggota, kelengkapan indeks, rebuild seluruh situs dan 58 kunjungan atas paket yang disegel. Nama akhir diberikan hanya sesudah pemeriksaan berhasil. Hash ZIP akhir dilaporkan terpisah untuk menghindari rujukan melingkar. Instruksi pengulangan ada pada README_DEPLOY.md.
