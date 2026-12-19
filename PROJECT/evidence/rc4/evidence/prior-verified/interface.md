# Pemeriksaan tindakan dan media

Codex meninjau fungsi dan contoh yang disebutkan di bawah pada 13 Desember 2026. Cakupan mencakup implementasi bersama, kontrol per halaman dan perilaku pada browser lokal. Tidak ada uji layanan luar, pendaftaran akun atau transaksi. Periksa daftar lengkap perintah di tests/command-log.json dan hasil pengamatan di folder ini.

## Kendali tindakan

Sensus mencatat 11.020 elemen tombol statis dalam 28 kelompok pada 1.730 halaman. Pemetaan berikut mencakup semua kelompok. Tombol yang muncul setelah aplikasi berjalan turut diperiksa dalam sesi browser lab, demo dan pencarian. Duplikasi tampilan dinilai melalui komponen bersama dan pemeriksaan tujuan lokal. Sensus tidak berarti setiap tombol identik diklik satu per satu.

| Kelompok kendali | Perilaku dan bukti |
|---|---|
| menu-toggle, reset-filter, clear-store | Menu bisa dibuka dengan papan ketik. Filter kosong dapat dipulihkan. Penghapusan penyimpanan mendapat dialog batal dan setuju. Periksa browser/journeys.json di bawah evidence serta laporan mesin peramban. |
| data-copy, data-cardcopy, data-fav | Hasil sumber, terjemahan dan salinan katalog dikaitkan ke ID. Cek pembacaan balik clipboard untuk 444 rekaman. Favorit bertahan saat penyimpanan diizinkan. Ketika ditolak, situs memberi langkah yang bisa dilakukan secara lokal. |
| data-dup, data-save, undo-draft | Salinan pribadi pada 130 halaman sama dengan teks uji termasuk aksara non-ASCII dan tag literal. Reset memulihkan prompt tepat. Unduhan draf diperiksa di browser/copy.json. Seluruh 150 ekspor nilai dan 80 ekspor latihan kedua tahap dibandingkan isinya di actions.json. |
| data-try, data-clear, jc-report | Masukan kosong ditahan. Kesalahan membuka diagnosis. Hapus mengembalikan kondisi sebelum menjawab. Ekspor menyimpan percobaan dan membiarkan penilaian terbuka. Lihat teaching/results.json. |
| data-complete, col-reset | Periksa penyelesaian modul sesudah muat ulang dan pemulihan daftar setelah filter. Tombol menandai progres pribadi. Tidak menghasilkan sertifikat. |
| jc-switch, jc-mask, jc-vtt | Perubahan terukur pada denah dan lembar karakter. Pada interval bertumpuk unduhan VTT tertahan. Interval valid menghasilkan berkas bertanda waktu. |
| play, close-lightbox | Pemutar rekaman mulai atas tindakan pengguna. Penampil gambar menerima alt dari sumber. Tombol tutup dan Escape mengembalikan fokus. Dialog diuji dengan kedua bahasa. |
| data-format, run, restart, export-md | Tiga format pembangun, kontrol eksperimen, pengulangan dan ekspor jurnal diuji di browser/extras.json serta evidence/browser/interaction.json dan journeys.json. |
| jf-reset, jf-more, jf-play, jf-pause, jf-export | Galeri memulihkan filter dan memuat kelompok berikut. Dua video dapat diputar, dijeda dan ditelusuri. Catatan ekspor berisi identitas studi. Bukti di curated-browser. |

Tautan sumber eksternal adalah rujukan. Pemeriksa lokal tidak mengunjungi 1.342 kemunculan tautan eksternal. Rute berkas, fragmen dan unduhan lokal menggunakan daftar sasaran unik dari static-results.json. Tidak ditemukan tautan kosong atau sasaran skrip pada pemeriksaan HTML. Tombol latihan menghasilkan berkas atau perubahan antarmuka yang bisa diukur. Keluaran arsip diberi konteks asal.

## Sasaran sentuh, fokus dan gerakan

Pada 282 tampilan awal, 15.498 sasaran terukur. Sebanyak 30 kemunculan tautan privasi dan dua judul pustaka perlu pemeriksaan jarak. Uji ulang menggulir ke kendali, menunggu dua bingkai, memeriksa pusat dan jarak ke sasaran lain serta menjalankan pemeriksaan kesiapan ketukan. Tinggi baris 21 atau 23 piksel ditopang ruang sekitar. Seluruh 32 pusat dapat diakses. Baca controls.json dan touch.json. Pemeriksaan dengan preferensi pengurangan gerakan tidak menemukan animasi panjang yang berjalan di sampel. Dua belas uji dialog di Chromium, Firefox dan WebKit menggunakan Escape serta pemulihan fokus. Pada pengujian tambahan status salin muncul di role=status dengan aria-live=polite.

Sesi Tab membuka rincian untuk memperluas cakupan. Dua pengamatan awal menangkap elemen sementara saat indeks mengganti hasil pustaka dan pencarian global. Laporan awal dipertahankan. Uji yang menunggu indeks menyimpan jumlah sasaran, keterjangkauan dan indikator fokus per rute. Ini tidak mencakup seluruh susunan keadaan dinamis. Pemeriksaan pembaca layar oleh manusia masih terbuka.

## Alternatif setiap jenis media

