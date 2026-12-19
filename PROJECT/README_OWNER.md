# Mulai dari sini

Paket ini untuk peninjauan privat. Gunakan salinan hasil ekstraksi dan simpan ZIP asli sebagai cadangan. Di PowerShell, dari direktori yang berisi dokumen ini, jalankan perintah berikut.

~~~powershell
python -B -X utf8 tests/serve.py --port 8000
~~~

Buka [Beranda](http://127.0.0.1:8000/), [Masterclass Indonesia](http://127.0.0.1:8000/vibe-coding/) atau [English masterclass](http://127.0.0.1:8000/en/vibe-coding/). Gunakan Ctrl+C untuk menghentikan server. Gunakan HTTP lokal supaya fungsi pencarian dan pembacaan data dapat bekerja. Situs tidak membutuhkan akun, model, pembayaran atau akses jaringan publik.

### Latihan penerapan pada 28 modul

Buka [Uji batas sebelum meminta bukti](http://127.0.0.1:8000/academy/pa08/index.html#fieldwork-B13) atau [Check the boundary before asking for a proof](http://127.0.0.1:8000/en/academy/pa08/index.html#fieldwork-B13). Coba nilai nol sebelum membuka jawaban. Bandingkan hasilnya dengan batas ketat yang diminta soal.

Pada [PA20](http://127.0.0.1:8000/academy/pa20/index.html#fieldwork-A02), cari tahap yang membuat kode hanya berhasil di sesi lama. Pada [PA35](http://127.0.0.1:8000/academy/pa35/), periksa apa yang terlewat saat menilai video dari beberapa gambar diam. Ada 47 latihan penerapan baru. Gunakan Enter atau Spasi untuk membuka bagian dan menyingkap jawaban sesudah membuat keputusan. Latihan tetap dapat dibaca tanpa JavaScript.

### Latihan di Atlas Metode

Mulai dari [Kesepakatan yang tetap salah](http://127.0.0.1:8000/methods/index.html#check-PA08) atau [Prompt clarity and evidence](http://127.0.0.1:8000/en/methods/index.html#check-PA35). Baca situasinya, buat keputusan sendiri, lalu buka pembahasan. Pindah bahasa pada tautan langsung untuk memeriksa pasangan latihan yang sama. Seluruh 21 latihan dipertahankan. Jawaban tidak dikirim atau direkam.

### Jalur mencoba program

1. Pilih bab 8 untuk Kanon Mursofi. Uji keputusan di akhir bab dan tandai selesai.
2. Buka [G33](http://127.0.0.1:8000/vibe-coding/10/#G33). Pilih PASS dan coba ekspor. Sistem mengarahkan Anda ke kolom bukti jika kosong. Buka bab 13 untuk memahami perbedaan akses dan visibilitas.
3. Pelajari contoh HOLD di bab 14. Salin atau unduh templat bab 15 dan prompt bab 16. Periksa apakah cakupan dan bukti konsisten.
4. Di bab 18, periksa katalog sintetis, bandingkan jumlah per koleksi, dan nilai pekerjaan menggunakan rubrik. Di bab 19, jawab sebelum membuka penjelasan. Bab 20 dapat dicari langsung.
5. Ubah bahasa atau tema sambil belajar. Status disimpan pada profil browser dan alamat lokal yang sama bila diizinkan. Hindari memasukkan rahasia atau data pribadi. Cadangkan CSV sebelum membersihkan penyimpanan.

### Meja telaah privat

Jalankan dari direktori utama pada salinan hasil ekstraksi.

~~~powershell
python -B -X utf8 qa/review.py
~~~

Buka [Meja telaah](http://127.0.0.1:8787/_review/). Server khusus ini membuka halaman website dan tiga berkas alat telaah pada alamat loopback. Jangan menerbitkannya. Pilih bahasa antarmuka, cari ID atau judul lalu buka tautan ID dan EN untuk memeriksa halaman asli. Kolom teks menyertakan materi yang terlipat. Tata letak, blok kode, notifikasi dan status formulir perlu diperiksa pada halaman langsung. Salin versi yang diperlukan dari halaman asli.

Catatan hanya ada di memori tab sampai diekspor. Simpan JSON di lokasi privat. Impor menolak versi situs berbeda dan keterangan kosong. Penggabungan hanya menampilkan 30 catatan terakhir, ekspor menyimpan semuanya. Identitas yang diketik merupakan pernyataan peninjau yang perlu dikonfirmasi. Tidak ada pengesahan otomatis. Tutup server dengan Ctrl+C.

### Dokumen penting

- GO_HOLD.md memuat keputusan produk. PRD.md dan PRODUCT_OWNER_SCOPE_CHANGE.md menjelaskan cakupan.
- QA_REPORT.md, DEFECT_REGISTER.csv, UI_UX_REPORT.md, CURRICULUM_REVIEW.md dan PERFORMANCE_REPORT.md merinci perbaikan, pengujian beserta batasnya.
- SOURCE_REVIEW.md menjelaskan status NEW-SRC02 dan NEW-SRC04. Keputusan terbaru ada di evidence/final/source-coverage.json. Bukti penanganan 10 penghambat ada di evidence/release8/resolution.csv. Kondisi sebelumnya tersimpan di evidence/candidate-history.
- HUMAN_VALIDATION.md berisi prosedur yang belum dijalankan manusia. MEDIA_RIGHTS_REGISTER.csv menjelaskan pembatasan penerbitan.
- README_DEPLOY.md dan ENGINEERING.md menjelaskan build, pengujian dan pemulihan.
- UI_UX_REPORT.md mencatat pengujian suara aktual. Hasil uji petik berbahasa Inggris terpisah dari kebutuhan penyunting manusia di HUMAN_VALIDATION.md.
- Semua bukti dapat dicari melalui EVIDENCE_INDEX.csv. SHA256SUMS.txt meliputi seluruh berkas selain manifes itu sendiri.

Server pratinjau tests/serve.py hanya menyajikan website/. Dokumen sumber, bukti QA, skrip lama dan rekaman audit tidak boleh dibuka sebagai direktori web.
