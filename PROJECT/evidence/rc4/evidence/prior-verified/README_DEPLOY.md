# Menjalankan Jago Prompt Professional Academy

Ekstrak arsip ke folder lokal yang pendek, lalu buka terminal di folder yang memuat README ini. Gunakan Python 3.12 atau lebih baru. Pengujian utama menggunakan Windows dan Python 3.15.2.

## Pratinjau

    python -B -X utf8 tests/serve.py --port 8000

Buka [beranda Indonesia](http://127.0.0.1:8000/) atau [English home](http://127.0.0.1:8000/en/). Hentikan dengan Ctrl+C. Server memakai antarmuka loopback dan hanya melayani website/. Membuka HTML melalui file lokal dapat membatasi pencarian, salin, unduhan dan penyimpanan. Situs tidak membutuhkan akun atau kunci API. Gunakan peramban modern dengan JavaScript untuk interaksi penuh.

## Membangun ulang tanpa internet

Gunakan direktori tujuan baru yang kosong. Generator juga menyiapkan ulang salinan proyek di projects/. Untuk menjaga arsip referensi, jalankan proses berikut pada salinan ekstraksi terpisah.

    python -B -X utf8 src/build.py --out rebuilt
    python -B -X utf8 tests/serve.py --root rebuilt --port 8001

Untuk membandingkan semua berkas hasil dengan manifest versi yang diuji, jalankan perintah berikut di folder yang sama.

    python -B -X utf8 -c "import sys,pathlib;sys.path.insert(0,'tests');from validate import tree,treeID,get,E;x=tree(pathlib.Path('rebuilt'));assert x==get(E/'website-hashes.json');print(treeID(x))"

Nilai acuan berada dalam evidence/final/build_identity.json. File media sudah tersimpan. Reproduksi tidak menjalankan generator media, notebook maupun kode dari repositori referensi.

## Verifikasi arsip luar

Letakkan arsip asli satu tingkat di atas folder ekstraksi, atau ganti argumen terakhir dengan lokasi arsip tersebut. Pemeriksa membuka ZIP untuk membaca, memeriksa CRC, nama, seluruh SHA-256, ringkasan bukti dan identitas website. SHA256SUMS.txt mengecualikan dirinya sendiri agar tidak sirkular.

    python -B -X utf8 tests/archive.py ../HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_FINAL_TERVERIFIKASI.zip

Jika Playwright dan Chromium lokal sudah tersedia, pemeriksaan berikut juga mengekstrak ke direktori sementara, membangun ulang ke folder kosong, membandingkan seluruh digest dan menguji 30 kunjungan di server loopback. Jalankan hanya untuk salinan arsip yang dipercaya. Jangan menjalankan program dari ZIP yang tidak dikenal.

    python -B -X utf8 tests/check_extraction.py ../HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_FINAL_TERVERIFIKASI.zip

## Batas publikasi

Pemilik menetapkan penggunaan lokal tanpa publikasi. Status peluncuran publik tetap HOLD. Versi lokal memakai noindex, follow dan robots.txt membatasi perayapan. Direktif ini tidak melindungi dokumen privat. Seluruh akses selama pengerjaan dibatasi ke perangkat lokal untuk situs ini. Jika pemilik menyetujui rilis di kemudian hari, pilih **hanya isi website/** sebagai akar domain. Jangan publikasikan direktori induk atau arsip pengiriman lengkap. Materi sumber, pemberian izin, data privat dan catatan penilaian harus tetap di luar akar web.

- Ukuran terukur 78.391.147 byte dalam 2.994 berkas. Berkas terbesar 858.260 byte. Bandingkan jumlah berkas, ukuran per berkas dan total transfer dengan batas paket hosting yang dipilih. Perhitungan ini hanya untuk hasil saat ini.
- Pertahankan kapitalisasi nama, index.html per direktori, teks UTF-8 serta MIME yang benar untuk JS, CSS, JSON, WebP, WOFF2, MP4, WAV, WebVTT dan ZIP. Sajikan 404.html atau en/404.html dengan status HTTP 404. Jangan mengarahkan semua URL ke beranda.
- Aktifkan HTTPS, dukungan Range 206 untuk MP4 dan header kebijakan konten yang setara dengan tests/serve.py. Verifikasi navigasi, perpindahan bahasa, penyalinan, penyimpanan, pengunduhan, takarir dan pemutaran pada host sasaran. Pengujian lokal tidak mencakup CDN, HTTPS publik, kuota aktual akun atau perubahan jalur dasar.
- Simpan versi sebelumnya dengan digest dan uji pemulihan sebelum mengganti rilis. Keputusan domain, hak penggunaan, merek dan pengindeksan harus dicatat oleh pemilik sebelum rilis.

## Kesesuaian ukuran situs

Pemeriksaan NEW-PERF02 memakai isi website/ saja. Inventaris evidence/final/recovery/deployment-files.csv memuat jumlah byte dan SHA-256 untuk setiap jalur. Hasil perhitungan dan rekaman respons lokal tersimpan dalam limits.json di folder yang sama. Dua pembanding publik berikut dipilih untuk pemeriksaan kapasitas tanpa menentukan host.

- [Cloudflare Pages, batas platform](https://developers.cloudflare.com/pages/platform/limits/) memuat batas 20.000 berkas untuk paket Free dan 25 MiB per aset. Situs memiliki 2.994 berkas dengan ukuran terbesar 858.260 byte. Pemeriksaan hanya membandingkan batas keluaran build, bukan batas metode unggah tertentu.
- [GitHub Pages, batas ukuran situs](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) mencantumkan batas situs terbit 1 GB. Dengan ambang konservatif 1.000.000.000 byte, isi website/ sebesar 78.391.147 byte berada di bawah batas tersebut.

Pemeriksaan pada 13 Desember 2026 bersifat lokal. Tidak ada akun, unggahan atau uji ke domain publik. Hasil ini tidak menetapkan kelayakan menurut syarat layanan, penggunaan komersial, biaya akun, bandwidth atau konfigurasi CDN penyedia. Enam gerbang publikasi tetap ditahan.
