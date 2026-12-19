# Jago Prompt Professional Academy

Versi ini dapat dipakai untuk belajar dan dievaluasi secara lokal. Buka RELEASE_STATUS.md untuk melihat keputusan penerimaan dan README_DEPLOY.md untuk menyalakan server. Arsip lengkap bersifat privat. Pengguna kelas hanya perlu mengakses website/.

## Coba satu alur sampai selesai

1. Dari beranda pilih **Website & aplikasi**, lalu **Kalkulator anggaran** (VC08). Uji versi awal dan perbaikan dengan batas 100, biaya tetap 12,25 dan tambahan 0.55. Perbaikan harus menunjukkan total 12.80 dan sisa 87.20. Periksa juga angka negatif. Tinjau perubahan di projects/VC08/CHANGELOG.md dan uji tanpa kredensial.
2. Di **Gambar profesional** buka IMG001. Periksa ruang di atas pegangan dan posisi cerat, bandingkan kedua hasil kemudian buka prompt asli. Salin, ubah draf dan ekspor. Untuk melihat bagaimana satu acuan dipakai ulang, buka IMG133 dan IMG134. Gunakan LABP14–16 untuk mencatat perbedaan komposisi, arah cahaya dan bagian yang seharusnya tetap.
3. Di **Video & animasi** putar rekaman VC12. Perhatikan durasi saat bidikan ditambah dan diurutkan. Buka LABP19 untuk menguji interval takarir, termasuk waktu bertumpuk, lalu unduh VTT. Materi ini menggunakan rekaman layar dengan dua nada. Belum ada hasil model video.
4. Di **Prompt Academy** buka PA01, isi latihan terpandu sebelum membuka pembahasan, terapkan ke kasus kedua dan catat bukti penilaian. Tandai selesai, muat ulang, lalu cek progres pada daftar modul. Coba pencarian GEX0010 untuk kembali ke latihan revisi.
5. Di **Pustaka** cari P001. Bandingkan salinan asli dan terjemahan, isi variabel lalu simpan favorit. Pada **Prompt Builder**, pilih satu dari tujuh mode, isi bidang yang berbeda dan periksa hasil sebelum mengekspor.

## Tiga latihan peninjauan baru

- Pada PA20, buka dua jawaban model sesudah mengerjakan soal. Hitung 12,25 + 0,55 sendiri, lalu cek VC08. Salah satu jawaban model memuat kesalahan hitung. Bandingkan angka pada catatan pembahasan dengan hasil kalkulator.
- Dalam LABP04, tentukan kelas ulasan campuran sebelum membuka hasil. Kedua percobaan model memberi label positif. Catat alasan kelas campuran lebih cocok dan usulkan satu contoh pembanding. LABP10 menggunakan rekaman PA02 untuk melatih kritik.
- Pilih latihan arahan visual di studio gambar. PA22–30 memuat total 162 soal baru. Pilih satu, salin arahan, tulis syarat yang bisa diamati dan cocokkan dengan rubrik pelajaran. Untuk contoh berkas aktual buka IMG002 dan IMG003. Dua pasangan ini telah diperbaiki ke rasio yang sama.

Teks asli disimpan terpisah dari terjemahan. GM099 adalah pengecualian yang mempertahankan materi sumber hanya untuk pengelola. Halaman dan salinan publik menampilkan adaptasi kelas. Jangan memasukkan src/data/records.json atau direktori evidence ke area publik.

## Perilaku dan batas penggunaan

Situs bekerja tanpa login, pembayaran atau panggilan API generatif. Pencarian, latihan, rubrik dan penilaian berbasis aturan berjalan di peramban. Skor menilai jawaban terhadap acuan lokal. Penilaian kualitas terbuka tetap membutuhkan manusia. Kunci pengajaran dipisahkan dari jawaban mentah model. Setiap modul menyertakan dua respons teks yang direkam dari model lokal dengan masukan bahasa Inggris. Catatan kritik tersedia dalam dua bahasa. Model tidak melihat foto, menjalankan program, mengakses alat atau melakukan pemeriksaan yang mungkin diklaim dalam jawabannya. Teks PA16 dan PA28 bertanda batas token. Bobot model tidak diperlukan untuk belajar. Dengan izin penyimpanan dinonaktifkan, progres dapat hilang saat halaman dimuat ulang. Salin atau unduh pekerjaan penting sebelum menutup tab. Penghapusan data situs menghilangkan preferensi dan progres lokal.

