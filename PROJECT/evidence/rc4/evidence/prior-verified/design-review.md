# Tinjauan desain dan media Jago Prompt

Codex meninjau sampel ini pada 13 Desember 2026. Pemeriksaan internal ini memakai gambar yang direkam oleh Playwright. Penilaian independen oleh pemilik, pendidik dan pengguna pembaca layar masih diperlukan. Identitas hasil uji tercatat di build_identity.json.

## Kontinuitas visual

- Sebelas aset cocok dengan BRAND_LOCK.csv, termasuk logo, tipografi Plus Jakarta Sans dan CSS dasar. Latar kertas hangat, tinta pekat dan aksen burgundi tetap digunakan. Pada tema gelap, tautan memakai rona merah muda di atas latar gelap.
- Folder design memuat sepuluh perbandingan beranda dalam dua bahasa. Sisi kiri adalah referensi privat, sisi kanan adalah hasil baru. Sampel yang diperiksa meliputi id-320, id-768, en-1024 dan id-1440. Beranda kini menempatkan enam hasil di depan. Contoh utama untuk jalur gambar berupa foto teko fiktif. Referensi lama tetap di luar website.
- Gambar home-id-light-1440 memperlihatkan enam pilihan dalam dua baris, diikuti arah audio dan pintasan. Pada home-id-light-390, pratinjau antarmuka proyek mengecil. Label tindakan di luar gambar menjadi petunjuk utama. Pada compare-id-light-390 urutan baca beralih ke satu kolom. Pada academy-en-dark-390 judul tujuan, penanda kemajuan dan tautan tetap terpisah saat teks membungkus.
- Pada empat lembar VC dan LABP di folder design, urutan dibaca dari kiri ke kanan lalu ke baris kedua. Nomor 1 memuat ID 01–10 dan nomor 2 memuat ID 11–20. Sumber browser berukuran 390 × 880, tema gelap, bahasa Indonesia. Lembar ringkas diperkecil untuk peninjauan. Sebagian lab direkam setelah menggulir ke kontrol. Gunakan gambar asli di browser/ untuk memeriksa huruf dan jarak.
- VC01–05 memperlihatkan tombol silabus, skor, pembalikan kartu, formulir tugas dan filter portofolio. Format contoh tanggal VC04 mengikuti lokal peramban. VC06–10 menampilkan tata letak katalog, keranjang simulasi, masukan desimal, tiga kolom data dan pratinjau Markdown. VC11–15 memperlihatkan bidang wajib, kontrol bidikan yang membungkus ke baris baru, slot simulasi dan kontrol papan. VC16–20 memperlihatkan pencarian, progres, formulir ekspor, status gerak terbatas dan masukan JSON. Judul serta tindakan utama terbaca di lebar sampel. Layar tersebut merekam keadaan awal. Perilaku setelah tindakan tercatat di tests/project-qa.json.
- LABP01–05 memperlihatkan masukan tujuan, pemisah, JSON, pilihan kelas dan klaim. LABP06–10 memakai urutan, izin, kueri dan catatan kritik. LABP11–16 memakai batas tugas, katalog, izin perubahan dan anotasi visual. LABP17–20 menunjukkan hitungan waktu, penilaian berbobot, ekspor VTT dan keputusan HOLD. Tombol ekspor turun ke baris berikutnya saat ruang sempit. Beberapa umpan balik panjang membutuhkan gulir vertikal.
- Matriks ukuran, mode warna, zoom dan axe tersedia di evidence/browser. Baris incomplete pada hasil axe membutuhkan interpretasi. contrast-zoom.json memuat pemeriksaan tambahan kontras teks yang berada di atas gambar. Tidak ada audit lengkap dengan pembaca layar atau perangkat iOS fisik.

## Materi visual dan suara

Setiap PNG pilot ditinjau dengan catatan di media-manifest.json. IMG001 menampilkan siluet lengkap, tetapi mendekati profil. IMG002 memberi ruang untuk judul. IMG003 memperlihatkan tekstur di sambungan. Dua pengulangan mengganti versi yang semula berbeda rasio. IMG002 dan IMG003 serta draf masing-masing sekarang 1.536 × 1.024 piksel. IMG002 memiliki bayang-bayang daun pada dinding dan keranjang tambahan di kanan yang berpotensi mengalihkan perhatian. Pada IMG003, pantulan memanjang dan pori kayu terlihat di dekat pengikat kuningan. Detail tersebut tidak membuktikan identitas produk antarbidikan. Versi sebelumnya tetap privat di evidence/media/previous/. IMG133 dan IMG134 memakai IMG001 sebagai masukan suntingan. Periksa bentuk komponen kecil sebelum menganggapnya sebagai foto produk konsisten. Tidak ada kesimpulan mengenai merek atau produk nyata.

