# Jago Prompt Professional Academy · Status penerimaan

**HOLD untuk rilis produksi. Situs dapat dijalankan dan dipelajari secara lokal.** Pemeriksaan kandidat kemasan selesai. Tidak ada publikasi, pengindeksan, biaya tambahan, pengunduhan model atau inferensi generatif pada tahap pemulihan ini.

| Lingkup | PASS | FAIL | BLOCKED | NOT_RUN | Rilis |
|---|---:|---:|---:|---:|---|
| Teknis | 45 | 0 | 5 | 0 | HOLD |
| Produk | 31 | 1 | 12 | 0 | HOLD |
| Publikasi | 0 | 0 | 6 | 0 | HOLD |
| Total | 76 | 1 | 23 | 0 | HOLD |

Arsip pendahulu mencatat 71 PASS, 4 FAIL dan 25 BLOCKED. Status di atas dihitung dari 60 gerbang historis serta 40 gerbang tambahan. Syarat setiap gerbang dipertahankan di evidence/final/gate-results.csv. Gerbang jumlah menilai karya yang tersedia dan bisa dipakai peserta dalam situs lokal sesuai strategi akuisisi. Persetujuan produksi khusus dan izin peluncuran tetap terpisah. Angka PASS tidak menyatakan persentase kesiapan.

## Perubahan gerbang

| ID | Sebelumnya | Sekarang |
|---|---|---|
| NEW-SRC03 | BLOCKED | PASS |
| NEW-PED03 | FAIL | PASS |
| NEW-MED01 | FAIL | PASS |
| NEW-MED02 | FAIL | PASS |
| NEW-CODE02 | BLOCKED | PASS |

Pemeriksa internal Codex menilai hasil visual dan mencatat temuannya. Interaksi browser dijalankan dengan Playwright. Tidak ada klaim persetujuan independen oleh pemilik, guru, penutur asli atau pengguna teknologi bantu. NEW-CODE02 didukung pemeriksaan otomasi dan ulasan visual internal per proyek. NEW-SRC03 mencakup simbol dan konsep prioritas yang ditentukan. Pemeriksaan makna seluruh sumber tetap terpisah di NEW-SRC02.

## Pencapaian dan batas kontrak

| Materi | Tersedia untuk pembelajaran | Pesanan asli yang masih terbuka |
|---|---|---|
| Gambar | 5 hasil pilot ditambah 158 studi tunggal dan 37 hasil B. Total 200 hasil dengan prompt asli. | 195 dari 200 pesanan IMG belum memiliki hasil sesuai brief khusus |
| Video | 74 MP4 hasil generasi yang dapat diputar, dari 37 pasang base dan pengembangan. Setiap berkas memiliki prompt dan SHA yang berbeda. | VID001–VID050 masih memerlukan topik, durasi, acuan atau audio yang ditentukan pada pesanan tersebut |
| Perbandingan | 3 pasangan pilot, 10 revisi kode, 37 pasangan gambar dengan pengaturan cocok dan 37 studi video tambahan. Total 87 perbandingan yang dapat diperiksa. | CMP04–CMP40 masih terbuka pada daftar pesanan awal |
| Modul | 40 modul, 34 lab termasuk 20 tambahan dan 20 proyek aktif. | NEW-PED01 gagal karena bukti spesifik untuk sejumlah latihan dan penilaian pendidik belum lengkap |

Situs menampilkan pula 37 gambar pembanding A, tiga draf pilot dan sepuluh referensi berlisensi gambar yang menggunakan ringkasan beserta tautan ke prompt asli. Semuanya dikecualikan dari 200. Dua rekaman tutorial dengan isyarat nada tidak menambah jumlah video generatif. Gambar bersumber dari DiffusionDB dan koleksi beratribusi per kasus. Berkas video bersumber dari dataset CC0 Multicultural Multiagent Videos yang terpisah dari tiga lampiran. Klip 5,125 detik ini tidak memiliki audio. Arsip Ofox menyumbang metode penyutradaraan. Materi tidak dipublikasikan.

