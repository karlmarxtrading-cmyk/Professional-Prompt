# RC3 · Bukti latihan dan hak penggunaan lokal

## Cara membaca

Register ini memakai satu kunci untuk tiap pesanan dalam src/plan. Cocok lokal berarti penelaahan internal atas keluaran dan tujuan belajarnya. Sebuah gambar atau video boleh memiliki keterbatasan yang dijelaskan dalam latihan. Pesanan tetap terbuka bila unsur utamanya tidak ada. Persetujuan publik memerlukan keputusan terpisah.

| Berkas | Fungsi |
|---|---|
| work-orders.csv | 300 status beserta modul, alasan dan rute |
| new-matches.csv | Perubahan dari 39 ID RC2 yang sebelumnya belum terpenuhi |
| open-orders.csv | 168 ID yang masih memerlukan tindakan, termasuk 7 contoh parsial |
| lessons.csv | 38 latihan tambahan dengan pengamatan, tugas, tautan sumber dan hash |
| sources.json dan register.json | Metadata keluaran asli, parameter yang dilaporkan, waktu, prompt dan bukti arsip |
| rights.csv dan derivatives.json | 51 aset untuk situs, proses konversi dan data dekode |
| case-reviews.json | Pengaturan, hash asli, jarak waktu dan empat nilai per versi untuk CMP21, CMP24 dan CMP25 |
| normal-playback.json | Hasil pemutaran langsung di Chromium pada kecepatan normal |
| offline-check.json | Verifikasi ulang dengan sumber yang disertakan dan pemeriksaan kemiripan |
| locale.json, localized.csv, localized-open.csv | Peninjauan tambahan 11.757 entri bahasa dan daftar terbuka |

Laporan RC2 yang dipertahankan tersedia di evidence/prior-rc2. Berkas evidence/final/closure/work-orders.csv merupakan pengujian ulang cakupan RC2 pada build saat ini. Untuk status sesudah penambahan, gunakan work-orders.csv di sini. File evidence/final/gate-changes.csv membandingkan gerbang dengan RC2.

## Akuisisi dan keputusan

1. [DiffusionDB](https://huggingface.co/datasets/poloclub/diffusiondb) oleh Wang dan rekan serta kontributor Stable Diffusion Discord menyatakan CC0 1.0 untuk dataset. Lihat ../acquisition/proof/DB-card.md. Metadata dua juta baris diperiksa terhadap SHA-256 yang dipatok. Pengambilan PNG memakai rentang anggota ZIP pada revisi fb620fbe49fa4420e0734bd9c0df11f51176b61f. Tabel sumber, CRC, ukuran, dimensi, waktu dan hash dicocokkan. Versi checkpoint spesifik dan maksud pembuat awal tidak diketahui. Parameter sampler disajikan sebagai kode sumber. Untuk 34 gambar tambahan, salinan WebP memiliki nilai RGB identik. Gambar pembanding CMP21A menggunakan arsip D14A yang sudah ada.
2. [StillDrawn](https://doi.org/10.5281/zenodo.23072784), Aaron Smiles (2026), versi 1.0.0. Lisensi data [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) mencakup dataset dan hasil. Lihat proof/NOTICE-PROVIDERS.md, LICENSE-DATA, DATASHEET.md dan zen23072784.json. Tiga ZIP lengkap untuk dataset, hasil dan klip Wan diperiksa terhadap MD5 penerbit dan CRC. Untuk Gen-4 Turbo, pemeriksaan memakai rentang ZIP dan hash keluaran peneliti. Kelima MP4 terpilih identik dengan hash CLIP-HASHES.csv. Panel masukan tersimpan dalam bentuk asli dan WebP. Poster berasal dari bingkai pembuka. Tidak ada pelatihan model. Kolom biaya, mesin dan lingkungan di metadata sumber menggambarkan eksperimen pihak ketiga yang telah selesai. Biaya tambahan revisi ini nol.
3. [Clock by Veo 2](https://commons.wikimedia.org/wiki/File:Clock_by_Veo_2.webm), FallingGravity, 18 Mei 2025, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Lihat deskripsi dan pernyataan pembuat di proof/clock.json. SHA-1 berkas unduhan cocok dengan Wikimedia Commons. SHA-256 lokal ada di sources.json. WebM asli dipertahankan, digandakan menjadi MP4 H.264 1280 × 720 untuk kompatibilitas tanpa pengubahan durasi. Tidak ada trek audio.
4. Data studi [Chivileva dan rekan](https://doi.org/10.6084/m9.figshare.24078045.v3) diperiksa dengan tiga arsip model dan tabel prompt. Lisensi data dari catatan DOI tidak menjamin hak atas tanda pihak ketiga. Tanda stok samar berulang dalam kelompok Video Fusion dan T2VSynthesis, dan sebuah tanda sudut terlihat dalam kelompok ModelZero. Tidak ada video dari ketiga arsip ini yang dimasukkan atau diedit untuk menutupi tanda. Lihat exclusions.json untuk cakupan peninjauan. Klip lain dengan musik atau logo yang belum terverifikasi juga dikeluarkan.

## Batasan eksperimen

- Gambar A dan B pada ketiga kasus terdapat dalam data asli dan urutannya cocok dengan waktu. Pencocokan memakai hash kontributor yang sama tanpa menyimpan identitas. Perubahan kata dinilai relatif terhadap tugas editorial di kelas. Hasil tidak diklaim sebagai replikasi, niat penulis asli, atau bukti kausal penuh. CMP18 tetap di luar kuota.
- Dua revisi, IMG024B dan IMG025B, menambah bukti pembanding tanpa menambah pesanan gambar yang sudah terpenuhi. Beberapa video memakai kalimat gerak yang sama dengan panel berbeda. Identitas masukan diperiksa sebagai pasangan panel dan prompt. Lima panel, enam poster dan dua gambar dasar baru tidak mendapat kredit keluaran tambahan.
- Setiap MP4 tambahan diuji sampai selesai dalam kedua bahasa. Pemutaran kecepatan normal terpisah mencocokkan 797 bingkai dengan dekode FFmpeg. Untuk arsip RC2, 74 klip diputar dan enam klip dari tiga pasangan yang memerlukan pengecekan ulang diputar lagi dengan kecepatan normal. Tidak ada perubahan terhadap ambang kualitas.
- Tidak ada izin otomatis untuk memakai wajah sintetis sebagai dukungan seseorang, menerbitkan merek, membangun ulang model pihak lain, atau mengindeks situs. Tidak ada peluncuran publik. Catatan waktu uji memakai UTC. Tanggal dokumen memakai waktu Bangkok.
