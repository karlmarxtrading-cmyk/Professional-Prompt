# QA akhir · 14 Desember 2026

## Keputusan yang didukung pengujian

Paket statis lokal lulus pengujian yang tercatat. Penerimaan penerbitan tetap HOLD. Pemeriksaan ini dilakukan Codex dengan alat lokal. Tidak ada sesi pengguna manusia, pengujian telepon fisik, pembaca layar langsung, host publik atau penilaian legal independen.

| Indikator | RC4 | Final |
| --- | --- | --- |
| Dokumen HTML | 1.730 | 1.772 |
| Pasangan rute ID dan EN | 865 | 886 |
| Berkas situs | 3.136 | 3.180 |
| Berkas terdaftar pada register | 902 | 902, seluruhnya identik |
| Kontrak gambar, video dan kasus yang terpenuhi | 122, 16, 21 | 122, 16, 21 |
| Bab masterclass tambahan | 0 | 20 ditambah satu halaman program per bahasa |
| Gerbang proyek | 85 PASS, 3 FAIL, 12 BLOCKED | 85 PASS, 3 digantikan, 12 BLOCKED |
| Berkas berstatus OPEN dalam rekonsiliasi sumber | 3.170 | 2.225 |
| Unit lokal DAIR yang belum dipilah | 9.414 | 9.033 |

Penyusutan antrean mencakup penanganan arsip, aset yang dikecualikan dan penyambungan bukti yang telah ada. Angka ini tidak menyatakan seluruh isi telah ditinjau secara semantik. Gerbang keputusan akhir tetap mengikuti GO_HOLD.md.

### Baseline dan pengikatan bukti

ZIP RC4 diperiksa CRC dan 6.178 baris hash. SHA-256 paket asal adalah 724bca46e3212b08d4871ed7da6431a0824d271ad8acd2e680901817373c3c46. Hash pohon situs berubah dari 13bb434d4f3b1e04c1a0581d9d13410484b282f585b7e71985a134ed3242c77b menjadi 28224e71dc96e326d95b8285cdb69b81caeb3c3edd4938b995d4f3a1704d94cd. Algoritme pada qa/common.py mengurutkan jalur relatif dan menggabungkan setiap hash dengan dua spasi, jalur dan LF.

Laporan asli dapat dibaca di evidence/rc4/evidence/final/gate-results.csv. Indeks evidence/release/rc4-evidence.csv membuktikan kesetaraan 1.701 berkas arsip dan masukan terkait, termasuk lokasi salinan identik. Perbandingan isi juga meliputi 296 berkas terkunci dalam src/data, src/plan, projects dan fixtures pengujian. Bukti sejarah dipakai untuk fakta yang tidak berubah seperti asal, atribusi dan penilaian sumber. Perilaku pengguna diperiksa kembali pada keluaran saat ini.

### Pengujian dan hasil

- qa/evaluate.py memeriksa isi 36 laporan kunci termasuk kegagalan yang bisa terjadi walau proses selesai dengan kode nol. Lihat evidence/release/verified-results.csv. Skrip juga memeriksa rute dan fragmen 159 pekerjaan yang dipertahankan.
- Pemeriksa statis memeriksa semua halaman, alamat lokal, kapitalisasi, aset, ID dan fragmen. Nol tautan internal bermasalah. Semua 26.684 ID lama yang ditemukan melalui atribut id tetap ada. Tautan referensi eksternal tidak diminta atau diuji melalui internet.
- Chromium, Firefox dan WebKit menjalankan 56 pemeriksaan kompatibilitas lama serta 36 pemeriksaan masterclass. Uji lintas ukuran menjalankan 348 kunjungan untuk 12 kombinasi bahasa, tema dan lebar 390, 768, 1.366 piksel. Platform mobile menggunakan emulasi.
- 80 kunjungan bab interaktif mencakup jawaban salah dan benar, penyimpanan, pemulihan, perubahan bahasa, ekspor, perhitungan dan glosarium. Ada 96 pasangan uji salin dan unduh. Teks yang disalurkan ke clipboard ditangkap oleh penerima uji tanpa menimpa clipboard sistem. Berkas unduhan dibandingkan byte demi byte. CSV dibaca ulang dan diperiksa terhadap id, status, karakter kutip serta masukan mirip rumus.
- Paket lama menjalankan uji interaksi, model, proyek, modul, 80 pemeriksaan lab, 80 pemeriksaan demo, 130 pemeriksaan salin pada alat profesional dan pemeriksaan salinan untuk 444 prompt. Tidak ada pengujian generasi eksternal. Pembelajaran memakai bukti lama, latihan dan data sintetis berlabel.
- Aksesibilitas mencakup 210 tata letak dan 84 sampel axe khusus kursus, 18.948 sasaran Tab pada 324 tampilan, pemeriksaan ulang 51 sasaran sentuh, zoom Firefox, kontras, cetak, 58 pemeriksaan kontrol studi RC4 dan 1.540 nama aksesibel pada 16 keadaan kursus. Pengujian AX mengamati struktur browser.
- Seluruh media terdaftar dicocokkan dengan sumber lokal. Perbandingan visual RC4 berjumlah 20.821 pasangan yang menyangkut media tambahan RC4. Daftar temuan dibandingkan lagi dengan keputusan per pasangan. Dua pasang takarir identik digunakan ulang untuk dua rekaman setara. Tidak ada gambar atau video identik tambahan. Label sumber dan bukti lisensi dapat ditelusuri melalui MEDIA_RIGHTS_REGISTER.csv.
- Uji browser mencakup 484 pemeriksaan halaman koleksi, 74 pemutaran klip arsip, 24 pemutaran ulang terpilih, 310 pengamatan editor dan pemutaran terpisah 6 serta 8 video studi. Uji rekaman layar dan audio berada di rangkaian regresi lama. Tidak ada sumber MP4 yang diminta sebelum interaksi pada kondisi yang diukur.

