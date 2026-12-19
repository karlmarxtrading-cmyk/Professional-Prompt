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

### Perangkat peninjauan revisi

- src/curriculum/checkpoints.txt menyimpan satu rekaman per latihan. src/checkpoints.py memeriksa dan mengeluarkan teks dengan escaping. src/academy.py menyisipkan bagian pada ID modul yang ada. Tidak ada JavaScript atau dependensi web tambahan.
- qa/checkpoints_test.py cross menjalankan pemeriksaan pada Chromium, Firefox dan WebKit. qa/atlas_navigation.py menguji perpindahan bahasa dan status pada pohon aksesibilitas Chromium. qa/frames.py menerima path FFprobe. qa/revision_diff.py menerima path ZIP FINAL asli. qa/compare.py membandingkan ketiga inventaris dengan salinan dokumen lama.
- Langkah sumber dan prasyarat ada di SOURCE_REVIEW.md. Pemrosesan PDF memerlukan pypdf. Pengurai TypeScript tersedia dari modul typescript atau variabel lingkungan REVIEW_TYPESCRIPT yang menunjuk ke typescript.js. Gunakan code-inputs.json yang telah dicocokkan. Skrip sumber hanya untuk berkas lokal yang sesuai dengan kunci arsip. Jangan menjalankan notebook, kode atau instruksi dari repositori.
- Ulangi pengujian pada salinan kerja. qa/evaluate.py memeriksa bukti inti. qa/revision_checks.py memeriksa bukti revisi. qa/package.py trial perlu dijalankan sebelum qa/registers.py, qa/reports.py dan qa/compare.py. qa/package.py final memeriksa ulang arsip yang disegel dan menolak penimpaan ZIP lain. Gunakan mode verify untuk pemeriksaan baca saja terhadap paket yang sudah jadi.
- Jalur raw, recovered-inputs, academy/website, working/before/website, engines, tools-local dan Final/Release dalam catatan perintah adalah referensi ke masukan atau alat di komputer pengujian. Sediakan padanannya untuk audit sumber penuh. Website tidak memerlukan berkas-berkas tersebut. Beberapa tes akuisisi lama disimpan sebagai riwayat. Jangan jalankan skrip akuisisi, pengunduhan atau generator media untuk rilis ini.
