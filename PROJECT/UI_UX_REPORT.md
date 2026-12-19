# Pengalaman belajar, bahasa dan aksesibilitas

## Perubahan teruji

- Menu seluler menutup saat fokus keluar dari navigasi. Escape kembali ke tombol pembuka. Rujukan galat kolom wajib ikut dilepas saat isian sudah lengkap.
- Editor dan pratinjau memakai bahasa versi prompt yang dipilih. Draf berbahasa Inggris serta contoh berbahasa Indonesia diberi penanda bahasa tersendiri. Hasil tunggal bahasa Inggris memakai kata result.
- Pemeriksaan awal mencatat 90 lompatan tingkat judul dalam 1.772 halaman statis. Judul materi lama sekarang mengikuti induk masing-masing. Pustaka dan daftar pencarian mendapat judul bagian yang bisa dikenali pembaca layar. Urutan heading hasil akhir diperiksa di qa/nonreg8.py dan qa/locale8.py.
- Antarmuka peninjau berdiri sendiri. Tombol, pencarian, nama halaman, tema sistem, pemisahan bahasa, catatan serta ekspor dan impor diuji pada 320 dan 1.280 piksel. Temuan saat pilot mengenai tautan tersembunyi diselesaikan sebelum pengujian ulang.

## Hasil yang dapat ditelusuri

| Cakupan | Hasil | Bukti |
|---|---|---|
| Mobilitas keyboard | 19178 dari 19178 kontrol pada 324 keadaan | evidence/final/parity/keyboard.json |
| Perbaikan khusus | 48 pemeriksaan, 22 audit axe, tiga mesin browser | evidence/release8/access8.json |
| Latihan penerapan | 752 keadaan, 94 perpindahan bahasa, 108 audit axe | evidence/release7/fieldwork.json |
| Latihan Atlas | 336 keadaan dan 42 transisi | evidence/revision/checks.json dan navigation.json |
| Pasangan rute | 886 pasangan, 25788 kontrol dan 23562 atribut label, petunjuk atau alt yang dihitung dari HTML | evidence/release8/language-structure.csv |
| Versi prompt | 1780 opsi dan 130 draf sesuai bahasa sumber | evidence/release8/locale8.json |

Nama Prompt Builder, Prompt Academy, Professional Vibe Coding dan 50 Production Readiness Gates dipertahankan sebagai nama modul resmi pada kedua versi. Teks pelajaran, deskripsi dan petunjuk diperiksa terpisah. Dua naskah asli berbahasa Hindi dan Korea masing-masing menyediakan tiga opsi versi. Kode, ID, nama alat, istilah baku, kredit dan kutipan sumber dipertahankan. Bukti telaah internal 47 pasangan latihan terdapat pada evidence/release8/semantic-notes.csv.

## Pembandingan visual

Pada 28 pasang tangkapan layar, 1 pasangan memiliki piksel berbeda di atas toleransi empat per kanal. Daftar berikut memuat rute, lebar, bahasa, tema dan jumlah piksel. Semua hasil disimpan di evidence/release/visual.json.

[["VC08", 1366, "id", "dark", 167]]

Selisih pada VC08 hanya terlihat dalam kotak logo 52 × 52 piksel, dari (99,12) sampai (150,63). Pada tiga pembandingan ulang setelah pemuatan gambar, jumlah piksel yang berbeda adalah 0, 167 dan 167 dari 1.174.760. Hash PNG, tag gambar, dimensi dan posisi kontrol header identik. Tidak ditemukan perubahan aset maupun pergeseran kontrol. Penyebab variasi piksel belum dipastikan. Rincian ada di evidence/release8/visual-detail.json dan visual-logo.json.

## Aktivasi panel video

Pada uji VID004C, dua Enter dikirim berturut-turut. Panel yang sudah terbuka kini menyiapkan handler sebelum tombol menerima klik. Video tetap menunggu permintaan. Perbandingan ada di evidence/release8/race-diagnostic.json dan race-after.json. Seluruh sembilan kegagalan awal muncul sebelum peristiwa toggle.

## Batas pengujian

Tidak ada pelanggaran serious atau critical pada audit axe yang digunakan untuk keputusan. Sebanyak 4 pemeriksaan aturan dasar belum konklusif melalui otomatisasi. Percobaan awal dalam reader-events.json dan reader-attempts.json berasal dari build pertama. Sesi berikut dilakukan pada build yang dikirim. Belum ada persetujuan visual pemilik, hasil uji perangkat seluler fisik, atau penilaian editor manusia.

### Uji petik ucapan aktual

Codex AI mengendalikan Microsoft Edge 159.0.4402.55 dengan profil sementara dan mendengarkan Windows Narrator di Windows 10. Jalur lokal en/academy/pa08/index.html#fieldwork-B13. Satu sesi keluaran sistem berdurasi audio sekitar 16,62 detik. Tidak ada mikrofon, perubahan volume atau rekaman di arsip. Percobaan ini memenuhi permintaan uji petik pada kontrak NEW-A11Y01. Kontrak NEW-I18N01 masih membutuhkan editor manusia.

| Tindakan setelah B13 dibuka | Potongan ucapan yang terdengar | Hasil |
|---|---|---|
| Tab | Test your judgment … plus compare your answer | Bagian dan kontrol jawaban dapat dikenali. Simbol plus ikut terdengar. |
| Enter | Compare your answer check the boundary before asking for a proof | Nama dengan konteks sesuai. Jejak mencatat jawaban terbuka. |
| Shift+Tab | Check the boundary before asking for a proof … disclosure triangle … expanded | Nama, peran dan status terbuka sesuai dengan induk yang kembali mendapat fokus. |
| Enter | Plus check the boundary before asking for a … | DOM mencatat penutupan. Ucapan terpotong. Status tertutup secara lisan tidak dinilai. |

Urutan diperiksa dari isi ucapan dan peristiwa. Panjang sampel audio berbeda dari waktu dinding desktop. Tidak ada pengukuran latensi suara, pelafalan Indonesia, seluruh pesan dinamis, atau sertifikasi WCAG. Catatan pengamatan ada di evidence/release8/reader-listening.json dan peristiwa aplikasi di reader-live-events.json. Jalankan qa/reader_live.py edge pada salinan terpisah untuk memfokuskan kontrol. Skrip merekam peristiwa halaman saja. Jalankan pembaca layar secara terpisah, lakukan tindakan di tabel, kemudian tutup jendela uji. Penelaah perlu mendengar ucapan secara langsung.