### Temuan yang perlu dibaca bersama hasil lulus

Catatan sebelum perbaikan disimpan di evidence/release/first-readability.json, before-3.jpg dan before-5.jpg. Nomor terpecah di layar kecil. ID pencarian gerbang lama bertumpang tindih dengan ID galeri. Pengukuran CLS awal menunjukkan pergeseran hasil pencarian. Lihat DEFECT_REGISTER.csv dan PERFORMANCE_REPORT.md.

Firefox sempat berhenti di lingkungan terbatas. Pengujian diulang dengan izin proses browser lokal. Hasil awal ada di sandbox-firefox.json. Pengujian paralel melaporkan 1, 5 dan 1 frame terlewat pada VID003, VID006 dan VID017. Pemutaran ulang enam klip pada beban lebih rendah menunjukkan nol frame terlewat. Kedua hasil dipertahankan di evidence/release/playback-concurrent.json serta evidence/final/final-review/normal-playback.json. Kinerja pada perangkat lain dapat berbeda.

Pemeriksa lama menafsirkan nama file yang dibuat melalui Blob sebagai URL statis. Cakupannya kini membedakan tombol unduh di panel kode dan memeriksa nama aman serta unduhan nyata. Pemeriksaan sentuh yang sebelumnya hanya mencari tautan juga menguji label dan kotak centang yang terpasang. Bukti hak mandiri RC4 tetap berikat hash RC4. Rangkaian baru memverifikasi ulang identitas sumber dan berkas satu per satu sebelum mengeluarkan register lokal baru.

Smoke pertama dari arsip melewati batas waktu. Langkah dicatat per rute dan uji utama menunggu daftar siap. Skenario terpisah mengetik selama pemuatan indeks yang sengaja ditunda 1.100 milidetik. Keempat percobaan berhasil. Sumber pasti timeout pertama tidak dipastikan. Tidak ada ambang gerbang yang dilonggarkan.

### Verifikasi paket

Pemeriksaan kandidat dicatat dalam evidence/release/clean-install.json. CRC untuk 7.160 entri, 7.159 hash anggota, indeks bukti, hasil build baru dan 58 kunjungan dibuktikan pada kandidat sebelum penambahan laporan akhir. Kode qa/package.py memverifikasi kembali ZIP akhir dalam direktori kosong, mencocokkan seluruh hash, menuntut identitas sumber, proyek, pengujian lama dan website yang sama dengan kandidat, membangun ulang dan menjalankan 58 kunjungan sebelum memberi nama final. Hash ZIP akhir disampaikan bersama tautan penyerahan agar tidak menjadi referensi melingkar di dalam arsip.

### Cara membaca bukti

EVIDENCE_INDEX.csv berisi lokasi dan hash setiap artefak bukti. evidence/release/commands.json mencatat perintah utama yang selesai dan waktu UTC saat tersedia. Laporan mentah lintas versi mencakup fixtures asal dan catatan pemilihan media, termasuk acquisition, derivatives, register, rights, proof dan prior-rc3. Gunakan indeks hasil terverifikasi, register resmi di akar dan pengikatan SHA situs untuk membedakan fixture yang dipertahankan dari hasil uji baru. Laporan RC4 dan riwayat di bawahnya selalu bersifat historis. Klaim nol cacat dibatasi pada hasil pemeriksaan yang terdokumentasi.
