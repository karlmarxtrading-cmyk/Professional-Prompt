# Catatan engineering

### Batas arsitektur

Sumber tetap berupa berkas lokal yang dibaca generator Python. src/mc_content.py mengurai markup yang didukung dan memeriksa struktur. src/masterclass.py membuat antarmuka dengan komponen situs. src/static/js/masterclass.js menangani perilaku halaman. JavaScript situs menggunakan API browser dan tidak mengirim data ke server pihak ketiga. Hasil build berupa HTML, CSS, JS, data, unduhan serta aset lokal. Tidak ada backend, layanan generatif, pembayaran, akun, token sesi atau penyimpanan pengguna di server.

### Enam belas standar dalam implementasi

| Standar | Penerapan dan cara memeriksa |
| --- | --- |
| Clean Code | Pembacaan konten, penggambaran, perilaku dan QA dipisahkan. Periksa 13 skrip dengan node --check. |
| Solid Architecture | Generator memvalidasi masukan sebelum situs dibuka. Tidak ada layanan persisten yang perlu disiapkan. |
| Scalability | Halaman per bab dan indeks pencarian terpisah. Render hasil menggunakan pagination. Lihat batas uji beban. |
| Maintainability | Naskah terpisah dari logika dan dapat dibangun ulang. Simpan jalur dan ID lama saat mengubah bab. |
| Modularity | Pembentuk halaman memakai komponen dan tema yang sama. Fitur interaktif hanya diaktifkan bila kontrolnya ada. |
| Extensibility | Perubahan isi harus mempertahankan pasangan bahasa dan pemeriksaan skema. Perubahan jumlah bab memerlukan keputusan cakupan baru. |
| Security by Design | Markup sumber tidak dijalankan. Gunakan escaping, CSP, sumber lokal dan penetralan masukan mirip rumus pada ekspor register. |
| Fault Tolerance | Penyimpanan ditolak, clipboard ditolak, indeks gagal dan daftar kosong memiliki jalur pemulihan yang diuji. |
| High Reliability | Verifikasi ulang dari ekstraksi bersih, rute lama, perilaku kontrol dan bukti integritas. |
| Performance Optimization | Ukur LCP, CLS, transfer awal dan interaksi dengan metode yang dijelaskan. |
| Resource Efficiency | Font dan aset lokal, MP4 menunggu permintaan pengguna. Uji memori terbatas pada komponen yang dinyatakan. |
| Comprehensive Testability | Pisahkan kasus model dan antarmuka, media, regresi RC4 dan pengujian pengemasan. |
| Zero Known Bugs | Catat temuan dan pengujian ulang. Tidak ada jaminan bebas cacat di luar pengamatan. |
| Zero Known Regressions | Bandingkan rute, ID elemen, berkas dan komponen lama serta perilaku utama. |
| Lazy Interaction with Full Production | Navigasi kontekstual, bagian bertahap, progres lokal, pencarian dan daftar terbatas per halaman. |
| Production Readiness | Putuskan berdasarkan bukti tiap tahap. HOLD berlaku untuk pradeployment dan penerimaan publik. |

### Perangkat dan bukti

- Runtime situs tidak memiliki dependensi paket yang diunduh saat dibuka. Build memakai Python dari pustaka standar. Versi perangkat uji dan sistem dicatat pada evidence/release/integrity.json dan engines.json.
- Pemeriksaan penuh menggunakan Python, Playwright beserta browser, lxml, Node, pemeriksa axe, ffmpeg dan ffprobe yang tersedia secara lokal. Beberapa skrip lama bergantung pada jalur executable, arsip RC4, bahan mentah terverifikasi atau berkas kunci eksternal. Perangkat dan kumpulan sumber eksternal tersebut tidak menjadi prasyarat penggunaan website. Tidak ada pemindaian basis advisori daring di rilis ini.
- qa/evaluate.py memeriksa laporan uji yang telah dihasilkan. qa/registers.py memeriksa syarat bukti sebelum menulis register. Jalankan pengujian yang mengubah berkas pada direktori kerja terpisah. Jangan menjalankan kembali pipeline pengadaan atau generator laporan RC4 terhadap hasil final.
- Untuk ulang lokal gunakan python -B -X utf8 qa/interactions.py, qa/early_search.py, qa/environment.py atau qa/journeys.py full dengan awalan Python yang sama. qa/source_reconciliation.py memerlukan enam direktori sumber asli. qa/integrity.py memerlukan ZIP RC4. qa/visual.py memerlukan website hasil ekstraksi RC4. Lokasi pelaksanaan pada commands.json relatif terhadap akar paket.
- File arsip pelajaran dan contoh .php, .js atau perintah agent merupakan teks yang dibaca peserta. Jangan mengaktifkan interpreter untuk contoh di server statis. Situs tidak menjalankan prompt maupun program yang disalin peserta. Data latihan yang dibuat sendiri dapat berisi informasi pribadi. Gunakan data sintetis.

