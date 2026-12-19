# Reproduksi hasil lokal

Lakukan pengujian pada salinan. Python harus berjalan tanpa optimasi agar pemeriksaan assert aktif. Seluruh bukti keputusan mengacu pada SHA situs di build_identity.json. Rangkuman ZIP revisi pendahulu tersimpan dalam evidence/prior-rc3/.

## Lingkungan

Windows 10.0.19045, Python 3.15.2, Node 24.22.3, Playwright Python 1.65.2. Chromium 159.0.8154.6, Firefox 159.0 dan WebKit 27.2 berjalan headless. Browser Firefox dan WebKit menggunakan distribusi Playwright lokal Windows. Pemeriksaan HTML memakai interpreter Python 3.12 dengan lxml 6.1.1. Konversi gambar dan penyusunan lembar perbandingan memakai sharp 0.35.6. axe tersedia di tests/vendor beserta dokumen lisensinya. Generator situs dan server lokal memakai pustaka standar Python.

Pengujian media memerlukan FFmpeg dan ffprobe yang ditemukan lewat PATH atau variabel FFMPEG dan FFPROBE. FFmpeg lokal memiliki SHA-256 6705924c49063b86b2a64bcdb755262f5ab395b91c1d8cbbd632fd3acb8d04f0. SHA-256 ffprobe adalah f28c4751e7367205267025aaf0fcfc921e34d9b7edaa46bd9c8abaf367fc9051. Paket pemeriksa Windows yang disetujui dipasang terpisah dengan skrip instalasi dinonaktifkan. Metadata npm dan nilai integrity disimpan di tests/ffprobe-lock.json relatif ke dokumen ini. Biner dan folder node_modules tidak dikirim. Pemeriksaan dependensi terbatas pada asal, versi, integritas yang direkam dan ruang eksekusi.
## Pengujian terhadap salinan situs

Buka terminal pada akar hasil ekstraksi. tests/command-log.json memuat 76 perintah atau kelompok pemeriksaan beserta waktu UTC, kode keluar, dan potongan log. Hasil mentah disimpan terpisah. Kode keluar nol tidak berarti setiap gerbang lulus. Sebagai contoh, pembuatan register yang berhasil tetap melaporkan ID terbuka.

    python -B -X utf8 src/build.py --out rebuilt
    python -B -X utf8 tests/audio_course.py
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

Lokasi pada mesin produksi terdiri dari akar paket rc, ekstraksi historis raw, tiga ekstraksi incoming dan tabel sumber localmedia. Dari induk folder tersebut, uji tambahan menggunakan perintah berikut. Salinan yang diekstrak sendiri cukup untuk membangun situs dan menjalankan pengujian browser. Audit sumber memerlukan dataset atau arsip terkait.

    python -B -X utf8 rc/tests/source_delta.py raw
    python -B -X utf8 rc/tests/continuity.py raw/JAGO
    python -B -X utf8 rc/tests/genmedia_links.py
    python -B -X utf8 rc/tests/revision.py <folder-input> <zip-pendahulu>
    python -B -X utf8 rc/tests/verify_selection.py
    node rc/tests/comparison.cjs
    node rc/tests/boards.cjs

verify_selection.py memakai Python 3.12 dengan DuckDB 1.4.4 dan PyYAML 6.0.3. Metadata instalasi berada di acquisition/proof/dependencies.json. curation.py dipakai ketika menyusun bukti dari berkas yang sudah diperoleh. Dokumen acquisition/README.md memisahkan sumber, seleksi dan batas hak. Skrip tests/acquisition hanya untuk jejak perolehan. Proses ekstraksi akhir tidak memanggil jaringan. Tidak ada kewajiban mengunduh model, memasukkan token atau memakai layanan berbayar.

## Uji arsip yang diserahkan

    python -B -X utf8 tests/archive.py ../HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_RC4.zip
    python -B -X utf8 tests/check_extraction.py ../HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_RC4.zip

