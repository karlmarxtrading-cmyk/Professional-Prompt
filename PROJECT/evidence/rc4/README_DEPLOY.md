# Menjalankan dan memeriksa Jago Prompt RC4

**Hanya direktori website/ yang boleh menjadi akar web.** Gunakan arsip yang diekstrak pada direktori baru. Paket ini ditujukan untuk penilaian lokal. Aset privat, sumber dan bukti audit berada di luar website/. Jangan menyerahkan seluruh ZIP ini kepada host.

## Pratinjau tanpa internet

Dari akar hasil ekstraksi pada Windows, gunakan Python 3 dan jalankan perintah berikut.

    python -B -X utf8 tests/serve.py --port 8000

Buka [beranda](http://127.0.0.1:8000/) atau [latihan gambar](http://127.0.0.1:8000/studio/image/#proof-IMG018). Hentikan server dengan Ctrl+C. Peladen hanya memakai loopback. Gunakan HTTP lokal karena pemuatan data JSON, video sebagian dan izin clipboard bergantung pada lingkungan browser. Aset tersedia tanpa internet ketika peladen ini berjalan. Tidak ada janji kunjungan ulang penuh jika peladen dimatikan. Tautan kredit keluar memerlukan internet saat diklik.

## Validasi penerimaan

Jika ZIP disimpan satu tingkat di atas hasil ekstraksi, jalankan pemeriksaan berikut. Gunakan lokasi aktual ZIP bila berbeda. Jangan gunakan opsi optimasi Python karena pemeriksaan menggunakan assert.

    python -B -X utf8 tests/archive.py ../HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_RC4.zip
    python -B -X utf8 src/build.py --out rebuilt

Perintah pertama memeriksa semua nama, CRC, SHA-256, manifest bukti dan identitas situs. Perintah kedua memerlukan direktori keluaran baru. Tidak ada paket tambahan untuk membangun situs. Untuk pemeriksaan ekstraksi dan navigasi otomatis, pasang Playwright Python dan Chromium yang sesuai pada mesin uji lalu jalankan perintah ini.

    python -B -X utf8 tests/check_extraction.py ../HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_RC4.zip

Pengukuran rinci per berkas tersedia di evidence/final/recovery/deployment-files.csv. Bandingkan jumlah 3.136 berkas, 148.014.708 byte, maksimum 6.551.222 byte, serta identitas di RELEASE_STATUS.md. Pastikan 90 MP4, termasuk dua rekaman demonstrasi, dapat diminta sebagian. Statistik lokal tidak mengukur kinerja jaringan produksi.

## Cloudflare Pages setelah izin pemilik

Tidak ada proyek, akun, domain, repositori atau biaya yang diaktifkan selama pembuatan kandidat ini. Pastikan semua gerbang terkait benar-benar ditutup dan pemilik menyetujui ruang lingkup, hak serta metode akses. Noindex dan robots.txt hanya memberi sinyal kepada perayap. Keduanya tidak menyediakan privasi. Jangan unggah materi yang tidak boleh diakses publik ke URL pratinjau publik.

1. Tinjau [batas Pages](https://developers.cloudflare.com/pages/platform/limits/) lagi sebelum memilih paket. Hasil lokal berada di bawah batas referensi 20.000 berkas dan 25 MiB per berkas. Perangkat unggah berbasis peramban memiliki batas berbeda. Gunakan [integrasi Git](https://developers.cloudflare.com/pages/get-started/git-integration/) atau [Direct Upload melalui Wrangler](https://developers.cloudflare.com/pages/get-started/direct-upload/) sesuai persetujuan. Pilih metode sejak awal dan pahami batas perpindahan metode.
2. Bila GitHub dipilih, buat repositori privat khusus setelah ada izin. Simpan hanya salinan direktori website/ pada akar repositori distribusi. Jangan ikut mengunggah evidence/, ZIP, kredensial atau catatan pemilik. Pilih kerangka None, direktori akar repositori, tanpa kompilasi dan direktori hasil website. Batasi cabang produksi sesuai persetujuan, matikan pratinjau otomatis bila belum diizinkan. Catat commit, ID deployment dan SHA situs.
3. Untuk jalur unggah langsung, pilih proyek yang telah disetujui, gunakan direktori website sebagai satu-satunya masukan dan autentikasi pengguna dari perangkat tepercaya. Konfigurasi contoh nonaktif ada di src/deploy/wrangler.example.toml. Isi nama proyek aktual hanya setelah persetujuan. Jangan memasukkan token dalam berkas atau riwayat Git.
4. Pertahankan _headers dan robots.txt beserta meta robots setiap halaman. Jangan mengaktifkan indeks, analytics, skrip pihak ketiga, pemrosesan URL tambahan atau fallback aplikasi satu halaman. Periksa [aturan header](https://developers.cloudflare.com/pages/configuration/headers/) dan [penyajian halaman](https://developers.cloudflare.com/pages/configuration/serving-pages/). Biarkan pengalihan index.html menuju direktori. Berkas 404.html tingkat atas wajib dipertahankan.
5. Lakukan verifikasi HTTP setelah deployment yang disetujui. Periksa sertifikat dan pengalihan HTTPS, kedua bahasa, tautan fragmen termasuk IMG018, 404 di jalur bertingkat, robots, CSP, nosniff, privasi dan ketidaktersediaan /src serta /evidence. Periksa Content-Type video/mp4, audio/wav, text/vtt, image/webp dan font/woff2. Untuk setiap MP4, periksa status 206, Content-Range dan byte aktual untuk permintaan pada bagian awal dan tengah. Uji seek di perangkat seluler. Cocokkan salinan unduhan dan muatan aset dengan manifest. Periksa log konsol, pengalihan dan cache sesudah pemuatan ulang. Simpan waktu, URL yang diizinkan, bukti respons dan hasil uji pengguna.
6. Uji indeks dan kebijakan merek hanya jika ada izin terpisah. Bila pemilik kelak memilih untuk mengubah noindex, buat build baru, hash baru dan ulangi pengujian. Jangan mengubah arsip yang sudah disegel.

## Pemulihan

Sebelum perubahan, simpan identitas deployment terakhir yang disetujui, konfigurasi, commit dan paket terverifikasi pada media privat. Jika uji kesehatan gagal, hentikan perubahan berikutnya. Pilih deployment produksi sehat melalui [rollback Pages](https://developers.cloudflare.com/pages/configuration/rollbacks/) dan verifikasi kembali semua probe penting. Jika belum pernah ada versi yang disetujui, pertahankan layanan tidak dipublikasikan. Jangan mempromosikan baseline lokal sebagai versi publik tanpa persetujuan.

Untuk versi lokal, ekstrak ZIP baseline utuh di direktori terpisah, validasi dengan pemeriksaannya sendiri, lalu alihkan akar peladen ke website/ di direktori tersebut. Jangan campur dua versi. Bandingkan hash, gambar, bahasa dan CSS. Uji ini dijalankan bolak-balik pada loopback dan direkam dalam evidence/final/closure/pages.json. Prosedur pengujian lengkap membutuhkan ZIP baseline RC3 yang sengaja disimpan terpisah. Akun produksi belum diuji.
