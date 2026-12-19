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

### Urutan pengujian revisi

1. Ekstrak ke direktori baru. Jalankan perintah dari akar paket. Hanya sajikan website/ melalui tests/serve.py. Alat terpisah qa/review.py menyajikan antarmuka peninjau pada loopback dan menolak permintaan Host lain. Alat ini tidak menerima unggahan, tidak menyimpan catatan dan tidak menjadi dependensi situs.
2. Bangun melalui python -B -X utf8 src/build.py lalu jalankan tests/validate.py. Periksa bukti dan perintah aktual di evidence/release8/execution.json serta process-log.json. Lokasi folder sealed/ di log adalah akar paket pada mesin pengujian. Nama executable, lokasi utilitas lokal dan jalur sumber dapat berbeda di mesin lain.
3. Jalankan qa/nonreg8.py dengan ZIP RELEASE_CANDIDATE asli, qa/integrity.py dengan ZIP RC4 dan qa/visual8.py serta qa/atlas8.py dengan direktori website dari kandidat asli yang belum diubah. Jalankan pengukuran performa tanpa uji lain. qa/operational7.py menerima jalur FFprobe lalu FFmpeg. Jalankan qa/rights8.py setelahnya. Prosedur sumber membutuhkan enam direktori raw dan ZIP asli dalam recovered-inputs.
4. qa/locale8.py menggunakan lxml. Jalankan qa/semantics8.py, qa/access8.py dan qa/review_test.py untuk regresi bahasa, aksesibilitas dan alat telaah. Profil pengujian Playwright bersifat sementara. Mesin Firefox dan WebKit dapat diambil dari instalasi Playwright atau folder engines setempat. Tidak ada pemasangan otomatis. Laporan access8.json merujuk pada otomasi saja. Untuk hasil uji petik suara, baca bagian berikut dan UI_UX_REPORT.md. Skenario lanjutan bersama manusia ada di HUMAN_VALIDATION.md.
5. qa/trial.py membangun paket uji dan menjalankan validasi hasil ekstraksi. qa/candidate8.py membaca bukti build dan memeriksa cap waktu putaran ini. qa/report8.py menyusun hasilnya. Untuk reproduksi putaran independen, gunakan waktu awal build aktual dan masukan yang diverifikasi. Skrip lama dengan akhiran 7 yang menyusun laporan berlaku bagi riwayat sebelumnya. Jangan menimpanya pada salinan audit.
6. qa/package.py final menolak menimpa keluaran yang ada. Perintah verify dalam README_DEPLOY.md memeriksa ZIP yang sudah disegel. SHA-256 berkas ZIP lengkap disampaikan terpisah dari isi arsip untuk menghindari referensi ke diri sendiri.

### Perubahan runtime

src/build.py menata tingkat judul relatif terhadap halaman dengan mempertahankan ID sumber, menamai bagian pencarian serta memberi bahasa masing-masing opsi prompt. src/academy.py dan src/masterclass.py memberi bahasa pada draf, contoh dan istilah baku. src/static/js/app.js mengelola visibilitas menu saat fokus keluar, relasi pesan validasi dan bahasa versi terpilih. search.js dan decisions.js menangani bentuk tunggal dalam bahasa Inggris. education.css menjaga skala judul sumber setelah perubahan struktur. Seluruh fitur berasal dari keluaran statis. Catatan telaah tidak dikirim ke situs.

### Aktivasi cepat pada panel media

Pengendali dalam portfolio.js menyiapkan panel terbuka ketika perintah putar mencapai fase capture. Pemasangan komponen idempoten. Saat toggle menyusul, komponen yang sudah ada tidak dipasang ulang. Muatan video tetap menunggu aktivasi. Jalankan qa/race8.py after untuk memeriksa 48 urutan cepat. Bukti sebelum koreksi diambil dari build pertama, sehingga menjalankan mode awal pada versi yang telah diperbaiki tidak akan mereproduksi kode lama.

### Posisi pengamatan video

Setiap pilihan menyimpan waktu sasaran dan batas dua kali koreksi. Gunakan qa/panel8.py pada Chromium, Firefox dan WebKit serta qa/seek8.py dengan argumen folder website dari kandidat masukan. Keduanya memeriksa waktu pada pemutar native. Jika pengguna telah berinteraksi kembali atau memulai putar, sasaran lama tidak boleh mengubah posisi pengguna.

### Bukti pembaca layar dan batas reproduksi

Pada revisi ini, uji B13 dijalankan pada 14 Desember 2026 sekitar 13.53 WIB dalam profil Microsoft Edge sementara. Windows Narrator aktif. Codex AI melakukan uji petik dengan keyboard dan mendengarkan hasil aktualnya. File access8.json memiliki manual_screen_reader bernilai false karena skrip itu hanya menguji browser. Catatan suara berada terpisah di evidence/release8/reader-listening.json. File reader-live-events.json hanya merekam kejadian di halaman. Peninjau dapat membandingkan hasil dengan urutan pada UI_UX_REPORT.md. Catatan reader-attempts.json dan reader-events.json dari percobaan pertama tetap ada sebagai riwayat.

Untuk mengulangi uji secara terpisah, buka salinan hasil ekstraksi. Jalankan pembaca layar dan perintah berikut. Jangan mengubah arsip bukti asli.

~~~powershell
python -B -X utf8 qa/reader_live.py edge
~~~

Buka latihan, arahkan fokus ke judulnya, ikuti tindakan pada UI_UX_REPORT.md lalu tutup jendela sementara. Sesi ini hanya menyediakan pelacakan peristiwa DOM. Ucapan perlu dinilai secara terpisah. Untuk memeriksa konsistensi bukti sesi yang dikemas, jalankan qa/speech8.py sesudah laporan browser dan process-log.json tersedia pada salinan kerja. Skrip memeriksa hash, urutan dan keterkaitan, kemudian menulis matriks. Skrip tidak menilai suara. Timestamp, ambang kelayakan waktu, sampel ucapan, sidik arsip, dan daftar percobaan pada skrip audit versi ini terikat putaran uji yang dikemas. Rilis baru memerlukan bukti baru.