Perbandingan gambar bersifat retrospektif. Kontrol yang dapat diperiksa meliputi seed, CFG, ukuran, langkah, sampler dan satu perubahan rentang kata. Urutan waktu pembuatan, parameter yang tidak direkam dan hubungan sebab akibat tidak disimpulkan. Pasangan video memiliki prompt awal dan topik yang sama, dengan beberapa perubahan sekaligus. Skor adalah catatan pengamatan atas keluaran tertentu. B tidak otomatis lebih baik dari A.

Pengadaan berkas yang telah ada tidak menghasilkan klip untuk brief yang belum tersedia. Pesanan asli tetap ditulis satu per satu di blockers.csv serta production-queue.csv. Tidak ada ID yang dialihkan ke materi bertopik lain. Status produk tetap HOLD selama satu pesanan wajib pun belum terbukti.

## Uji lokal pada versi ini

- SHA-256 situs **f24ee97bc094f87369aa23c21404a00e90f20532a5b9a50c7bc6cbf81e8a36aa**. Hasil pembangunan ulang bersih identik untuk 2984 berkas dengan ukuran 76778777 byte. Indeks berisi 865 pasang rute dan 1.730 halaman. Seluruh 1.040 rute historis dan 15.356 ID lama masih ada. Uji statis mencakup 5.290 kombinasi tujuan dan fragmen internal.
- Perubahan dari ZIP sebelumnya mencakup 1127 berkas baru, 1240 berubah dan 0 hilang dalam website/. SHA ZIP pendahulu adalah 8f7958a0b63e6a4d37f5b60703e930d9082881360804f7f06b1664257e2bb91b. Delapan input terdahulu ditelusuri melalui bukti ZIP itu. Ketiga ZIP tambahan diperiksa kembali langsung pada 1.191 berkas.
- 484 pemeriksaan detail kurasi meliputi kedua bahasa, dekode gambar atau poster, nilai rubrik, keterangan dan salinan teks. 18 sampel axe tambahan tanpa pelanggaran otomatis. Dua pemeriksaan takarir yang belum pasti menyangkut V01 dengan jalur audio kosong. Pemeriksaan pembaca layar lengkap belum tersedia.
- Semua 74 klip lolos dekode 41 bingkai, uji HTTP 206 dan pemutaran hingga selesai. Tidak ada pengambilan MP4 sebelum tindakan pada alur yang diuji. Pada kecepatan 2×, V21A dan V21B tercatat melewatkan satu bingkai per berkas. Tiga pasangan dengan jumlah terdekode atau terlewat menyimpang diuji kembali pada kecepatan normal. Keenamnya menampilkan 41 bingkai tanpa kehilangan.
- 20 proyek diperiksa setelah ekstraksi terpisah. Ada 80 skenario demo, 40 kondisi batas tambahan, 80 pemeriksaan lab profesional, dan 168 kunjungan materi perbandingan respons. Matriks browser lama mencakup Chromium, Firefox dan WebKit. Uji menyeluruh 74 video dilakukan di Chromium.
- Tiga pengukuran beranda seluler dingin menghasilkan LCP 2.044, 1.948 dan 2.072 ms, median 2.044 ms, CLS 0, transfer 274.478 byte. Pengukuran laboratorium lokal belum menunjukkan performa host publik.

## Gerbang yang belum lulus

