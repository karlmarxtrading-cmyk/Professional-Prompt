# Jago Prompt Professional Academy · RC4

**HOLD untuk produksi dan publikasi.** Paket lokal ini berisi 1.730 halaman dalam bahasa Indonesia dan Inggris. Situs dapat dipakai untuk belajar dan diuji dari komputer sendiri. Belum ada deployment, uji domain, persetujuan penggunaan merek atau izin pengindeksan.

## Hasil pemeriksaan per 14 Desember 2026

| Kelompok | PASS | FAIL | BLOCKED |
| --- | ---: | ---: | ---: |
| Teknis | 49 | 0 | 1 |
| Produk | 36 | 3 | 5 |
| Publikasi | 0 | 0 | 6 |
| Total | 85 | 3 | 12 |

Arsip kandidat telah diekstrak dan dibangun ulang. Arsip penyerahan juga harus lolos uji yang sama sebelum dipindahkan ke nama akhir. Status berkas arsip saat laporan dibuat ialah **CANDIDATE_VERIFIED**. Status ini terpisah dari keputusan produksi di atas. Lihat [hasil setiap gerbang](evidence/final/gate-results.csv), [perubahan dari RC3](evidence/final/gate-changes.csv) dan [bukti setiap hambatan](evidence/final/blockers.csv).

## Hasil pemulihan media

| Brief asli | Target | RC3 | Tambahan RC4 | RC4 | Terbuka |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gambar | 200 | 106 | 16 | 122 | 78 |
| Video | 50 | 10 | 6 | 16 | 34 |
| Studi kasus | 50 | 16 | 5 | 21 | 29 |
| **Jumlah** | **300** | **132** | **27** | **159** | **141** |

Daftar ID, brief dan rute ada di [27 pekerjaan selesai](evidence/final/rc4/new-matches.csv), [141 pekerjaan terbuka](evidence/final/rc4/open-orders.csv) dan [rekonsiliasi seluruh pekerjaan](evidence/final/rc4/work-orders.csv). Empat gambar dan dua video parsial tetap dihitung terbuka. Status MATCH_LOCAL berlaku untuk kecocokan lokal dengan brief dalam CSV. Arsip menyertakan prompt yang dipakai sumber. Aset ini tidak dipesan langsung dari model dengan prompt rancangan tim.

Koleksi belajar yang lebih luas memiliki 299 keluaran gambar dan 88 video generatif tanpa suara. Delapan video baru dapat diputar. VID014 dan VID024 hanya memenuhi sebagian kriteria. Lima kasus baru menggunakan dua hasil masing-masing dan satu perubahan prompt. Keluaran awal, poster, rekaman layar dan bahan referensi tidak menambah kuota. Lima hasil revisi berfungsi sebagai bagian eksperimen pada ID gambar yang sudah terpenuhi di RC3. Tidak ada perbandingan antarmodel yang diklaim sebagai bukti revisi prompt.

## Memeriksa paket

1. Ikuti [panduan lokal](README_DEPLOY.md) dan [latihan pemilik](README_OWNER.md). Untuk memperoleh bukti per media, baca [catatan kurasi](evidence/final/rc4/README.md), [registrasi hak](evidence/final/media-rights.csv) dan [audit hak tambahan](evidence/final/rc4/rights-review.csv).
2. Bandingkan [ringkasan RC3 dan RC4](evidence/final/rc4/rc3-vs-rc4.md) dengan [catatan uji](evidence/final/tests/command-log.json) serta [pemeriksaan ulang](evidence/final/rc4/retests.json). Lampiran arsip historis tetap memakai angka edisinya masing-masing. Dokumen status ini berlaku untuk RC4.
3. Pada akar ekstraksi, periksa SHA256SUMS.txt atau jalankan pemeriksa ZIP dalam README_DEPLOY.md. Hash pohon website/ dengan 3136 berkas dan 148,014,708 byte ialah `13bb434d4f3b1e04c1a0581d9d13410484b282f585b7e71985a134ed3242c77b`. Hash ZIP disampaikan terpisah untuk menghindari ketergantungan hash pada dirinya sendiri.

