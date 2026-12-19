# Keputusan rilis · RELEASE_CANDIDATE_FINAL

**Engineering lokal GO. Produk, prapenerapan dan publikasi HOLD.** Sebanyak 35 gerbang teknis dalam cakupan lokal lulus. Daftarnya mencakup kelompok technical dan gerbang ENG serta A11Y lama di evidence/release/decision.json. Situs dapat dipakai untuk evaluasi privat. Tidak ada penerapan, permintaan ke host produksi, pembelian, inferensi media atau penambahan media pembelajaran.

Kerangka pendamping 50 gerbang masih memuat keterbatasan di luar cakupan teknis lokal. Di antaranya ada pemeriksaan advisori terkini perangkat QA, perangkat seluler fisik, penerimaan pengguna, kesesuaian visual dan verifikasi host. Lihat PRODUCTION_READINESS_GATES_50.csv.

Diperiksa 2026-12-14T07:22:46.574649+00:00. Sidik situs SHA-256 89164589931f063e904125affa85404188d356f2150708d9436497c8790466d9. Arsip sumber HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_RELEASE_CANDIDATE.zip memiliki SHA-256 20247d7b54060a35d03de3ff03f4bdccea2bc0b3a7880d02775b4a98fdfa2419. Saat ekstraksi, 9215 entri diperiksa dan 9214 hash anggota cocok. Nama ZIP tujuan mempertahankan status kandidat.

| Gerbang | Kandidat awal | Revisi |
|---|---:|---:|
| PASS | 87 | 88 |
| FAIL | 0 | 0 |
| BLOCKED | 10 | 9 |
| NOT_RUN | 0 | 0 |
| Digantikan atas keputusan pemilik | 3 | 3 |

Seluruh 87 kelulusan kandidat dipertahankan dalam cakupan uji. Tidak ada persyaratan asli yang diubah. NEW-A11Y01 beralih dari BLOCKED ke PASS berdasarkan uji petik aktual. Sebanyak 9 gerbang masih memerlukan bukti tambahan. Angka NOT_RUN menghitung status gerbang. Uji pengguna, persetujuan dan pengujian publik yang belum dilakukan tercatat sebagai syarat dalam gerbang BLOCKED.

| Gerbang | Bukti setempat dan syarat yang tersisa |
|---|---|
| NEW-A11Y01 · PASS | Windows Narrator membacakan konteks dua kontrol B13 pada Edge dalam bahasa Inggris. Peran dan status terbuka pada induk terdengar. Uji petik langsung oleh Codex AI dan hasil browser tercatat di evidence/release8/accessibility-matrix.csv serta reader-listening.json. Ucapan terakhir terpotong. Tidak ada pengesahan manusia. |
| NEW-I18N01 | Seluruh 886 pasangan tersedia. Pemeriksaan bahasa internal dan pengujian perpindahan selesai pada cakupan terdokumentasi. Editor manusia belum memberikan penilaian semantik. |
| MED03 dan NEW-MED04 | Sebanyak 902 aset cocok dengan register dan 29 berkas rujukan. Untuk penerbitan diperlukan penilaian hak per aset, penggunaan komersial, merek, suara, musik dan kemiripan sosok sesuai konteks. |
| PUB01 dan NEW-PUB01 | Domain, host dan wewenang penerapan belum tersedia. Pemilik membatasi pekerjaan ke lingkungan lokal. |
| PUB02 dan NEW-PUB02 | Diperlukan keputusan pemilik tentang penggunaan merek, hak, takarir dan pengindeksan. Situs tetap noindex. |
| PUB03 dan NEW-PUB03 | HTTPS, 404, MIME dan Range perlu diverifikasi di host yang disetujui. Pengujian alamat loopback hanya membuktikan perilaku lokal. |

Buka ACCEPTANCE_GATES_REGISTER.csv untuk 100 keputusan, evidence/release8/resolution.csv untuk sepuluh penyelidikan dan evidence/release8/changes.csv untuk perbandingan status. Tiga sasaran kuantitas lama tetap terlihat dengan bukti di PRODUCT_OWNER_SCOPE_CHANGE.md. Tabel pendamping 50 gerbang dan QUALITY_GATES.csv mempunyai cakupan sendiri dan tidak ditambahkan ke hitungan 100.