### Pembatasan bukti keamanan

Cakupan meliputi pola rahasia, pemisahan jalur publik, literal penanda HTML, tujuan pemuatan, CSP, kontrol lokal, pengolahan data pengguna, MIME dan kesalahan 404. Layanan publik tidak tersedia. Belum ada audit konfigurasi produksi, daftar komponen host atau tinjauan kerentanan terbaru. Header contoh harus diuji ulang pada target yang disetujui.

### Urutan pengujian kandidat

1. Gunakan salinan kerja dengan arsip yang cocok. Jalankan src/build.py lalu tests/validate.py. Generator mengeluarkan proyek VC04 dan arsip unduhan dari implementasi yang sama. Satu patch agenda divalidasi terhadap hash awal dan hash sesudahnya dalam qa/integrity.py serta qa/nonreg7.py.
2. Bukti perintah sebenarnya, waktu, versi build dan status keluar terdapat di evidence/release7/process-log.json dan execution.json. Perintah yang memuat emergency/ dijalankan dari direktori induk. raw/ berisi enam sumber terverifikasi. recovered-inputs/ berisi ZIP, revision/website adalah situs yang cocok dengan FINAL_REVISI. working/before/website dan ZIP RC4 menjadi acuan historis. engines/ dan tools-local/ adalah alat lokal. Pustaka Typescript, pypdf dan Chromium, Firefox serta WebKit diperlukan untuk sebagian tes. Jangan mengeksekusi contoh kode sumber luar.
3. Untuk audit sumber jalankan rekonsiliasi awal, spans.py, archive_check.py, symbols.py, dair_review.py, members.py dan source_release.py sesuai catatan perintah. Hasil tahap antara mempertahankan antrean sebelum telaah editorial. Pemetaan terakhir ada di evidence/final.
4. Verifikasi nonreg7.py dengan ZIP FINAL_REVISI. operational7.py menerima lokasi FFprobe dan FFmpeg. Jalankan atlas7.py dengan situs sebelum perubahan saat beban lain berhenti. scripts di qa/ menguji situs lokal. Tidak ada dependensi runtime terhadap Playwright atau pustaka pengujian.
5. qa/trial.py membekukan salinan pengujian dan menjalankan qa/package.py trial. Setelah semua pemeriksaan, jalankan qa/evaluate.py, qa/candidate7.py, qa/records7.py, qa/release_checks.py dan qa/reports7.py. Skrip terakhir menulis indeks bukti rilis. qa/stage7.py begin menyimpan masukan tetap. qa/stage7.py seal melalui qa/package.py memeriksa dan menolak menimpa ZIP yang sudah ada. Mode verify mengulang verifikasi dari berkas ZIP.
6. qa/registers.py, qa/revision_checks.py, qa/revision_diff.py, qa/compare.py dan qa/reports.py adalah pemeriksa generasi sebelumnya. Jangan membangkitkan laporan kandidat dengan skrip tersebut. Pertahankan bukti sumber, laporan asli dan daftar perubahan di luar root publik.

### Komponen baru

src/fieldwork.py merender kelompok latihan tervalidasi dengan pengungkapan HTML native dan escaping. Berkas data berada di src/curriculum/fieldwork.json. Atlas hanya mengindeks saat pencarian berisi teks. Pemulihan draf antarhalaman dan preferensi lokal diperiksa sebelum dipakai. Tes kegagalan dan pemulihan ada di evidence/release7/gen/security. Setiap perubahan baru menuntut build dan pengujian ulang.