Pemeriksa kemasan memvalidasi daftar SHA-256, CRC, identitas situs, bukti dan hitungan gerbang. Uji ekstraksi mengekstrak, membangun ulang, membandingkan isi direktori dan mengunjungi 30 halaman termasuk Atlas metode dan pasangan V01, PA27, PA37, P098 dan latihan akhir di kedua bahasa. Perintah penyegelan untuk penyiap arsip saja memerlukan sumber dan laporan lengkap versi ini. Hash ZIP luar dilaporkan terpisah untuk menghindari rujukan melingkar.

## Uji tambahan pada revisi ini

Jalankan rangkaian di bawah dari akar salinan terpisah sesudah membangun website dan menjalankan pemeriksaan pokok. Gunakan Python dengan lxml untuk parity.py, content_review.py dan keyboard_scope.py. Proses antarmuka memerlukan Playwright. Jalankan satu pemeriksa papan klip pada satu waktu. audio_course.py memeriksa berkas lokal dengan FFmpeg dan ffprobe. Opsi persiapan hanya digunakan saat menyiapkan sumber.

    python -B -X utf8 tests/teaching.py pilot
    python -B -X utf8 tests/teaching.py
    python -B -X utf8 tests/teacher_review.py
    python -B -X utf8 tests/figure_contrast.py
    python -B -X utf8 tests/parity.py
    python -B -X utf8 tests/content_review.py
    python -B -X utf8 tests/control_review.py
    python -B -X utf8 tests/touch_review.py
    python -B -X utf8 tests/actions.py
    python -B -X utf8 tests/keyboard_trace.py
    python -B -X utf8 tests/keyboard_scope.py
    python -B -X utf8 tests/keyboard_work.py

Keputusan sebelum penutupan arsip sengaja menyisakan ENG11 dan NEW-TECH04 sampai kandidat dibaca kembali dan lolos uji ekstraksi. Skrip report.py dan delivery.py khusus versi ini. Pembuktian SHA dan ekstraksi dapat diulang langsung dengan archive.py dan check_extraction.py. Jangan memakai ZIP lama sebagai sumber bukti untuk perubahan berikutnya tanpa verifikasi ulang.

## Verifikasi lanjutan edisi ini

Jalankan dari folder yang memuat src, tests dan website kecuali bila sebuah jalur disebutkan secara eksplisit. Hasil untuk paket ini telah disimpan di evidence/final/recovery. Pengujian ulang menyentuh berkas laporan, sehingga gunakan salinan. Nama perintah seperti boardVC pada log menunjuk kelompok perintah Node yang disebut di atas.

    python -B -X utf8 tests/decisions.py
    python -B -X utf8 tests/locale_scan.py
    python -B -X utf8 tests/locale_extra.py
    python -B -X utf8 tests/accessible_review.py
    python -B -X utf8 tests/rights_scope.py
    python -B -X utf8 tests/package_limits.py
    python -B -X utf8 tests/source_semantics.py <ekstraksi-raw>
    python -B -X utf8 tests/lineage_inputs.py <premium.zip> <buku.html> <perpus.html> <arsip-komit.zip>

