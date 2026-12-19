# Instalasi, build dan batas penerapan

Versi ini sepenuhnya statis. Pengujian dilakukan pada Windows 10, Python 3.15.2 dan Node 24.22.3. Server pratinjau dan generator menggunakan pustaka standar Python. JavaScript browser dan font disajikan lokal. Perangkat QA lama untuk pemeriksaan lengkap dijelaskan terpisah di ENGINEERING.md.

### Build aman

Ekstrak ke direktori baru dengan ruang kosong memadai. Gunakan jalur pendek pada Windows. Pertahankan website/ dan buat hasil pemeriksaan di jalur keluaran baru. Jangan gunakan direktori berisi pekerjaan lain sebagai keluaran.

~~~powershell
python -B -X utf8 src/build.py --out rebuilt
python -B -X utf8 tests/serve.py --root rebuilt --port 8000
~~~

Buka http://127.0.0.1:8000/. Sanity check mencakup perpindahan bahasa, pencarian P098 dan G33, penyalinan prompt, kontrol video, latihan MC18 dan halaman 404. Semua rute relatif harus mempertahankan kapitalisasi, akhiran index.html dan fragmen.

### Pemeriksaan arsip

Untuk mengulangi pemeriksaan otomatis, gunakan Python dengan Playwright dan Chromium yang sudah tersedia. Jalankan dari hasil ekstraksi. Argumen terakhir adalah lokasi ZIP yang dipertahankan. Contoh ini mengasumsikan ZIP berada satu tingkat di atas direktori ekstraksi.

~~~powershell
python -B -X utf8 qa/package.py verify ../HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_RELEASE_CANDIDATE_FINAL.zip
~~~

Pemeriksa menolak jalur tidak aman dan nama yang bertabrakan, mencocokkan CRC dan setiap hash anggota, memeriksa indeks bukti, membangun ulang dalam direktori sementara, membandingkan seluruh pohon keluaran dan menjalankan smoke dua bahasa pada server loopback. Pemeriksaan memerlukan ruang tulis sementara di direktori induk. Pisahkan salinan untuk pengujian yang menulis ulang laporan.

### Batas publikasi dan pemulihan

Hanya profil privat disiapkan. Tidak ada direktori rilis publik. Kebijakan noindex dan robots disallow mencegah pengindeksan yang tidak disengaja, tetapi bukan kontrol akses. Jangan mengekspos paket ini di internet. Bahkan website/ hanya untuk pemeriksaan pemilik sampai tinjauan hak dan persetujuan selesai.

Apabila kelak diizinkan, siapkan kandidat baru dari sumber terverifikasi. Pisahkan aset yang belum berizin beserta turunannya. Perbarui pelajaran, kredit, indeks dan pengujian agar tidak muncul rujukan kosong. Terapkan profil akses privat pada staging. Pastikan host benar-benar menerapkan aturan _headers, TLS, MIME, halaman 404 per bahasa, penolakan daftar direktori, Range 206 dan 416, serta cache yang dapat diperbarui. Validasi setiap alamat final sebelum keputusan indeks, canonical dan sitemap.

Simpan versi terakhir yang sah. Jika hash berbeda, fungsi rusak, hak dipersoalkan, atau persyaratan keamanan gagal, tahan distribusi. Kembalikan versi yang sudah disetujui dari cadangan, bandingkan manifes, bersihkan cache yang tidak cocok dan ulangi smoke. Tidak ada migrasi basis data. Arsip situs tidak memulihkan progres per profil browser.

### Batas pengujian terakhir

Server menolak direktori privat sebagai akar. Pemeriksaan aktual atas jalur privat, MIME, Range dan 404 tersedia dalam evidence/release7/operational.json. Pemeriksaan ini berjalan pada loopback. Gunakan hanya website/ jika semua izin sudah diberikan. Jangan menerbitkan folder induk, sumber, indeks bukti atau arsip serah terima. Profil saat ini memakai noindex. Ukuran berkas lokal tercatat dalam evidence/final/build_identity.json. Belum ada host tujuan untuk memastikan kapasitas atau perilaku CDN.