## Perbaikan setelah uji arsip pertama

Pada uji pertama, CRC dan kompilasi ulang cocok. Uji pemutaran VID004C di lebar 390 gagal karena video tidak siap dalam 14 detik. Arsip ditolak. Log urutan peristiwa dari pengujian lanjutan menunjukkan tombol dapat menerima perintah sebelum peristiwa toggle pada details. Pada sembilan dari 48 percobaan, video tidak terpasang. Skrip portfolio.js kini menyiapkan panel yang dituju saat klik diteruskan ke tombol. Panel lain dan berkas video tetap dimuat sesuai permintaan.

Uji setelah perbaikan mencatat 48 dari 48 aktivasi berhasil, termasuk 2 aktivasi yang mendahului toggle. Ambang 14 detik dan urutan uji asli dipertahankan. Perubahan dari build pertama terbatas pada skrip portfolio.js dan empat halaman yang merujuk ke versi barunya. Lihat evidence/release8/patch-scope.json, race-diagnostic.json dan race-after.json. Berkas di first-build serta percobaan awal pembaca layar menggunakan sidik sebelumnya. Percobaan tersebut tidak menjadi dasar kelulusan.

## Koreksi titik tengah video

Pada versi antara, WebKit di Windows menerima sasaran 1,94 detik untuk VID004C tetapi mengirim peristiwa seeked dekat 0,01 detik. Pada VID032, pengamatan lain menunjukkan posisi 1,208 detik untuk sasaran 1,00 detik. Bukti sebelum perbaikan terdapat pada evidence/release8/before-seek-fix/panel8-timeout.json dan webkit-first-timeout.json.

Tombol kini mengoreksi posisi yang meleset saat video dijeda, maksimal dua kali. Koreksi dibatalkan bila pengguna mulai memutar, mengoperasikan video dengan keyboard atau menyentuh kontrol. Uji panel8.py mengaktifkan panel dan tombol pada satu siklus eksekusi, menekan tombol putar lagi dan memilih titik tengah. Setiap kasus harus memasang satu video, satu editor dan tiga tombol pengamatan. Alamat currentSrc dicocokkan dengan catatan server lokal karena event jaringan WebKit pada pilot tidak memperlihatkan permintaan MP4. Kesiapan video dan penyelesaian seek diperiksa terpisah.

Semua 48 kasus pada tiga mesin dan dua bahasa lulus. Selisih maksimum adalah 59.68 ms. Empat pasangan pengamatan bergantian di WebKit juga membandingkan VID032 pada kandidat awal dan revisi setelah pemutaran selesai. Selisih maksimum revisi 18.39 ms. Ambang pengujian 80 ms dan 14 detik tetap dipakai. Lihat evidence/release8/panel8.json dan seek8.json. Berkas panel8-pilot, panel8-preload, panel8-diagnostic, panel8-pre-seek, panel8-timeout, webkit-first-timeout dan before-seek-fix adalah pengamatan versi antara.

## Non-regresi hasil ekstraksi

- Sidik semua 3.180 berkas hasil build ulang identik dengan keluaran yang dikemas dalam uji instalasi. Semua 58 kunjungan dari paket uji berhasil. Berkas evidence/release/clean-install.json memuat tanda terima paket uji. SHA-256 di dalam tanda terima itu khusus paket uji. ZIP final diverifikasi kembali setelah penyegelan.
- Jalur web, tautan antarhalaman, urutan kontrol, 27.600 ID, isi materi sebelumnya, 443 berkas prompt unduhan, seluruh data dan 20 proyek dipertahankan. Perbandingan teks menyisihkan hanya judul bantu yang ditambahkan. Tidak ada berkas unduhan GM099. Seluruh 444 pengujian salin termasuk versi kelas dilaksanakan.
- Sebanyak 28 pasangan tangkapan layar dibandingkan. Jumlah dengan perbedaan di atas ambang empat per kanal adalah 1. Batas area terlihat dan sampel ada di UI_UX_REPORT.md. Tidak ada klaim tentang seluruh kombinasi perangkat fisik.
- Enam arsip sumber mencakup 5560 anggota dan 97140 rentang struktural. NEW-SRC02 mempertahankan antrean akhir 0 dan NEW-SRC04 mempertahankan 0. Rentang adalah indeks struktur. Cakupan semantik internal diperinci di SOURCE_REVIEW.md.
- Sebanyak 348 kunjungan lintas alur, 210 pengamatan keterbacaan, 80 sesi interaksi masterclass, 160 pemeriksaan pembelajaran dan 168 respons skenario diuji otomatis. Tidak ada peserta yang direkayasa. UAT manusia belum dilakukan.