Uji locale_scan dan locale_extra memerlukan lxml. Uji source_semantics memakai hasil source_delta. Parameter raw memuat direktori DAIR dan direktori sumber lain. Tiga berkas warisan pertama dan arsip hulu tetap terpisah untuk menjaga data pemilik. Versi hulu yang digunakan dapat ditelusuri melalui [komit GenMedia](https://github.com/GoogleCloudPlatform/genmedia-creative-studio/commit/6c5d8151a43316342ff515605b2083b3a0118851) dan nilai official_download dalam recovery/verified-legacy.json. Rekonstruksi di memori memulihkan awalan folder dan offset tanpa mengubah muatan terkompresi. Tolak hasil bila satu saja SHA atau CRC berbeda.

Pemeriksaan lisan belum dilaksanakan. accessible_review.py memeriksa struktur yang diekspos peramban melalui Chromium Accessibility, pesan kegagalan terkontrol dan media cetak pada tab baru. Bagian review-signatures.json mencatat integritas dokumen tinjauan dan tangkapan pengamatan. Foto yang dijadikan lembar kontak dapat dilihat pada ukuran aslinya di subfolder yang tercantum dalam visual-signoff.md. Laporan lama dan hasil sebelum perbaikan ditandai eksplisit di evidence/prior-rc3/ dan evidence/prior-revision/, recovery/pre-fix/ dan tests/retries.json. Gunakan gate-results.csv untuk keputusan akhir.
## Pemeriksaan ulang ruang lingkup RC2

Jalankan dari induk direktori hasil ekstraksi, dengan nama direktori rc pada contoh. Gunakan salinan baru. Berkas bukti di dalam ZIP asli harus dipertahankan. Lihat waktu dan kode keluar 73 kelompok perintah di tests/command-log.json. Tiga langkah pra-build memeriksa dan menyiapkan masukan. Turunannya diuji kembali pada website final. Catatan pengujian UI yang tidak mencantumkan hash di dalam berkas terikat melalui evidence-index.json, perintah, hasil per gerbang dan manifest ZIP.

    python -B -X utf8 rc/tests/six.py brief recovered-inputs raw
    python -B -X utf8 rc/tests/semantic_pass.py raw
    python -B -X utf8 rc/tests/commission_rights.py
    python -B -X utf8 rc/tests/validate.py
    python -B -X utf8 rc/tests/portfolio_test.py
    python -B -X utf8 rc/tests/orders.py
    python -B -X utf8 rc/tests/pages_probe.py

Jalankan source_delta.py dan source_semantics.py sebelum semantic_pass.py jika meregenerasi indeks. Untuk build biasa cukup src/build.py. Pemeriksaan arsip masukan memerlukan folder sumber yang dikunci. pages_probe.py memerlukan arsip baseline resmi dalam direktori Final di samping hasil ekstraksi. Pengaktifan host tidak disertakan.

Ketika mengaudit ulang pengambilan gambar, gunakan tabel metadata DiffusionDB tersemat berdasarkan hash di check_candidates.py, DuckDB lokal, serta arsip anggota yang direferensikan oleh closure/custody.json. Daftar penemuan awal menggunakan select_catalog.py. Dua daftar kandidat kerja dan unduhan yang ditolak tetap di luar paket. Verifikasi tanpa daftar kerja memakai commission_rights.py dengan PNG yang disertakan dan hash dalam bukti sumber. Konversi ulang pada salinan terpisah dapat memakai node rc/tests/commission.cjs dengan sharp. Pemeriksaan penerimaan tidak memerlukan menjalankan akuisisi ulang.

Untuk pemeriksaan antrean awal 245 instruksi gunakan production_queue.py. Untuk hasil aktual jalankan orders.py, lalu settle.py. Jalankan curated_browser.py video sebelum mode replay. Hasil perbandingan pertama dan pengulangan normal harus disimpan terpisah. Perintah archive.py --seal dipakai hanya untuk pohon staging yang lengkap, beserta versi sebelumnya di folder Final dan dependensi QA. Jangan menyegel ulang arsip yang sudah diterima.


## Pemeriksaan berlapis RC3 yang dipertahankan

Urutan pengujian dan waktu dalam UTC ada di tests/command-log.json, dengan ringkasan keluaran program. Kelompok yang memakai proses berbeda berjalan bersamaan. Berkas gate-results.csv menghubungkan setiap keputusan dengan bukti. Tidak ada layanan berbayar yang diperlukan. Jangan mengubah bukti di dalam salinan acuan.

Dari direktori hasil ekstraksi, skrip berikut hanya membaca berkas lokal. Untuk FFmpeg, pasang variabel lingkungan FFMPEG bila program berada di luar PATH.

    python -B -X utf8 tests/field_offline.py

Untuk menjalankan kembali uji Playwright pada salinan kerja, siapkan Chromium dan Playwright lokal. Peladen loopback sementara disediakan skrip.

    python -B -X utf8 tests/portfolio_test.py
    python -B -X utf8 tests/field_player.py
    python -B -X utf8 tests/orders.py
    python -B -X utf8 tests/settle.py

Pemeriksaan sumber lintas repositori memerlukan berkas sumber asli di luar paket. localized_review.py raw memerlukan hasil semantic_pass.py raw. Untuk penemuan historis, find_studies.py dan secondary.py membaca metadata.parquet melalui DuckDB. field_sources.py menggunakan cache akuisisi termasuk indeks arsip sumber, keluaran kandidat dan daftar pilihan yang disimpan di direktori kerja terpisah. Arsip ini hanya memuat keluaran yang dipakai. Berkas yang tidak lolos audit tidak diperlukan untuk membangun situs. Bukti yang dapat diperiksa tanpa cache ada di final-review/sources.json, proof, derivatives.json, offline-check.json dan evidence/media/field. Konversi pada salinan kerja dijalankan melalui field_assets.py menggunakan FFmpeg dan FFprobe. Jika sumber situs berubah, perbarui kunci hash setelah peninjauan dan uji ulang seluruh lingkup. Jangan menganggap hasil lama berlaku pada build lain.

## Pengujian RC4

Jalankan pada salinan yang boleh diubah. Perintah pemeriksaan yang menulis bukti akan mengubah SHA berkas bukti pada salinan tersebut. Untuk memeriksa arsip tanpa mengubah isinya gunakan tests/archive.py dengan argumen lokasi ZIP, tanpa --seal. Uji ekstraksi, pembangunan ulang dan kunjungan Chromium terpisah tersedia di tests/check_extraction.py.

Gunakan Python tanpa opsi optimasi. Untuk pengujian media, atur FFMPEG dan FFPROBE ke lokasi program yang sesuai. Jalankan dari akar ekstraksi menggunakan Chromium dan Playwright lokal.

    python -B -X utf8 tests/rc4_offline.py
    python -B -X utf8 tests/portfolio_test.py
    python -B -X utf8 tests/rc4_player.py
    python -B -X utf8 tests/rc4_accessibility.py
    python -B -X utf8 tests/rc4_orders.py

Pemeriksaan pertama membandingkan 860 berkas yang dipertahankan dengan 42 hasil konversi baru, menguji bukti asal, piksel, bingkai dan kemiripan. Program terakhir menghubungkan tiga CSV asli yang mencakup 300 ID dengan nilai, bukti sumber, hasil uji dua bahasa, rute dan kontrol eksperimen. Hasil saat ini ada di evidence/final/rc4/. Lihat [percobaan awal dan perbaikannya](rc4/retests.json) termasuk pengukuran sasaran sentuh sebelum dan sesudah konten dimuat.

Pemeriksaan yang bergantung pada arsip sumber dilakukan dari direktori kerja dengan pohon sumber raw/ dan revisi rc4/. Contoh perintahnya adalah python -B -X utf8 rc4/tests/rc4_language.py raw. Berkas tests/rc4-heading-review.csv hanya memuat pengenal judul yang dipilih, kelompok dan rute. Teks sumber yang belum dinilai tetap terpisah. Urutan daftar perintah di tests/command-log.json mengelompokkan pemeriksaan, waktu start dan end menunjukkan pelaksanaan sesungguhnya.

Pembuatan register akuisisi memakai tests/rc4_ingest.py, metadata unduhan selektif di rc4work/, indeks DiffusionDB di localmedia/ serta DuckDB. Cache luar, dataset penuh, kandidat yang ditolak dan model tidak dikemas. Rekaman sumber, lisensi, prompt, lokasi relatif dan hash terpilih disertakan. tests/rc4_assets.py dapat mengolah ulang aset terpilih dengan FFmpeg dan ffprobe pada salinan kerja. Hash konversi dapat berubah pada versi enkoder lain. Pembentukan ulang website/ oleh src/build.py memakai aset yang telah dipersiapkan sehingga tidak memerlukan cache, jaringan, Python tambahan, atau model.

Setelah semua bukti tersedia, tests/archive.py --seal menolak menimpa hasil distribusi yang ada. Perintah ini khusus pembuatan paket oleh pengelola. Tahap pertama menghasilkan arsip kandidat, memeriksa semua entri dan mengekstrak, membangun ulang serta membuka 34 rute lokal. Hanya sesudah keberhasilan tahap pertama, laporan gerbang arsip diperbarui. Arsip hasil akhir diuji sekali lagi sebelum diberi nama penyerahan dan diverifikasi ulang. SHA-256 luar setiap ZIP harus dihitung setelah arsip ditutup.
