# Pemeriksaan bahasa dan aksesibilitas RC4

Codex memeriksa 15.579 kunci dengan 128.376 kemunculan pada 1.730 halaman. Sebanyak 378 temuan dan 222 entri bersama diperiksa secara internal. Tinjauan mencakup 618 label bidang dan 221 lokasi teks dinamis. Lihat locale-stats.json, locale-extra.json dan locale-dispositions.csv. Terdapat 18 keadaan pada pohon aksesibilitas umum dan 14 tampilan cetak. Bukti terbaru mencakup [58 tampilan latihan](../rc4/accessibility.json) serta [daftar tambahan bilingual](../rc4/lessons.csv).

Keluaran model dipertahankan dalam bahasa sumber. Pada latihan video, pertanyaan mengajak pengguna memisahkan apa yang diminta dan apa yang terlihat. Pada latihan gambar, IMG026C memuat penilaian negatif di kedua bahasa. Penilaian internal ini menyisakan pengesahan semantik independen dan uji pembaca layar. Pemetaan judul sumber dalam rc4/locale.json terpisah dari penilaian mutu tulisan antarmuka.

## Riwayat pemeriksaan

# Pemeriksaan bahasa dan aksesibilitas RC2

Pada 13 Desember 2026 Codex meninjau situs 0fb9fd989b4ee3d187fbe753bd6a71506635e3480e34330a3680e2cb7bb787d8 dalam kapasitas pemeriksa internal berbasis AI. Berkas ini mencatat pekerjaan otomatis dan sampel editorial. Tidak ada tanda tangan peninjau bahasa manusia.

## Pemeriksaan berlapis

Inventaris 865 pasangan memuat 15.057 kunci dan 126.876 kemunculan. Sebanyak 371 temuan dan 217 string bersama mempunyai disposisi di locale-dispositions.csv. Pemeriksaan tambahan meliputi 618 label bidang dan 219 lokasi pemilihan teks dinamis. runtime-lines.csv berisi lokasi yang perlu dirujuk untuk mengulangi peninjauan. Hasil ini tidak menguji seluruh makna secara otomatis.

Teks prompt masukan disalin persis sesuai sumber. Komentar dan tugas berada dalam bahasa pilihan. Dalam contoh IMG018, “sedotan” dan “straw” adalah hasil positif, sedangkan “latar merah” dan “red backdrop” tetap negatif. IMG079 mempertahankan perbedaan antara gaya vektor dan gambar raster pada kedua bahasa. IMG184 tetap menyatakan hidung tampak pada bingkai. VID039 membedakan gerak ke kanan dari kesan meluncur mundur. Kedua tugas mempertahankan arah dan batas penilaian yang sama.

Pengujian editor membandingkan 176 keadaan dengan teks sumber, termasuk pengamatan dan tugas. Pemeriksaan transfer tidak menjamin ketepatan nuansa. Pemeriksaan numerik, variabel dan format tercatat di parity. Prompt lama tetap terikat aturan adaptasi GM099. Penutur manusia tetap perlu memeriksa setiap pasangan beserta instruksi, rubrik, latihan, peringatan dan istilah teknis dalam konteks. Catat identitas peninjau, perbedaan, perbaikan dan uji ulang pada hash yang disetujui.

## Batas laporan lisan

Hasil di accessible.json adalah 18 keadaan pohon aksesibilitas Chromium dan 14 tampilan cetak. Bukti 15.636 sasaran fokus dan 12 perjalanan keyboard ada di parity. Pemindaian axe tambahan dilakukan pada enam keadaan editor. Pengguna dapat membuka panel dengan Enter. Setiap panel tertutup tidak menjadi sasaran sampai dibuka. Kontrol bergantung JavaScript disembunyikan ketika skrip dimatikan.

Windows Narrator ditemukan di System32. NVDA dan JAWS tidak ditemukan pada lokasi pemasangan umum. Dua percobaan menghubungkan browser terpisah ke situs loopback berakhir tanpa halaman terpasang. Pemeriksaan persetujuan otomatis menolak pembacaan jendela Chrome lain yang belum menampilkan situs uji karena risiko konten pribadi. Tidak ada pengujian ucapan situs yang sah. Tidak ada perubahan volume, perekaman mikrofon, atau data layar pribadi dalam bukti. Status NEW-A11Y01 tetap BLOCKED.

## Uji lisan yang masih diperlukan

Pada sesi desktop uji khusus, rekam versi pembaca layar, peramban, bahasa, tanggal dan hash situs. Jalankan dari beranda melalui tautan lewati, pemilih bahasa dan tema. Telusuri judul, landmark, nama bidang dan petunjuk revisi. Periksa pengumuman jumlah hasil, isi kosong, tombol salin, kegagalan izin, pemulihan fokus dari dialog, pembukaan detail dan status nilai. Lanjutkan ke tabel, rumus, pemberitahuan lab, pengaturan video, takarir dan transkrip suara. Tandai setiap ucapan aktual, pengumuman ganda, kegagalan dan perbaikan. Ulangi kedua bahasa dan dokumentasikan hasil pada build yang sama.
