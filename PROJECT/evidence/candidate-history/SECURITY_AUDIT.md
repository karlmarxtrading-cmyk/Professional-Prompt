# Tinjauan keamanan lokal

Scope kandidat fa30417d4153f482fa63db3e1ee80915efd4e21e0cf0d205a607b5526009ac78. Pemeriksa internal Codex AI pada 2026-12-13T23:56:44.381423+00:00. Temuan di bawah berlaku untuk kondisi lokal yang dijalankan. Tidak ada pengujian terhadap domain eksternal.

| Mesin | Observasi lulus | Galat halaman | Berkas di evidence/release7/gen/security |
| --- | ---: | ---: | --- |
| Chromium 159.0.8154.6 | 60 | 0 | after.json |
| Firefox 159.0 | 60 | 0 | after-firefox.json |
| WebKit 27.2 | 60 | 0 | after-webkit.json |

- Draf bahasa rusak sebelumnya menghasilkan dua galat halaman pada uji terisolasi. Pemulihan sekarang memvalidasi bahasa, halaman, waktu, indeks dan daftar opsi sebelum mengubah kolom. Draf tidak sah dibuang. Uji awal menghasilkan 39 dari 60 observasi sesuai.
- Tab lain harus menghormati persetujuan simpan. Aplikasi memeriksa izin saat menulis, membuang salinan sementara yang tidak diizinkan dan menghindari penimpaan data saat sekadar membuka halaman.
- VC04 memvalidasi jenis, panjang judul dan kalender Gregorian saat membaca maupun menyimpan. Pada uji pertama, WebKit menerima 30 Februari dan masukan non-tanggal. Bukti di evidence/release7/interim/after-webkit.json. Validasi mandiri atas bulan, hari dan tahun kabisat digunakan pada situs dan ZIP demonstrasi. Dua hash revisi skrip dan perubahan baris dikunci. Lihat VC04.patch.
- Audit statis membaca 1772 HTML dan 240 anggota dari 20 ZIP proyek. Jumlah temuan pola yang dicatat 0. Pengecekan meliputi rujukan sumber daya, tujuan navigasi, URL, penanganan input, CSP dan pemisahan berkas. Tidak ada kredensial yang terdeteksi dengan pola pada cakupan ini. GM099 asli disimpan privat. Tampilan adaptasi tidak mengungkap teks sumber yang dibatasi.
- Kebijakan self, larangan objek, bingkai, pengiriman formulir dan nosniff diperiksa di server pratinjau. Root privat ditolak. 11 jalur di luar isi yang boleh disajikan memberi 404. Browser memakai berkas lokal dan profil sementara. Tidak ada layanan aplikasi, basis data atau API produksi yang perlu dijalankan.
- Parser dan alat pengujian hanya dibutuhkan untuk QA. Tinjauan ini tidak memeriksa advisori terbaru secara daring. Uji host, TLS, aturan cache, kontrol akses dan otorisasi penerbitan harus dilakukan pada target yang disetujui. Tidak ada jaminan bebas kelemahan di luar cakupan.

Uraian perubahan pertama di gen/security/README.md adalah riwayat sebelum validasi eksplisit kalender. Pengujian ulang membaca skrip hasil build langsung, tanpa overlay. Bukti final dipetakan di execution.json.