## Media

Seluruh 902 aset identik dengan arsip awal. FFprobe dan FFmpeg memeriksa 90 MP4 serta tiga berkas audio, termasuk decode penuh. Sebanyak 88 MP4 tanpa jalur audio. Delapan VTT diperiksa untuk struktur dan waktu. Seluruh 180 permintaan rentang yang sah mengembalikan 206. Sebanyak 90 rentang di luar ukuran ditolak. Pengukuran ini tidak menilai persepsi sinkronisasi suara manusia.

Uji awal 74 klip berpasangan pada 2× menemukan 1 klip dengan bingkai terlewat. Pada pemutaran 1× ada 1 klip dengan bingkai terlewat. Pada pemeriksaan akhir, jumlah klip dengan bingkai terlewat adalah 0. Prosedur mengulang pasangan hanya jika ada temuan pada 1×. Lihat evidence/final/curated-browser/video.json, replay.json dan evidence/release7/paired-retest.json. Pada build pertama sebelum perbaikan tombol putar, uji 2× mencatat lima klip berpasangan dengan bingkai terlewat. Uji awal 1× pada build itu mencatat V11B dan pengujian terpisah video studi mencatat VID004.mp4, VID013.mp4, VID014.mp4. Pengujian ulang pada build pertama berhasil. Bukti awal disimpan untuk membedakan hasil kedua build. Bukti awal ada di evidence/release8/rc4-normal-first.json. Delapan klip diputar ulang melalui halaman dan penghitung akhir sesuai decode penuh tanpa bingkai terlewat. Enam video studi lain diuji terpisah. Hasil FFprobe dibandingkan dengan penghitung browser, termasuk dua rekaman layar. Bukti ada di evidence/revision/ffprobe.csv dan frames.json. Masalah pemutaran saat mesin sibuk tetap dicatat untuk dipantau.

### Pemeriksaan ulang pada build akhir

Dua perintah gagal pada percobaan awal saat beberapa rangkaian berjalan bersamaan. Pada kecepatan normal, VID006 melewatkan empat bingkai, VID020 satu, dan screen-en.mp4 satu. Jumlah bingkai yang dilaporkan tetap sama dengan hasil dekode. Hasil awal dan kode keluar ada di evidence/release8/field-busy.json, frames-busy.json dan playback-first-run.json. Seluruh enam studi serta 9 pemeriksaan terpisah diulang dengan batas kelulusan yang sama. Semua mencapai akhir dan jumlah bingkai cocok, tanpa bingkai terlewat pada pengujian ulang. Pada kelompok 74 klip, V36B melewatkan satu bingkai pada 2× dan V31B satu pada 1×. Pemutaran ulang pasangan V31 tidak mencatat bingkai terlewat. Mesin yang sibuk dapat memengaruhi kelancaran tampilan. Hasil lokal tidak menjamin kelancaran pada semua perangkat.

## Pembaca layar

Sesi aktual pada build akhir menghasilkan konfirmasi nama dua kontrol serta peran dan status expanded pada induk. Codex AI mendengarkan satu sampel bahasa Inggris dari Windows Narrator dengan Microsoft Edge. Ucapan terakhir terpotong sehingga status penutupan secara lisan tidak diberi nilai. UI_UX_REPORT.md memuat detail langkah. HUMAN_VALIDATION.md menyediakan skenario manusia lanjutan.

## Bukti rilis

Berkas evidence/release8/execution.json mengikat 63 artefak uji pada hasil evaluasi. Perintah terpantau pada process-log.json. Riwayat di evidence/candidate-history dan prior-revision memakai build lama. Berkas bertanda pilot atau first mempertahankan hasil percobaan dan keterbatasannya. Register akhir memakai observasi build terkini. Seluruh rekomendasi penerbitan tetap HOLD. Tidak ada publikasi.