Semua proyek adalah latihan. Keranjang dan pemesanan tidak mengirim transaksi. Keputusan GO di VC20 hanya berlaku untuk data uji yang dimasukkan peserta. Hasil resmi ada pada RELEASE_STATUS.md.

## Peta pengelolaan

| Lokasi | Fungsi |
|---|---|
| website/ | Situs statis ID dan EN beserta aset, data yang boleh dibaca peserta dan ZIP latihan |
| src/build.py dan src/academy.py | Generator lama yang diperluas untuk studio, kursus, perbandingan, pencarian dan lab |
| src/workshops.py dan src/project_test.py | Generator 20 proyek dan uji perilaku per proyek |
| src/data/ dan src/static/ | Data editorial, rekaman asal, data privat, JS, CSS, font dan turunan media yang dibekukan |
| src/plan/ | Target asli per ID. Kolom initial_status menunjukkan kondisi awal pengarahan |
| projects/VC01 sampai VC20 | Kode proyek, README, brainstorming, PRD, prompt eksekusi, perubahan, QA dan pengujian mandiri |
| tests/ | Pemeriksa, skrip Playwright, daftar acuan dan axe untuk QA lokal |
| evidence/final/ | Keputusan, daftar kekurangan, tinjauan per ID, hash, waktu dan pengukuran |
| evidence/browser/ | Hasil uji ulang perilaku lama pada situs saat ini dan 301 tangkapan layar |
| evidence/final/browser/ | Hasil uji tambahan dan 184 tangkapan layar |
| evidence/final/learners/ | 168 skenario perbandingan respons dan 24 tangkapan layar |
| evidence/final/transcripts/ dan replay/ | Input, keluaran mentah, token dan waktu dua percobaan |
| evidence/final/production-queue.csv | Arahan per ID, dependensi dan kriteria yang belum memiliki keluaran aktual |
| evidence/final/gate-changes.csv | Kondisi 100 gerbang sebelum dan sesudah revisi |
| evidence/media/previous/ | Dua versi bergambar yang diganti karena rasio berbeda, disimpan privat |
| evidence/source/ | Bukti asal historis yang dipakai sebagai bahan pembanding. Hasil penerimaan baru ditetapkan secara terpisah |
| evidence/media/originals/ | Delapan PNG asli dan dua rekaman WebM sebelum konversi |

Rute yang benar ada di website/data/routes.json. Inventaris publik Prompt Academy ada di website/data/pro/. Rujuk evidence/final/commands.md untuk pengujian dan dependency. Hasil uji berubah jika kode atau aset berubah. Jalankan kembali seluruh pemeriksaan terhadap hasil baru dan perbarui identitas sebelum menjadikannya rujukan.

## Keputusan yang masih diperlukan

- Batas biaya telah ditetapkan nol. Produksi massal masih menunggu alat generatif lokal yang dapat memenuhi pilot dua video beserta syarat penggunaan dan bukti keluaran. Nilai US$10.000 pada pengarahan dipakai sebagai patokan mutu. Tidak ada pembelian API atau batch berbayar.
- Periksa hasil dan hak setiap aset secara individual. Foto pihak ketiga yang tidak jelas asal atau izinnya tetap di luar situs. Berkas media-manifest.json berisi prompt persis, input edit, waktu, nama bukti alat, parameter yang terlihat, digest dan catatan tinjauan. Tidak ada versi atau seed yang ditebak.
- Penanggung jawab kurikulum perlu mengesahkan pasangan keluaran aktual, penilaian dan kesetaraan ID/EN. Rincian per modul ada di module-review.csv. Pembaca layar, kendali keyboard lanjutan, dan pengujian manusia masih perlu dilengkapi.
- Persetujuan merek, pengindeksan, domain dan host serta uji HTTPS publik tetap terpisah. Rilis tidak diunggah ke layanan eksternal.
