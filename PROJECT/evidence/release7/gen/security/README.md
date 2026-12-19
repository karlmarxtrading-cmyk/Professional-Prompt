# Audit lokal aplikasi dan penyimpanan

Tinjauan ini dibatasi pada kode aplikasi Jago Prompt dan berkas yang disiapkan untuk peramban. Tidak ada publikasi, panggilan penyedia AI, pengujian sistem luar atau pembacaan profil pengguna. Tinjauan ini terpisah dari NEW-SRC02.

## Bukti sebelum dan sesudah penggantian tiga skrip

Untuk mengisolasi efek perubahan, pengujian Chromium 159.0.8154.6 menggunakan berkas halaman yang sama untuk kedua percobaan. Semua permintaan halaman dipenuhi oleh pembaca berkas setempat melalui Playwright. Profil pengujian terpisah memuat data buatan yang tidak sensitif. Peramban tidak terhubung ke situs publik.

| Lingkup | Observasi sesuai | Galat halaman tanpa penanganan | Permintaan di luar batas |
| --- | ---: | ---: | ---: |
| Salinan awal emergency, `baseline-emergency.json` | 39/60 | 2 | 0 |
| Salinan sama dengan tiga skrip pengganti, `overlay-emergency.json` | 60/60 | 0 | 0 |
| Salinan revision dengan tiga skrip awal yang identik, `initial-reviewed.json` | 39/60 | 2 | 0 |
| Salinan revision dengan tiga skrip pengganti, `overlay-corrected.json` | 60/60 | 0 | 0 |

Perubahan dipasok langsung saat permintaan JavaScript pada dua uji pengganti. Hasil tersebut berlaku untuk kombinasi skrip dan halaman pada saat pengukuran. Verifikasi akhir harus membaca keluaran build tanpa opsi `--overlay`. JSON hasil mencantumkan SHA-256 JavaScript yang benar-benar dibaca. Sebagian observasi menguji beberapa gejala dari satu kekeliruan yang sama. Jumlah observasi gagal tidak dapat diartikan sebagai jumlah cacat berbeda atau jumlah gerbang penerimaan.

Catatan diagnostik `overlay-review.json` berasal dari versi awal tes dengan 58 observasi. Satu ekspektasi pengujian itu keliru karena perpindahan bahasa kedua oleh pengguna berhak membawa draf aktif lagi. Versi yang digunakan pada tabel memeriksa bahwa setiap perpindahan mengonsumsi salinan sementaranya, perpindahan eksplisit berikutnya tetap menjaga draf, dan pembukaan halaman biasa tidak membawa teks lama.

## Temuan dan dasar perubahan

1. Pemulihan draf di `js/app.js` dapat mengirim pilihan mode yang tidak tersedia ke `js/labs.js`. Ketika semua kelompok tersembunyi, pemilihan bidang gagal. Validasi kini memeriksa halaman, bahasa, waktu, bentuk pasangan, indeks, pengulangan indeks dan pilihan yang tersedia sebelum perubahan diteruskan. Draf yang rusak dibuang. Masukan Unicode dan tanda baca diuji sebagai teks biasa.
2. Tab kedua dapat tetap menyimpan perubahan setelah izin penyimpanan dimatikan di tab pengaturan. Pemeriksaan ulang sebelum menulis, penanganan perubahan lintas tab dan penghapusan draf sementara menjaga batas ini. `js/theme.js` mengabaikan tema lama saat penyimpanan dinonaktifkan. Tes mencakup pemulihan izin serta kegagalan menulis yang disimulasikan dalam profil sementara.
3. Agenda VC04 di `js/demos.js` semula menerima nama kosong dan tanggal yang tidak mungkin. Render awal juga bisa menimpa data tersimpan yang gagal dibaca. Pemeriksaan pasangan, isi nama dan validitas tanggal dilakukan sebelum menampilkan tugas. Pembacaan saja tidak menimpa isian lama. Kasus uji mencakup 29 Februari yang sah, penyuntingan dan penghapusan.
4. Batas lain yang diperiksa meliputi tampilan teks dengan `textContent` atau `value`, penggantian token sekali jalan, pengodean nama berkas saat pembacaan teks lokal dan penanganan awalan formula pada ekspor CSV pelatihan. Pemeriksaan ini menilai jalur terkait pada kode saat ditinjau. Tautan eksternal hanya diperiksa struktur dan cara pembukaannya.

## Inventaris statis

`static-candidate.json` berasal dari salinan emergency sebelum penggantian skrip. Terdapat 3.180 berkas web, 1.772 halaman, 13 skrip utama, 3.852 tujuan dalam data navigasi, dan 25.466 rujukan sumber daya. Sebanyak 20 ZIP proyek pelajar berisi 240 anggota. Semuanya dibaca dengan pemeriksaan CRC dan dibandingkan dengan berkas kerja proyek. Sebanyak 60 halaman di dalam ZIP tersebut mendapat pemeriksaan kebijakan tersendiri. Berkas `static-before.json` merujuk ke salinan revision yang memiliki perbedaan HTML, CSS dan skrip keputusan di luar tiga skrip yang diuji.

Kedua salinan tidak menghasilkan temuan dari aturan statis yang dijalankan. Berkas yang identik sampai tingkat bita dengan inventaris lama turut dilaporkan. Untuk salinan awal, 462 kecocokan teks meliputi 444 teks prompt asli, lisensi, CSS, satu teks adaptasi, indeks pencarian, JavaScript aplikasi, aturan perayap dan templat. Ini membantu membedakan materi pelajar yang disengaja dari arsip sumber mentah. Pemindaian pola dapat melewatkan rahasia dengan bentuk lain. Audit ini tidak menilai isi biner media atau keabsahan izin aset.

Pembacaan `_headers` hanya memastikan deklarasi lokal. Penerapan aktual header, TLS, isolasi rute oleh penyedia hosting dan akses publik tetap membutuhkan bukti lingkungan yang bersangkutan.

## Perintah pemeriksaan ulang

Gunakan direktori paket yang memuat `website`, `projects` dan register revisi di `evidence/revision`. Jalankan skrip dari direktori audit atau sesuaikan jalurnya. Simpan hasil baru di luar paket yang sedang diperiksa agar manifes aslinya tidak berubah.

```text
python -B -X utf8 public_surface.py PATH_TO_WEBSITE --output static-final.json
python -B -X utf8 storage_check.py PATH_TO_WEBSITE --output final.json
```

Hanya pengujian kedua memerlukan Playwright dan instalasi Chromium yang sudah tersedia. Gunakan direktori `proposed` sebagai argumen tambahan `--overlay proposed` hanya untuk perbandingan terisolasi pada salinan awal. Jangan menaruh skrip QA atau laporan ini di direktori web publik.
