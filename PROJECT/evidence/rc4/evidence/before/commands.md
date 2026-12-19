# Catatan reproduksi dan batas pengujian

Semua jalur di bawah relatif terhadap akar paket setelah ekstraksi. Saat produksi, akar revisi bernama revisi. Ganti lokasi brief dan raw dengan lokasi pribadi hasil ekstraksi pengarahan dan lampiran asli. Arsip input tidak disalin ke paket. Gunakan direktori uji baru untuk menghindari menimpa bukti asli. Selalu jalankan Python tanpa optimasi karena pemeriksaan memakai assert.

## Lingkungan

Windows 10.0.19045, Python 3.15.2, Node 24.22.3, Playwright Python 1.65.2. Chromium 159.0.8154.6, Firefox 159.0 dan WebKit 27.2 berjalan headless. Browser Firefox dan WebKit menggunakan distribusi Playwright lokal Windows. Pemeriksaan HTML memakai interpreter Python 3.12 dengan lxml 6.1.1. Konversi gambar dan penyusunan lembar perbandingan memakai sharp 0.35.6. axe tersedia di tests/vendor beserta dokumen lisensinya. Generator situs dan server lokal memakai pustaka standar Python.

Pengujian media memerlukan FFmpeg dan ffprobe yang ditemukan lewat PATH atau variabel FFMPEG dan FFPROBE. FFmpeg lokal memiliki SHA-256 6705924c49063b86b2a64bcdb755262f5ab395b91c1d8cbbd632fd3acb8d04f0. SHA-256 ffprobe adalah f28c4751e7367205267025aaf0fcfc921e34d9b7edaa46bd9c8abaf367fc9051. Paket pemeriksa Windows yang disetujui dipasang terpisah dengan skrip instalasi dinonaktifkan. Metadata npm dan nilai integrity disimpan di tests/ffprobe-lock.json relatif ke dokumen ini. Biner dan folder node_modules tidak dikirim. Pemeriksaan dependensi terbatas pada asal, versi, integritas yang direkam dan ruang eksekusi.

    npm.cmd install --prefix tools-local --ignore-scripts --no-audit --no-fund --fetch-retries=0 @ffprobe-installer/win32-x64@5.1.0

## Asal data

    python -X utf8 -u tests/verify.py --inputs "$HOME/Downloads" --package brief --extract raw
    python -B -X utf8 tests/source_review.py raw
    python -B -X utf8 tests/align.py raw
    python -B -X utf8 tests/notebook_review.py raw
    python -B -X utf8 tests/skill_review.py raw
    python -B -X utf8 tests/lineage.py raw

Pada produksi, verifier dijalankan langsung dari brief/tools/verify.py. Salinan identik disertakan. inputs.json menghubungkan nama asli pengguna ke hasil pemeriksaan. Arsip GenMedia tanpa akhiran angka cocok menurut digest. tests/verify.txt merekam log. Notebook, program contoh dan alat agen dari repositori pengetahuan hanya dibaca sebagai data.

## Produksi dan pemeriksaan

    python -B -X utf8 src/build.py
    python -B -X utf8 tests/validate.py
    python -B -X utf8 tests/probe.py
    python -B -X utf8 tests/static.py
    node tests/model-tests.cjs > evidence/final/tests/legacy-models.json
    python -B -X utf8 tests/projects.py
    python -B -X utf8 tests/learners.py
    python -B -X utf8 tests/contrast_open.py
    python -B -X utf8 tests/production_queue.py
    python -B -X utf8 tests/survey_recheck.py raw
    python -B -X utf8 tests/revision.py "$HOME/Downloads" ../HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY.zip
    python -B -X utf8 tests/browser.py engines
    python -B -X utf8 tests/browser.py journeys
    python -B -X utf8 tests/browser.py layout
    python -B -X utf8 tests/browser.py axe
    python -B -X utf8 tests/browser.py performance
    python -B -X utf8 tests/interaction.py
    python -B -X utf8 tests/contrast-zoom.py
    python -B -X utf8 tests/copy-integrity.py
    python -B -X utf8 tests/pro.py labs
    python -B -X utf8 tests/pro.py demos
    python -B -X utf8 tests/pro.py journeys
    python -B -X utf8 tests/pro.py copy
    python -B -X utf8 tests/extras.py
    python -B -X utf8 tests/continuity.py raw/JAGO
    python -B -X utf8 tests/latency.py
    node tests/comparison.cjs
    node tests/boards.cjs

validate.py membuat ulang situs di folder sementara dan membandingkan seluruh byte, lalu menguji seluruh aset visual dan media bergerak. Jalankan probe.py setelahnya untuk menambahkan analisis stream, level dan sampel. static.py membedakan pemeriksaan tiga input historis yang tidak tersedia dari enam ZIP saat ini. Lihat SRC01 dan NEW-SRC01. tests/continuity.py membandingkan ID HTML yang tercatat, melakukan penelusuran Tab pada keadaan awal proyek dan mencatat permintaan jaringan. Penantian awal berbasis evaluasi ekspresi terhalang CSP. Pemeriksa diperbaiki untuk membaca waktu pemutaran berulang tanpa melonggarkan kebijakan situs.

