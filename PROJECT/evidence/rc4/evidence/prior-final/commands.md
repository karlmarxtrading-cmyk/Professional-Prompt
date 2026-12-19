# Reproduksi hasil lokal

Lakukan pengujian pada salinan. Python harus berjalan tanpa optimasi agar pemeriksaan assert aktif. Seluruh bukti keputusan mengacu pada SHA situs di build_identity.json. Rangkuman sebelum revisi terpisah dalam evidence/before/.

## Lingkungan

Windows 10.0.19045, Python 3.15.2, Node 24.22.3, Playwright Python 1.65.2. Chromium 159.0.8154.6, Firefox 159.0 dan WebKit 27.2 berjalan headless. Browser Firefox dan WebKit menggunakan distribusi Playwright lokal Windows. Pemeriksaan HTML memakai interpreter Python 3.12 dengan lxml 6.1.1. Konversi gambar dan penyusunan lembar perbandingan memakai sharp 0.35.6. axe tersedia di tests/vendor beserta dokumen lisensinya. Generator situs dan server lokal memakai pustaka standar Python.

Pengujian media memerlukan FFmpeg dan ffprobe yang ditemukan lewat PATH atau variabel FFMPEG dan FFPROBE. FFmpeg lokal memiliki SHA-256 6705924c49063b86b2a64bcdb755262f5ab395b91c1d8cbbd632fd3acb8d04f0. SHA-256 ffprobe adalah f28c4751e7367205267025aaf0fcfc921e34d9b7edaa46bd9c8abaf367fc9051. Paket pemeriksa Windows yang disetujui dipasang terpisah dengan skrip instalasi dinonaktifkan. Metadata npm dan nilai integrity disimpan di tests/ffprobe-lock.json relatif ke dokumen ini. Biner dan folder node_modules tidak dikirim. Pemeriksaan dependensi terbatas pada asal, versi, integritas yang direkam dan ruang eksekusi.
## Pengujian terhadap salinan situs

Buka terminal pada akar hasil ekstraksi. tests/command-log.json memuat 30 perintah atau kelompok pemeriksaan beserta waktu UTC, kode keluar, dan potongan log. Hasil mentah disimpan terpisah. Kode keluar nol tidak berarti setiap gerbang lulus. Misalnya static.py mencatat SRC01 tidak lengkap.

    python -B -X utf8 src/build.py --out rebuilt
    python -B -X utf8 tests/validate.py
    python -B -X utf8 tests/probe.py
    python -B -X utf8 tests/static.py
    node tests/model-tests.cjs
    python -B -X utf8 tests/projects.py
    python -B -X utf8 tests/boundaries.py
    node tests/project-board.cjs
    python -B -X utf8 tests/browser.py layout
    python -B -X utf8 tests/browser.py axe
    python -B -X utf8 tests/browser.py journeys
    python -B -X utf8 tests/browser.py engines
    python -B -X utf8 tests/interaction.py
    python -B -X utf8 tests/contrast-zoom.py
    python -B -X utf8 tests/copy-integrity.py
    python -B -X utf8 tests/pro.py labs
    python -B -X utf8 tests/pro.py demos
    python -B -X utf8 tests/pro.py journeys
    python -B -X utf8 tests/pro.py copy
    python -B -X utf8 tests/extras.py
    python -B -X utf8 tests/learners.py
    python -B -X utf8 tests/contrast_open.py
    python -B -X utf8 tests/curated_browser.py pilot
    python -B -X utf8 tests/curated_browser.py pages
    python -B -X utf8 tests/curated_browser.py video
    python -B -X utf8 tests/curated_browser.py replay
    python -B -X utf8 tests/browser.py performance
    python -B -X utf8 tests/latency.py

Skrip model-tests.cjs memeriksa logika latihan lama di JavaScript. Tidak ada inferensi atau model generatif di rangkaian ini. Bukti jawaban model teks bersumber dari arsip pendahulu. Antarmuka clipboard untuk 484 halaman baru dicegat sebelum menulis agar dapat membandingkan string persis. Pengujian clipboard sistem terdahulu dijalankan ulang secara terpisah. Pemutaran 2× menguji semua MP4 baru. Replay menguji ulang pasangan yang jumlah bingkainya menyimpang pada kecepatan normal. Peringatan fontconfig saat penyusunan papan proyek tidak menghalangi penulisan empat JPEG yang ditinjau.

## Pemeriksaan dengan lampiran

Lokasi pada mesin produksi terdiri dari akar paket recovery, ekstraksi historis raw, tiga ekstraksi incoming dan tabel sumber localmedia. Dari induk folder tersebut, uji tambahan menggunakan perintah berikut. Salinan yang diekstrak sendiri cukup untuk membangun situs dan menjalankan pengujian browser. Audit sumber memerlukan dataset atau arsip terkait.

    python -B -X utf8 recovery/tests/continuity.py raw/JAGO
    python -B -X utf8 recovery/tests/genmedia_links.py
    python -B -X utf8 recovery/tests/revision.py <folder-input> <zip-pendahulu>
    python -B -X utf8 recovery/tests/verify_selection.py
    node recovery/tests/comparison.cjs
    node recovery/tests/boards.cjs

verify_selection.py memakai Python 3.12 dengan DuckDB 1.4.4 dan PyYAML 6.0.3. Metadata instalasi berada di acquisition/proof/dependencies.json. curation.py dipakai ketika menyusun bukti dari berkas yang sudah diperoleh. Dokumen acquisition/README.md memisahkan sumber, seleksi dan batas hak. Skrip tests/acquisition hanya untuk jejak perolehan. Proses ekstraksi akhir tidak memanggil jaringan. Tidak ada kewajiban mengunduh model, memasukkan token atau memakai layanan berbayar.

## Uji arsip yang diserahkan

    python -B -X utf8 tests/archive.py ../HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_FINAL.zip
    python -B -X utf8 tests/check_extraction.py ../HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_FINAL.zip

Pemeriksa kemasan memvalidasi daftar SHA-256, CRC, identitas situs, bukti dan hitungan gerbang. Uji ekstraksi mengekstrak, membangun ulang, membandingkan isi direktori dan mengunjungi 20 halaman termasuk dua pasangan klip V01. Perintah penyegelan untuk penyiap arsip saja memerlukan sumber dan laporan lengkap versi ini. Hash ZIP luar dilaporkan terpisah untuk menghindari rujukan melingkar.
