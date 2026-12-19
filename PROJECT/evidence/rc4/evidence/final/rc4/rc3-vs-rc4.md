# RC3 dan RC4 · hasil pemeriksaan lokal

**Keputusan produk tetap HOLD.** Tiga gerbang yang gagal meminta seluruh ID terpenuhi. Penambahan 27 pekerjaan belum menutup ketiganya. Bukti izin lokal dan pengujian otomatis tidak menghapus kebutuhan pemeriksaan manusia dan persetujuan publikasi.

| Ukuran | RC3 | RC4 |
| --- | ---: | ---: |
| Brief gambar terpenuhi | 106/200 | 122/200 |
| Brief video terpenuhi | 10/50 | 16/50 |
| Studi kasus terpenuhi | 16/50 | 21/50 |
| Seluruh pekerjaan terbuka termasuk parsial | 168 | 141 |
| Koleksi gambar untuk belajar | 278 | 299 |
| Video generatif senyap | 80 | 88 |
| Sesi latihan gambar dan video | 126 | 155 |
| Tampilan latihan diuji dalam dua bahasa | 252 | 310 |
| Register hak berkas situs | 860 | 902 |
| Berkas situs | 3.092 | 3.136 |
| Halaman HTML | 1.730 | 1.730 |
| Ukuran situs dalam byte | 120.938.772 | 148.014.708 |
| Unit lokalisasi sumber yang belum dinilai | 10.467 | 9.414 |

Status tiap gerbang dicatat di [tabel perubahan](../gate-changes.csv) dan [hasil lengkap](../gate-results.csv). RC3 mencatat 85 PASS, 3 FAIL dan 12 BLOCKED. Dua gerbang paket RC4 menunggu verifikasi arsip kandidat sebelum status akhir dapat ditetapkan. [Keputusan rilis](../../../RELEASE_STATUS.md) mengacu pada arsip yang diserahkan. [Bukti RC3](../../prior-rc3/gate-results.csv) tetap tersedia.

## Pekerjaan yang dipenuhi

- **Gambar** — IMG007, IMG009, IMG030, IMG037, IMG064, IMG084, IMG094, IMG095, IMG098, IMG107, IMG108, IMG119, IMG126, IMG144, IMG171 dan IMG174.
- **Video** — VID004, VID013, VID021, VID022, VID027 dan VID032.
- **Eksperimen** — CMP16, CMP18, CMP23, CMP26 dan CMP27. Penilaian pada [lembar perbandingan](case-reviews.json) menampilkan keluaran sebelum dan sesudah, kondisi, satu perubahan dan rubrik. CMP26 memperlihatkan hasil negatif. Penambahan kata “frontal” masih menghasilkan tampak samping. Keberadaan eksperimen dinilai terpisah dari keberhasilan instruksi.

Lihat [pelacakan 300 pekerjaan](work-orders.csv), [27 ID baru](new-matches.csv) dan [141 yang belum selesai](open-orders.csv). Setiap baris tetap memakai brief asli. Semua 132 kecocokan lama diperiksa kembali terhadap rute dan aset sebelumnya. Latihan parsial IMG041, IMG079, IMG080, IMG124, VID014 dan VID024 tetap terbuka. Pada VID014 pemberi belum melepas kotak di akhir video. Pada VID024 adonan terbelah ketika tangan menyapu permukaan. Belum ada bukti yang memenuhi brief untuk 29 studi kasus tersisa.

## Apa yang berubah

Peta [perubahan berkas](../revision.json) mencatat nol penghapusan, 44 berkas baru dan lima perubahan pada situs. Empat halaman ruang gambar dan video serta skrip portfolio.js berubah. Fitur baru mencakup penyaring edisi terbaru, pencarian model, sumber per hasil, perbandingan revisi, dan jeda pengamatan awal, tengah serta akhir. Semua 252 rekaman uji latihan lama tetap cocok. Pemutaran dimulai setelah tindakan pengguna. Gambar, video, latihan dan data sumber untuk contoh baru berada di perangkat.

[Sumber RC3](intake.json) diverifikasi atas 5.959 entri. Hash SHA-256 ZIP semula adalah fca7d05c9dd97e998587a805e69524ae598345a550683c27091d0197cd100179. Identitas pohon situs berubah dari 2a8f15395225c01de91aa03a5221a50818c0b69c05e7407c38377610d8b6ac05 menjadi 13bb434d4f3b1e04c1a0581d9d13410484b282f585b7e71985a134ed3242c77b.

## Cakupan dan keterbatasan uji

- [Uji ruang latihan](../closure/portfolio-qa.json) memeriksa 310 tampilan, 38 jalur pemutaran, 34 pemeriksaan axe serta uji filter, salin, pulihkan dan ekspor. Uji [pohon aksesibilitas](accessibility.json) mencakup 58 tampilan tambahan dan 48 tombol jeda. Delapan klip baru menghasilkan 587 bingkai pada kecepatan normal di Chromium tanpa bingkai terlewat.
- [Keandalan lokal](../recovery/limits.json) menyertakan permintaan penuh dan rentang untuk 90 MP4. Pemeriksaan visual ditandatangani sebagai pemeriksaan AI internal. Kegagalan sementara dan perbaikan uji dapat dibaca di [log pengulangan](retests.json).
- [Peninjauan bahasa sumber](locale.json) memisahkan 1.053 judul pendek yang sudah diperiksa menurut topik. Ini tidak menyatakan isi artikel telah ditelaah secara semantik. Bukti 97.140 unit sumber juga belum cukup untuk menyatakan cakupan penuh.
- NEW-MED01, NEW-MED02 dan NEW-PED03 gagal. NEW-SRC02, NEW-SRC04, NEW-I18N01 dan NEW-A11Y01 masih memerlukan penelaahan. MED03 dan NEW-MED04 menunggu penilaian izin publik. Enam gerbang publikasi tetap diblokir sesuai keputusan untuk bekerja lokal. Tidak ada percobaan mendaftarkan host, mengunggah situs atau mengaktifkan pengindeksan.

Uji mendeteksi kegagalan yang tercakup skenario dan data yang diperiksa. Hasilnya tidak menjamin bebas galat dalam setiap kondisi penggunaan.
