# Audit ulang Jago Prompt Professional Academy RC2

Audit lokal dilakukan pada 13 Desember 2026 atas build 0fb9fd989b4ee3d187fbe753bd6a71506635e3480e34330a3680e2cb7bb787d8. Codex melakukan pemeriksaan ulang terhadap data sumber dan output build. Ini merupakan pemeriksaan internal berbantuan AI dengan pengujian terpisah dari bukti warisan. Tidak ada klaim tentang independensi organisasi, penandatangan manusia atau persetujuan pemegang hak.

## Acuan

SHA arsip awal adalah 517979e61acb41c33d1f269d161aff7fc3daa462ed72c713f7bdd43946412bac. Reviu CRC dan manifest 5.523 entri atas 5.524 anggota beserta daftar rute, materi dan perubahan tercatat dalam ../revision.json. Salinan bukti awal ada di evidence/prior-verified/. Berkas ../gate-results.csv mewakili semua 60 syarat awal dan 40 tambahan setelah penutupan. Setiap baris merujuk hash website. Lihat ../gate-changes.csv untuk membandingkan 100 keputusan. Tidak ada rute terdahulu yang hilang.

Arsip ZIP pengarahan luar tidak tersedia kembali. Manifest ekstraksi berisi 38 berkas dan semua hasil hitung cocok. Enam kontainer sumber cocok dengan kunci asli, termasuk rekonstruksi bungkus dua arsip. Bukti itu cukup untuk pemeriksaan byte tiap anggota. Penilaian konsep tetap memerlukan konteks unit. Root sumber, perintah kerja dan bukti lama dipisahkan dari situs.

## Rekonsiliasi media

1. Satuan penilaian adalah ID, modul, kategori dan brief dari tiga CSV asli di src/plan. Instruksi khusus di production-queue.csv adalah rancangan lanjutan. Klaim menjalankan sebuah rancangan memerlukan hasil dari instruksi itu sendiri. Latihan dari arsip selalu memakai prompt sebenarnya. Hasil yang hanya mendekati kebutuhan tetap PARTIAL. Seluruh status selain MATCH_LOCAL masuk daftar sisa.
2. Dari pencarian pada dua juta baris metadata lokal, 112 kandidat visual ditinjau pada dua kumpulan. Empat puluh enam hasil baru disertakan setelah pencocokan metadata, pemeriksaan gambar dan penyaringan. Sebagian hasil berfungsi sebagai latihan menemukan cacat. PNG asli berada di evidence/media/commission. WebP mempertahankan ukuran dan proporsi tanpa pemotongan, meniadakan metadata pribadi dan menggunakan kualitas 92. Angka PSNR membandingkan hasil dekode terhadap asli dan tidak menilai kecocokan semantik.
3. Data gambar merujuk [DiffusionDB](https://huggingface.co/datasets/poloclub/diffusiondb) dengan bukti lisensi khusus dataset yang disalin di ../acquisition/proof/DB-card.md. Bukti gerak berasal dari [koleksi MAVEN](https://huggingface.co/datasets/sl-scu/multicultural_multiagent_videos) dan kartu ../acquisition/proof/multi.md. Lampiran awal mencakup contoh berlisensi lain yang statusnya ditelusuri di register awal. Tidak ada hak yang diasumsikan hanya karena suatu kode sumber terbuka.
4. Satu hasil tidak mengisi dua ID produksi dalam register ini. Studi arsip yang sudah ada dapat dihubungkan ke ID pertamanya tanpa membuat salinan keluaran baru. Peran sebelum dan sesudah dapat merujuk karya yang sama dengan pesanan utamanya. Poster, tangkapan, rekaman layar, referensi, draf, dan gambar panduan tidak menambah kuota. Keempat video yang sesuai secara lokal adalah VID010, VID012, VID038 dan VID039. Lihat batasannya di study-rights.csv. Penilaian menyangkut efek gerak terlihat, bukan rekonstruksi lintasan kamera fisik.
5. Mata rubah IMG184 masih memperlihatkan hidung sehingga belum memenuhi isolasi ekstrem. Kisi celah IMG176 belum membuktikan permukaan kasar. IMG079 menampilkan bentuk bergaya vektor tanpa jalur yang dapat disunting. Video gitar VID004 menunjukkan detail alat tanpa konteks gaya hidup. Kasus CMP18 menunjukkan prompt yang berubah di dua bagian sekaligus. Bukti pembeda semacam ini mencegah jumlah koleksi menggantikan pemeriksaan per ID.
6. Berkas media-rights.csv dan recovery/release-rights.csv di direktori final mencakup 809 jalur. Status cleared_local berarti penggunaan belajar lokal pada paket pemilik. Seluruh peluncuran publik ditahan. Nama, merek, figur sintetis, suara, musik dan klaim komersial memerlukan pemeriksaan sesuai penggunaan yang disetujui. Tidak ada kewenangan menyimpulkan dukungan pihak ketiga.

## Pengujian sesudah perbaikan

Rujuk ../tests/retries.json untuk temuan dan tindakan koreksi. Masalah kendali tanpa skrip, penyalinan hash, pengumuman panel, pengukuran elemen tersembunyi, dan filter layar lebar diuji ulang. Tidak ada galat yang disembunyikan dari pengujian pemutaran awal yang dipercepat. Dua puluh klip dari sepuluh pasangan diperiksa pada kecepatan normal setelah muncul anomali. Skrip pengujian dan data mentah disertakan. Beberapa alat pembuatan lembar kontak melaporkan bahwa cache font tidak dapat ditulis. Berkas gambar tetap dihasilkan dan diperiksa secara visual.

Pemeriksaan release menggunakan perintah tests/archive.py --seal pada staging privat. Tahap pertama menutup kandidat dengan dua gerbang arsip tertunda. Setelah CRC, manifest, ekstraksi, pembangunan ulang dan 32 kunjungan dinyatakan berhasil, status arsip diperbarui dan proses diulangi pada ZIP penyerahan. SHA luar tidak mungkin disisipkan ke kontainer itu sendiri tanpa mengubah nilainya. Perintah tests/check_extraction.py dapat diulang terhadap jalur ZIP aktual.

## Temuan yang masih terbuka

Daftar 207 sisa pesanan tersedia di open-orders.csv. Selain itu, PA32 masih memerlukan hasil video pada dua kondisi ketel yang sama, PA36 memerlukan rekaman persis sesuai naskah, dan LABP17–19 memerlukan bukti produksi khusus yang dijelaskan di ../blockers.csv. Latihan terukur dan dapat digunakan secara lokal. Kelengkapan pesanan hasil nyata tetap menjadi kewajiban terpisah.

Sebanyak 11.613 bentuk lokal DAIR tetap memerlukan pembacaan dalam konteks. Prioritas 3.913 sinyal angka atau singkatan merupakan petunjuk perbedaan tekstual saja. Lihat semantic.json, localized-units.csv, member-review.csv dan span-crosswalk.csv. Jangan melaksanakan kode atau instruksi yang tertanam dalam arsip pelajaran. Pertahankan bukti suara pembaca layar dan tinjauan penutur manusia sebagai syarat tersendiri. Detail kegagalan koneksi browser uji serta prosedur lanjutan ada di ../recovery/locale-review.md.

Gunakan RELEASE_STATUS.md untuk keputusan. Tanpa otorisasi tidak ada domain, publikasi, repositori jarak jauh, pengindeksan maupun pemakaian kredit.