Kumpulan 339 pemeriksaan browser dasar, 312 pemeriksaan lanjutan dan 168 skenario pembelajaran memiliki rincian per skenario di dua folder browser. Penghitungan ini tidak memasukkan uji fokus tambahan atau menyamakan tiap pemeriksaan dengan satu gerbang penerimaan. Matriks meliputi 320, 360, 390, 430, 768, 1024, 1440 dan 1920 piksel. Uji kinerja memakai cache dingin, latensi 150 ms, unduh 200.000 byte/detik, unggah 93.750 byte/detik dan perlambatan CPU 4 kali. Pengukuran pemuatan hanya pada beranda lokal dalam lingkungan laboratorium. Delapan sampel interaksi VC01 dan LABP03 direkam di performance/interaction.json. Selang 18,2–34,1 ms dihitung dari tekanan Enter sampai panggilan balik bingkai kedua sesudah perubahan DOM pada CPU yang diperlambat 4 kali. Sampel ini tidak mengukur INP lapangan.

Uji learners.py mula-mula memeriksa pembahasan segera sesudah penyalinan. Lihat learners/with-copy-status.json. Uji terakhir menunggu notifikasi selesai dan memosisikan area pembahasan agar terlihat. Axe masih mencatat teks lain yang tertutup bilah navigasi pada posisi gulir tersebut. contrast_open.py memeriksa ulang seluruh selektor yang ditandai dengan menggulir tiap sasaran ke tengah layar, memeriksa batas tampilan, kontras warna terhitung dan pemeriksaan axe terarah. Kedua hasil disimpan dan skenario tidak dihitung dua kali.

## Revisi, percobaan teks dan ketertelusuran

revision.py memakai **arsip sebelumnya** di atas direktori revisi. Script tersebut memverifikasi delapan input dan membandingkan rute, hash, data kanonik serta hasil gerbang sebelumnya. tests/command-log.json mencatat panggilan uji pada hasil akhir dengan waktu UTC dan bagian akhir keluaran standar. Pemeriksaan lain menyimpan bukti di file terpisah. Perintah static.py dapat selesai dengan kode nol sambil melaporkan SRC01. Baca hasil setiap baris. Tiga masukan historis yang berbeda dari lampiran sekarang belum tersedia.

Situs menggunakan rekaman yang sudah dibekukan. Untuk memeriksa integritas rekaman tanpa mengunduh atau menjalankan model, gunakan perintah berikut pada salinan ekstraksi.

    python -B -X utf8 tests/lineage.py

Replikasi inferensi bersifat opsional dan sepenuhnya terpisah dari pembuatan situs. Model [Qwen2.5-0.5B-Instruct-GGUF](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF) memakai berkas [Q4_K_M beserta SHA-256](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/main/qwen2.5-0.5b-instruct-q4_k_m.gguf). Skrip memverifikasi digest 74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db sebelum membuka bobot. Folder model-tools terpisah memuat qwen2.5-0.5b-instruct-q4_k_m.gguf dan paket node-llama-cpp 3.22.4 untuk CPU Windows x64. Lihat tests/model-dependencies.json dan transcripts/runtime.json. Bobot, runtime dan dependensi eksternal tidak disertakan.

Pada ekstraksi percobaan terpisah dengan dependensi tersedia, ganti nama folder transcripts dan replay terlebih dahulu agar dua folder baru terbentuk. Skrip mempertahankan rekaman yang sudah ada bila pertanyaan cocok.

    node tests/local-replies.mjs model-tools
    node tests/local-replies.mjs model-tools repeat
    python -B -X utf8 tests/lineage.py

Konteks dihapus sebelum setiap respons. Temperatur 0, seed 137 dan batas 96 token. Kedua rangkaian menggunakan 82 masukan yang sama dan semua urutan token keluaran cocok. Hal ini berlaku untuk percobaan lokal ini. Dua respons B terpotong pada batas token dan tetap ditandai. Model menerima teks saja. Bukti ini tidak mewakili hasil visual, audio atau eksekusi proyek. Percobaan awal melalui runtime lain tidak dipakai karena server tidak tersedia atau jawaban akhir tidak terbentuk pada batas token.

## Asal media dan pengemasan

tests/images.cjs mengubah PNG yang tercatat di src/data/pilot.json menjadi WebP. tests/previews.py dan tests/record.py menangkap demo lokal. Proses perekaman ulang dapat mengubah waktu, bingkai dan hash. Skrip ini hanya untuk regenerasi aset pada salinan kerja. Pengujian reproduksi memakai media yang sudah dibekukan. Penggunaan image_gen dicatat di media-manifest.json, termasuk nama bukti dari alat, lokasi asli dalam paket serta prompt persis. Tidak ada panggilan API generasi video yang berhasil atau pengeluaran untuk batch. Keluaran uji coba tidak dapat direproduksi secara identik dengan meminta model membuat ulang.

    python -B -X utf8 tests/archive.py --seal
    python -B -X utf8 tests/archive.py ../Final/HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY.zip
    python -B -X utf8 tests/check_extraction.py ../Final/HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY.zip

Perintah pertama untuk produksi hanya berlaku bagi identitas situs yang dikunci, dengan lokasi ../Final/ yang belum berisi arsip sasaran. Perintah kedua memeriksa arsip jadi tanpa mengekstraknya. Perintah ketiga membangun ulang dari arsip tertutup dan menguji kunjungan melalui loopback. tests/report.py menyusun keputusan dari log dan catatan peninjauan internal untuk identitas itu. Saat dijalankan sendiri, dua pemeriksaan arsip tetap dalam keadaan tertunda. tests/packaging.json merekam kandidat pertama, termasuk pemeriksaan 14 kunjungan dari hasil ekstraksi. Pengemasan memerlukan Chromium dan Playwright. Pengujian yang sama diulang pada ZIP tertutup sebelum penyerahan. Log terakhir dicetak ke terminal agar digest luar tidak mengacu pada dirinya sendiri. Hasil akhir ada di gate-results.json dan decision.json. Tanggal keputusan menggunakan UTC. Waktu ZIP dibakukan dan tidak mencerminkan jam pengujian.