| ID | Status | Evidence and limitation |
|---|---|---|
| SRC01 | BLOCKED | 0/1 checks. All four input digests present and match the completed package verification. No separate premium archive or two original HTML volumes in this intake. See inputs.json and evidence/source/INPUT_SHA256.txt. |
| SRC05 | BLOCKED | 1/1 checks. Every source block, including all exercises, tables, mathematical passages and appendices, has a reachable anchor. 2,088 block anchors matched. Full manual mapping review pending. |
| VIS06 | BLOCKED | Internal visual review recorded. Independent human rubric signoff absent. |
| LOC03 | BLOCKED | 9/9 checks. Published record schema has both display languages and independent source/translation strings (additional rows in log). Human checks of all translations, labels and output intent pending. |
| LOC04 | BLOCKED | 1/1 checks. All pages have localised document language, title, description, and alt attributes. Human checks of all translations, labels and output intent pending. |
| LOC06 | BLOCKED | 1/1 checks. All genuine variable tokens are retained in both prompt variants. Human checks of all translations, labels and output intent pending. |
| FUN15 | BLOCKED | Navigation and main calls to action exercised. No exhaustive manual verification of every CTA. |
| A11Y02 | BLOCKED | 28/28 checks. id-light home keyboard reaches all visible controls (additional rows in log). Representative keyboard and browser checks only. Full manual accessibility review pending. |
| A11Y05 | BLOCKED | 12/12 checks. chromiumid390 dialog dismissal and focus restoration (additional rows in log). Representative keyboard and browser checks only. Full manual accessibility review pending. |
| MED03 | BLOCKED | 1/1 checks. Every deployable image and font is covered by an approved or original-work ledger entry. Verified local provenance. Public rights approval outstanding. |
| PUB01 | BLOCKED | Owner domain, host and deployment approval absent. |
| PUB02 | BLOCKED | Public rights, brand and indexing decision absent. |
| PUB03 | BLOCKED | Public HTTPS, 404 and Range checks cannot run without an authorized deployment. |
| NEW-SRC02 | BLOCKED | 5,560 file records and 97,140 structural units. Semantic coverage unresolved beyond selected mappings. |
| NEW-SRC04 | BLOCKED | 134 EN entries, 127 unmatched by canonical path, 263 structural differences, 575 matching counts without meaning review. |
| NEW-PED01 | FAIL | 40 bilingual modules have archived text comparisons, quizzes and exercises. Curated illustrations add visual evidence. Some specific storyboard, mask, spoken and timed audio assignments have no matching output. Two historical text answers reached a token limit. Full educator rubric incomplete. |
| NEW-MED04 | BLOCKED | 756 asset rows reviewed for local learning. Public brand, consent and licensing signoff missing. |
| NEW-I18N01 | BLOCKED | 865 pairs with hreflang. 99 English editorial changes in 60 blocks on 26 pages confirmed. Human semantic review pending. |
| NEW-A11Y01 | BLOCKED | 136 axe samples, 18 gallery samples and 24 open comparison panels with no reported violations. 34 initially obscured targets passed focused contrast checks after centering. Zoom, contrast and keyboard exercised. No human screen reader test. |
| NEW-A11Y02 | BLOCKED | Alt, cue count, tables and samples checked. Two axe caption checks referred to verified silent clips. Full meaning and assistive reading review pending. |
| NEW-PERF02 | BLOCKED | 16 tour traces and 484 new bilingual page checks. No pre-play MP4. 76,778,777 bytes in 2,984 files. No authorized host plan to check limits. |
| NEW-PUB01 | BLOCKED | Owner domain, host and deployment approval absent. |
| NEW-PUB02 | BLOCKED | Public rights, brand and indexing decision absent. |
| NEW-PUB03 | BLOCKED | Public HTTPS, 404 and Range checks cannot run without an authorized deployment. |

## Berkas pemeriksaan

Gunakan README_DEPLOY.md untuk pratinjau lokal dan uji mandiri. README_OWNER.md memuat alur latihan. Gunakan folder evidence/before/ untuk perbandingan. Jalur berikut berada di evidence/final/.

- gate-results.csv, gate-results.json, gate-changes.csv, decision.json, blockers.csv dan production-queue.csv merinci keputusan.
- acquisition/README.md, acquisition/work-register.csv, media-rights.csv serta media-manifest.json menjelaskan lisensi, berkas asli dan turunan.
- case-results.json memisahkan 50 pesanan asli dari 74 studi tambahan. acquisition/comparisons.csv, priority-outcomes.csv dan genmedia-symbols.csv memuat catatan pengajar.
- curated-browser/, project-review/, tests/command-log.json dan tests/packaging.json memuat hasil pemeriksaan dan uji ekstraksi kandidat. Pengemasan menguji ulang ZIP final setelah ditutup. SHA-256 ZIP luar dilampirkan pada pesan penyerahan agar tidak membentuk rujukan melingkar.

Manifest SHA256SUMS.txt mencakup setiap berkas di dalam ZIP selain manifest itu sendiri. Arsip internal memuat bukti privat. Hanya website/ yang dilayani oleh server latihan.