Kedua rekaman memperlihatkan perubahan susunan dan durasi bidikan VC12. Pemeriksaan mencakup pemutaran sampai selesai, pemeriksaan bingkai sampel, tiga petunjuk teks per bahasa, dua nada dan pengukuran level. Tangkapan 3 × 3 di tests/streams memuat delapan sampel satu detik dan satu petak kosong akibat penyusunan lembar. Bagian kosong itu tidak berasal dari video. Level terintegrasi sekitar −29,6 LUFS sesuai tujuan nada sebagai isyarat singkat. Tidak ada narasi, musik atau peniruan suara. Bukti ini berlaku untuk tutorial layar. Klip generatif baru diuji secara terpisah pada curated-browser/video.json.


## Sampel revisi

- Pada home-id-light-1440, foto IMG002 menempati kartu pemasaran di tengah baris kedua. Teko berada di kanan dan label tindakan berada di bawah foto. Tidak ada teks yang perlu dibaca di atas bayang-bayang daun.
- Pada LABP04-en-light, setelah peserta mengirim jawaban, dua kolom menampilkan masukan dan respons asli. Keduanya membalas dengan tanda tambah. Catatan koreksi berada setelah kedua kolom agar peserta bisa memeriksa sendiri dahulu.
- Pada PA28-id-dark, urutan A lalu B menjadi satu kolom. Jawaban panjang memerlukan gulir. Teks masukan asli dipertahankan dalam bahasa Inggris dengan penjelasan Indonesia dan label akhir generasi. Notifikasi penyalinan sementara dapat menutupi beberapa kata di bawah layar. Uji kedua menunggu notifikasi selesai secara alami dan mendokumentasikan keadaan baca tanpa pesan sementara.
- Dalam 24 posisi baca, axe tidak dapat menilai beberapa teks yang berada di belakang navigasi lekat. Setelah seluruh target digulir ke area baca tanpa mengubah CSS, 34 dari 34 lulus uji terarah. Pengukuran ini tidak mencakup seluruh posisi gulir atau pemeriksaan oleh pengguna pembaca layar.

## Galeri dan pemutar

Peninjau internal Codex membandingkan filter tinggi pada pengujian pertama dengan gallery-id.jpg sesudah penyesuaian. Empat kontrol kini muat dalam satu baris pada lebar 1.280. Foto pertama tampak sebelum bagian bawah layar. cinema-en.jpg menunjukkan label, kueri, pilihan topik dan tombol reset yang membungkus pada tema gelap 360 piksel. Halaman detail menempatkan dua tampilan sejajar di desktop dan bertumpuk saat sempit. Pratinjau kartu menggunakan potongan tampilan, berkas gambar detail memperlihatkan keseluruhan bingkai. Materi berbahasa sumber disertai pembahasan ID dan EN.

Bukti visual berasal dari 242 gambar yang dipilih dan lima posisi per video. Catatan per karya ada di acquisition/work-register.csv, contoh urutan di acquisition/movies1.jpg sampai movies4.jpg. Hasil diskusi berasal dari inspeksi, tanpa model penilai, dan tidak mengukur kemampuan rata-rata model. Mata pelajaran yang berkaitan dengan budaya membatasi evaluasi ke gerakan dan komposisi yang terlihat.

Babak tambahan axe pada 18 sampel tidak mencatat pelanggaran otomatis. Dua temuan belum pasti pada V01 mengenai takarir ditelusuri ke berkas video tanpa jalur audio. Deskripsi tersedia pada ulasan. Belum ada pemeriksaan menyeluruh dengan pembaca layar. Lihat project-review/review.md untuk catatan 20 proyek.

## Revisi pelajaran

Pada PA31-en, plot berwarna kertas menyisakan ruang untuk angka di bawah garis, bentuk bulat dan persegi membedakan pelaku dari kamera. Di tema gelap pada 320 piksel, label kendali dapat dibaca dan tombol aktif memiliki indikator berlapis. Pada PA37-id, kedua garis waktu, bidang catatan, teks berpenanda waktu dan tautan unduhan tersusun dalam urutan kerja yang sama dengan instruksi. Lihat teaching/PA31-en.jpg dan teaching/PA37-id.jpg. Temuan papan ketik, kontrol sentuh serta label tiap jenis media dipisahkan di parity/interface.md. Ini penilaian internal. Rubrik VIS06 untuk versi ini ditandatangani peninjau internal di recovery/visual-signoff.md.
