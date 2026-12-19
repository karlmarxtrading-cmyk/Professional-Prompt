# Rubrik tampilan kandidat

Penelaah internal Codex AI pada 2026-12-13T23:56:36.154198+00:00. Build fa30417d4153f482fa63db3e1ee80915efd4e21e0cf0d205a607b5526009ac78.

- Merek dan tipografi dipertahankan. Hash logo serta berkas font sesuai daftar aset. Kontrol tema tetap berada di header. Fokus terlihat pada tindakan di tangkapan desktop gelap.
- Lebar 320 piksel, Indonesia, gelap. Kasus impor json menampilkan tindakan dan jawaban dalam satu kolom. Penanda buka tunggal, atribusi dan kasus berikutnya terbaca. Judul bagian di atas daerah gulir tidak dijadikan bukti keterbacaan.
- Lebar 390 piksel, Inggris, terang. Pertanyaan tentang spasi akhir dapat dibuka sendiri. Nama kontrol dan alasan tidak saling menumpuk.
- Lebar 768 piksel, Indonesia, terang, dan 1.366 piksel, Inggris, gelap. Kasus kontinuitas video menampilkan bukti yang harus dicari dan atribusi sebelum tindakan penyelesaian. Tombol lanjut dan unduh terpisah.
- Perbandingan otomatis pada kandidat ini mencakup 28 pasangan historis pada 390, 768 serta 1.366 piksel. Perbedaan piksel di atas toleransi empat per kanal tercatat untuk 12 pasangan. Rincian memakai nama rute, lebar, bahasa, tema, lalu jumlah piksel.
  
[["academy", 390, "id", "light", 163993], ["library", 390, "id", "light", 91902], ["find", 390, "id", "light", 87376], ["academy", 390, "en", "dark", 166320], ["library", 390, "en", "dark", 90941], ["find", 390, "en", "dark", 86472], ["academy", 768, "en", "light", 293813], ["library", 768, "en", "light", 158924], ["find", 768, "en", "light", 148712], ["academy", 1366, "id", "dark", 412805], ["library", 1366, "id", "dark", 5378], ["find", 1366, "id", "dark", 36501]]

Lihat exercise-*.png dan ../release/visual.json. Tinjauan internal ini membatasi kesimpulan pada ukuran sampel dan berkas yang ditinjau. Penerimaan visual pemilik dan pengujian pada perangkat fisik belum direkam.

## Interaksi dan batas

Seluruh 886 pasangan tetap menggunakan ID konten yang sama saat berpindah bahasa. Pada 56 halaman modul, penambahan ditempatkan sesudah materi inti, memakai pengungkapan bertingkat. Jawaban dibuka dari keyboard. 752 pemeriksaan latihan, 94 pengalihan bahasa, serta 6 skenario tanpa JavaScript dijalankan. Antarmuka ringan tidak memerlukan pengunduhan data baru.

Pada sampel keyboard, 19178 dari 19178 posisi tercapai. Untuk sentuhan terdapat 51 keadaan. Terdapat 136 sampel axe dasar dan 108 pemeriksaan axe pada materi baru. Hasil incomplete tetap disimpan. Kekurangan yang memerlukan bukti ucapan tercatat di evidence/release7/reader-attempts.json. Ketiadaan pelanggaran serius atau kritis yang dilaporkan tidak menutup NEW-A11Y01.