- labels.json melengkapi 634 alt kosong di census.json. Ada 632 gambar mini di dalam tautan dengan ID dan judul, misalnya S002 “Porcelain frog”. Dua gambar kosong sisanya berada di dialog tertutup. actions.json memeriksa penyalinan alt dari gambar pemicu pada saat dibuka. Logo diberi nama Jago Prompt. Di S009 judul pendek yang mengajak menghitung dilengkapi keterangan tentang tiga benda logam yang sebenarnya muncul. D27 membedakan latar air dari perubahan fokus. Catatan ini mendukung pelajaran yang sengaja meminta siswa mencoba dahulu.
- Semua 148 tampilan video studi memuat nama A atau B, deskripsi yang dirujuk dan poster. Deskripsi V01 membedakan dua garpu di atas piring dengan pergerakan sumpit di B. Video tidak memuat suara menurut penguraian masing-masing berkas. silent-description.csv merinci teks tiap posisi. Sebanyak 18 tampilan rekaman layar menggunakan takarir dua bahasa. Teks menjelaskan tindakan dan penanda waktu.
- Keenam pemutar suara memiliki nama, dua penanda waktu dan tautan VTT kedua bahasa. Pada PA37 urutan dengar, catat, buka transkrip menjaga kegunaan latihan. Seluruh 338 tampilan tabel memiliki judul kolom. Di PA29 angka tabel berubah bersama batang sehingga perbandingan tidak bergantung pada warna.
- Pada PA31, lingkaran kurir dan persegi kamera terpisah secara bentuk. Angka 0–4 berada di bawah garis bantu. Dua temuan axe yang belum pasti menyangkut teks dalam SVG ditindaklanjuti di teaching/figure-contrast.json. Uji 20 posisi dengan warna terhitung pada latar buram memperoleh kontras minimum 11,007 banding 1. Tangkapan PA31-en memperlihatkan keterbacaan pada lebar 320. PA37-id memperlihatkan garis fokus pada tautan VTT kedua.

Peninjauan makna dilakukan pada sampel tiap jenis dengan bantuan keterangan per karya. Hasil ini tidak menyatakan sertifikasi WCAG atau pengalaman pembaca layar yang belum diuji.
## Catatan manual kendali papan ketik

Peninjau internal Codex, 13 Desember 2026. Periksa keyboard-scope.csv, keyboard.json dan keyboard-work.json. Pengujian mengirim tombol peramban, ulasan tampilan dilakukan pada hasil rekaman. Seluruh 62 bentuk kendali statis yang dibedakan menurut elemen, tipe, peran, atribut data dan kelas CSS muncul pada rute uji. Setelah kedua indeks selesai, Tab menjangkau 15.526 dari 15.526 sasaran aktif di 282 tampilan. Fokus ditandai garis luar atau bayangan. Sebanyak 134 kendali awal proyek juga ditelusuri terpisah. Angka ini menjelaskan cakupan jenis kendali dan halaman pengujian. Penambahan keadaan baru atau perubahan JavaScript memerlukan uji ulang.

| Tangkapan | Tindakan dan pengamatan |
|---|---|
| menu-id | Tab menuju tombol menu, Enter memindahkan fokus ke Studio kreatif. Garis merah tua terlihat pada latar terang. Escape mengembalikan fokus ke pemicu. |
| dialog-en | Pada latar gelap, Enter membuka gambar. Tombol Close bergaris merah muda di atas gambar. Escape mengembalikan fokus ke tautan gambar pemicu. |
| result-id | Masukkan P098 setelah indeks tampil. Tab jangkau judul hasil terbungkus dua baris. Garis luar mengikuti kedua baris. Enter membuka tujuan dan teks format HTML tersedia. |
| feedback-en | Ketik objek kosong. Periksa, lalu ulangi. Fokus kembali ke isian dan hasil yang dikoreksi memperlihatkan garis fokus pada Check. |
| captions-id | Tombol unduhan belum aktif pada selang yang tumpang tindih. Dua kali panah kiri menghasilkan batas 3.000 ms. Tab dan Enter mengunduh isi yang sama dengan pratinjau. |
| pause-en | Enter memutar pasangan. Tab dan Spasi menjeda keduanya. Shift+Tab kembali ke Play together. Garis fokus pada Pause tidak tertutup pemutar. |

Keenam alur dijalankan pada kedua bahasa, juga dalam tema yang berlawanan. Tidak ditemukan jebakan pada alur tersebut. Penilaian A11Y02 bersandar pada seluruh keluarga kendali yang ditemukan, lintasan Tab, pengujian interaksi dan ulasan visual ini. Pengujian dengan teknologi bantu manusia tetap terpisah pada NEW-A11Y01.
## Cakupan edisi akhir

Dua catatan keyboard-before-find.json dan keyboard-before-index.json berasal dari diagnosis edisi pendahulu. Untuk keputusan sekarang gunakan keyboard.json, keyboard-work.json dan keyboard-scope.json. Atlas metode memiliki pilihan tujuan dan pencarian lokal. Perilaku saat kedua kontrol disembunyikan tanpa JavaScript, keadaan hasil kosong, pergantian bahasa dan pembukaan 72 pembahasan dicatat dalam ../recovery/decisions.json. Tinjauan kontrol dan media cetak ada dalam ../recovery/locale-review.md.