Uji 90 berkas MP4 mencakup dua rekaman layar. Pemutaran dipercepat pada koleksi lama menimbulkan 15 perbedaan hitungan bingkai atau bingkai terlewat. Pemeriksaan ulang pada kecepatan normal untuk 24 klip pasangan dicatat terpisah. Delapan video baru diperiksa pada kecepatan normal sampai selesai. Median LCP lokal beranda 2196 ms dan median CLS 0. Ini pengukuran lokal dalam lingkungan uji.

## Gerbang yang belum lolos

| Gerbang | Status | Bukti atau hambatan |
| --- | --- | --- |
| MED03 | BLOCKED | 1/1 checks. Every deployable image and font is covered by an approved or original-work ledger entry. Verified local provenance. Public rights approval outstanding. |
| PUB01 | BLOCKED | Owner domain, host and deployment approval absent. |
| PUB02 | BLOCKED | Public rights, brand and indexing decision absent. |
| PUB03 | BLOCKED | Public HTTPS, 404 and Range checks cannot run without an authorized deployment. |
| NEW-SRC02 | BLOCKED | 5,560 file records and 97,140 structural units. 536 exact file aliases. Semantic coverage unresolved beyond selected mappings. |
| NEW-SRC04 | BLOCKED | 134 English topic decisions and 36 interactive atlas exercises. 264 exact file aliases. Located counterparts for all 965 other files including 115 Arabic paths and 12 course announcements. 11,757 distinct forms rehashed. 144 narrow initial dispositions plus 1,146 verified pointers, navigation, labels and availability notices. 1,053 further heading digests reviewed by topic. 9,414 unresolved. |
| NEW-PED03 | FAIL | 21 of 50 commissioned pairs verified. Three pilot, ten code and eight archival trials with recorded controls. A separate new CMP18 experiment changes one phrase. The earlier two-variable example remains excluded. The 74 supplemental archive pairs do not replace specific missing experiments. |
| NEW-MED01 | FAIL | 122 of 200 individual briefs match locally. The broader study collection contains 299 outputs. 78 assignments still need evidence. No public release. |
| NEW-MED02 | FAIL | 16 of 50 individual briefs match locally. 88 silent videos play. 34 remaining briefs including two incomplete exercises. Generation timestamps and model versions not always provided. No public release. |
| NEW-MED04 | BLOCKED | 902 asset rows reviewed for local learning. Public brand, consent and licensing signoff missing. |
| NEW-I18N01 | BLOCKED | 865 pairs with hreflang. 99 prior corrections plus 20 English exercise blocks and 25 further classroom corrections, metadata revisions and a format correction to P098. 29 added media exercises checked internally in both languages. Human semantic review pending. |
| NEW-A11Y01 | BLOCKED | 136 axe samples, 18 archive gallery samples, 34 studio checks, 34 workshop states and 24 open comparison panels with no reported violations. Measured 34 initially obscured targets and 20 SVG text positions. Zoom, contrast and keyboard exercised. 18 general Chromium accessibility tree states plus 58 new localized study states with named editors and 48 timed controls. No manual screen reader test. |
| NEW-PUB01 | BLOCKED | Owner domain, host and deployment approval absent. |
| NEW-PUB02 | BLOCKED | Public rights, brand and indexing decision absent. |
| NEW-PUB03 | BLOCKED | Public HTTPS, 404 and Range checks cannot run without an authorized deployment. |

Pengujian internal dilakukan oleh Codex. Belum ada pengesahan editorial independen terhadap kedua bahasa maupun uji dengan pembaca layar manusia. Izin dataset dan bukti sumber per aset tidak memastikan izin seluruh pihak ketiga atau kelayakan merek untuk publikasi komersial. Simpan arsip lengkap secara privat.
