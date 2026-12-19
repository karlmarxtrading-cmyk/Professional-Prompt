# PROFESSIONAL VIBE CODING
## Dari gagasan menjadi software yang benar-benar layak dioperasikan

**Jago Prompt Professional Academy — Materi pengayaan**  
**Filosofi:** AI itu jenius, manusia itu ahli.  
**Metodologi:** Kanon Mursofi — Delapan Langkah Membuat Website Bersama AI  
**Tingkat:** Pemula hingga profesional; dapat dipelajari tanpa harus menguasai seluruh bahasa pemrograman terlebih dahulu.  
**Hasil belajar:** mampu mengarahkan, mengawasi, mengevaluasi, dan mengambil keputusan atas proyek software berbantuan AI berdasarkan standar mutu dan bukti.

> **Simple on the outside. Solid on the inside. Scalable for the future.**
>
> Website yang baik bukan website yang hanya bisa dibuka. Website yang baik menyelesaikan kebutuhan pengguna, menjaga data, dapat dipelihara, dan lulus pengujian yang relevan.

---

## Peta belajar

| Bagian | Yang akan dikuasai |
|---|---|
| 1–3 | Tujuan vibe coding profesional, pembagian peran, dan tingkat kematangan produk |
| 4–5 | Enam belas standar mutu software, prinsip SOLID, dan pilihan arsitektur |
| 6–7 | Pengalaman pengguna, data, keamanan, biaya, dan kesiapan operasional |
| 8–9 | Kanon delapan langkah dan cara menghubungkannya dengan standar mutu |
| 10–12 | Lima puluh gerbang production readiness, metode pengujian, dan aturan GO/HOLD |
| 13–14 | Studi kasus Dynanca dan contoh simulasi keputusan release |
| 15–17 | Template dokumen, prompt siap pakai, dan cara memperbaiki tanpa regresi |
| 18–20 | Proyek latihan, evaluasi pemahaman, kamus dan referensi |

**Cara menggunakan materi ini:** mulai dari tujuan akhir, pahami delapan langkah, kemudian gunakan daftar 50 gerbang sebagai referensi saat praktik. Tidak perlu menghafalkan 50 nama pengujian sebelum memulai proyek. Yang penting adalah memahami apa yang harus dibuktikan dan kapan keputusan untuk merilis produk dapat diambil.

**Asal materi:** urutan dan tanggung jawab delapan langkah mengikuti bagian *KANON MURSOFI — Delapan Langkah Membuat Website Bersama AI* dalam `LES AI -1(3).html`. Enam belas standar engineering, daftar 50 gerbang, dan siklus pengujian mengikuti naskah yang diberikan oleh pemilik Jago Prompt. Penjelasan, contoh, metode pengujian, dan rubrik di bawah merupakan pengembangan pedagogis; daftar 50 gerbang ini adalah kerangka kurikulum Jago Prompt, bukan sertifikasi resmi suatu lembaga atau klaim bahwa semua proyek terdahulu telah lulus 50 pengujian.

---

## 1. Tujuan sebenarnya dari vibe coding

### 1.1 Apa yang dimaksud dengan vibe coding profesional?

Dalam penggunaan sehari-hari, istilah *vibe coding* dapat merujuk pada membuat software dengan menyampaikan maksud dalam bahasa alami kepada AI yang menghasilkan atau memodifikasi kode. Dalam Jago Prompt, kita menggunakan pendekatan **vibe coding profesional yang terstruktur dan berbasis bukti**.

Manusia tidak harus mengetik setiap baris kode sendiri. Akan tetapi, seseorang tetap harus mengetahui kebutuhan pengguna, menentukan apa yang benar, menilai kualitas, memahami konsekuensi, mengendalikan biaya, dan memutuskan apakah pekerjaan dapat diterima.

Misalnya, seorang guru ingin membuat website latihan matematika. Ia mungkin tidak tahu cara menulis query database. Namun, ia perlu dapat menjelaskan perbedaan soal gratis dan premium, aturan penilaian, kapan pembahasan muncul, cara penyimpanan progres, serta apakah jawaban matematika benar. AI dapat membantu memilih dan menjalankan implementasi teknis. Guru bertanggung jawab memastikan hasilnya sesuai tujuan.

**Tujuannya bukan belajar membuat kode sebanyak mungkin. Tujuannya adalah menghasilkan nilai nyata bagi manusia melalui software yang berfungsi dan dapat dipertanggungjawabkan.**

### 1.2 Mengapa website yang terlihat bagus belum tentu software yang bagus?

Bayangkan dua website memiliki tampilan identik. Keduanya punya halaman login, katalog, tombol pembayaran, dan dashboard.

Website A memperlihatkan tampilan menarik, tetapi tombol pembayaran hanya menampilkan pesan sukses, data latihan hilang saat browser ditutup, dan pengguna dapat membuka data orang lain dengan mengganti nomor pada URL.

Website B benar-benar memeriksa hak akses di server, menyimpan progres, memverifikasi status pembayaran, menampilkan pesan kesalahan yang tepat, dan memiliki pengujian untuk mencegah masalah yang sama muncul lagi.

Secara visual keduanya bisa terlihat setara. Secara engineering keduanya berbeda jauh. Website A adalah demonstrasi tampilan yang berbahaya apabila dijual sebagai produk nyata; Website B memiliki dasar untuk menjadi produk yang dapat dioperasikan, dengan syarat seluruh gerbang release lainnya juga terpenuhi.

### 1.3 Tiga pertanyaan yang harus selalu diajukan

| Pertanyaan | Fokus |
|---|---|
| Apakah produk yang dibuat adalah produk yang memang dibutuhkan? | Kesesuaian kebutuhan dan nilai pengguna |
| Apakah produk dibuat dengan benar? | Kualitas implementasi, arsitektur, keamanan dan fungsi |
| Apakah ada bukti yang cukup untuk menggunakannya dalam kondisi nyata? | Pengujian, operasional dan keputusan release |

Kita dapat menghasilkan banyak baris kode dan tetap gagal menjawab ketiganya. Sebaliknya, software sederhana dengan sedikit fitur yang tepat, teruji, dan dapat dirawat bisa menjadi produk yang lebih baik.

### 1.4 AI membantu mengurangi skill gap, bukan menghapus tanggung jawab

AI dapat membantu pemula belajar terminologi, memahami source code, menyusun PRD, menulis program, membuat test case, dan menjelaskan laporan kesalahan. Namun, kemampuan mengarahkan AI tidak identik dengan menguasai seluruh disiplin software engineering. Untuk sistem berisiko tinggi, tetap libatkan ahli yang relevan.

Kesenjangan kemampuan diperkecil melalui proses belajar dan verifikasi:

```text
Kebutuhan manusia
    -> diskusi dengan AI
    -> pemahaman dan keputusan manusia
    -> persyaratan yang dapat diuji
    -> implementasi oleh agen
    -> pemeriksaan nyata
    -> peningkatan produk dan keahlian manusia
```

AI yang lebih cerdas merupakan kesempatan untuk meningkatkan standar hasil. Mengurangi biaya produksi dengan mengorbankan keamanan, mutu, atau fungsi justru dapat menciptakan biaya perbaikan di masa depan.

### 1.5 Produktivitas, kualitas, dan nilai ekonomi

Peningkatan produktivitas tidak harus berarti membuat sepuluh website dengan kualitas yang sama. Penghematan waktu bisa digunakan untuk menyempurnakan satu produk: pengujian lebih lengkap, UI/UX lebih baik, dokumentasi lebih jelas, pemulihan data lebih andal, dan fitur yang lebih relevan.

Dalam bisnis SaaS, ini dapat mendukung persaingan melalui kualitas dan manfaat pelanggan, bukan sekadar perlombaan harga. Namun, software yang dibangun dengan baik belum tentu laku; validasi masalah, target pasar, biaya operasional, dan kemauan pelanggan membayar tetap diperlukan. Production readiness adalah bukti kesiapan teknis dan operasional dalam lingkup tertentu, bukan jaminan penjualan.

---

## 2. Peran manusia, ChatGPT, agen eksekutor, dan auditor

Kanon Mursofi menempatkan manusia sebagai pengambil keputusan. AI dapat mengerjakan tugas yang rumit, tetapi tidak boleh mengganti kebutuhan resmi atau mengambil keputusan yang tidak diizinkan.

| Peran | Tanggung jawab utama |
|---|---|
| Pemilik proyek / product owner (manusia) | Menentukan tujuan, memilih ide, membuat `brainstorming.md` sendiri, mengesahkan PRD, menyetujui biaya dan release |
| ChatGPT Chat / AI penasihat | Membantu brainstorming, menjelaskan konsep, menyusun PRD dan ZIP arahan, membantu menginterpretasi respons agen |
| AI Agent Work / Codex / Claude | Membaca kontrak, menulis atau memperbaiki software, menjalankan pengujian dan menghasilkan artefak |
| Auditor (AI lain dan/atau manusia) | Memeriksa hasil terhadap PRD, menilai bukti, mengulangi tes penting dan memberi rekomendasi GO/HOLD |
| Operator / pengelola production | Mengendalikan konfigurasi, deployment, pemantauan, backup dan penanganan insiden |
| File dan penyimpanan versi | Menjaga dokumen keputusan, source, hasil tes dan hasil proyek agar dapat ditelusuri dan dipulihkan |

Satu agen dapat melakukan beberapa peran jika alat dan izin memungkinkan. Namun, memisahkan tahap eksekusi dari pemeriksaan membantu menemukan kesalahan yang terlewat. Mengganti model AI untuk audit tidak otomatis membuat audit independen: auditor harus benar-benar memeriksa source dan bukti, bukan sekadar menyetujui kesimpulan sebelumnya.

**Prinsip kendali:** akses paling sedikit yang diperlukan, lingkungan terisolasi, data pengujian yang aman, tidak ada pembayaran/deployment/penghapusan data tanpa persetujuan. Jangan memasukkan kredensial asli ke dalam percakapan atau arsip yang dibagikan.

---

## 3. Tingkat kematangan: dari ide sampai production

| Tahap | Apa yang telah dibuktikan | Apa yang belum tentu terbukti |
|---|---|---|
| Ide | Masalah dan arah produk sudah dipikirkan | Kelayakan implementasi |
| Prototype | Sebagian konsep dapat didemonstrasikan | Semua fitur, data, keamanan |
| MVP | Fitur inti menyelesaikan kebutuhan minimum | Kesiapan penggunaan di setiap skala |
| Build berhasil | Kode dapat dibangun pada lingkungan tertentu | Fungsi bisnis, keamanan, UX |
| Release candidate | Versi lengkap yang siap diaudit dan diuji lebih lanjut | Seluruh gerbang rilis lulus |
| Pre-deployment GO | Semua gerbang wajib sebelum deployment lulus pada lingkup yang disepakati | Kondisi server production aktual |
| Live verified / production GO | Versi yang dirilis telah lulus pemeriksaan live yang diwajibkan | Bebas bug selamanya; jaminan kinerja di luar beban yang diuji |

MVP (*minimum viable product*) berarti cakupan fitur minimum yang bernilai, bukan kualitas minimum yang tidak aman. Prototipe boleh belum lengkap jika dinyatakan dengan jelas. Jangan memberi label production pada prototipe.

**Catatan tentang persentase:** 100% production ready, dalam kerangka kelas ini, hanya berarti 100% gerbang wajib yang berlaku telah lulus sesuai lingkup dan lingkungan penerimaan. Itu tidak berarti software dijamin bebas dari semua bug atau ancaman di masa depan. Jika deployment belum diizinkan, laporkan kesiapan pra-deployment, bukan kesiapan live yang belum diuji.

---

## 4. Enam belas standar tujuan vibe coding

Ini adalah standar akhir yang harus diterjemahkan menjadi tindakan, acceptance criteria, dan pengujian. Istilah seperti *clean code* dan *scalable* adalah atribut mutu; *production ready* adalah kesimpulan berdasarkan bukti. Tidak semua istilah merupakan nama sertifikasi formal.

### 4.1 Clean Code — kode yang jelas

Clean code berarti programmer atau agen berikutnya dapat memahami maksud kode tanpa harus menebak. Penamaan menjelaskan makna, fungsi mempunyai tanggung jawab yang cukup fokus, dan logika yang sama tidak diduplikasi secara tidak perlu.

Contoh ilustrasi PHP:

```php
function c($a, $b) {
    return $a * $b;
}
```

Dibandingkan:

```php
function calculateTotal($unitPrice, $quantity) {
    return $unitPrice * $quantity;
}
```

Keduanya melakukan perkalian, tetapi versi kedua menjelaskan maksud parameter dan fungsi. Pada transaksi nyata, pilih representasi uang yang tepat (misalnya satuan terkecil dalam integer atau decimal), validasi nilai, dan uji aturan bisnis seperti pajak, pembulatan, diskon, dan mata uang. Nama bagus saja belum cukup.

Cara memeriksa: lint dan formatter, review penamaan, tanggung jawab fungsi, kode mati, duplikasi aturan bisnis, dokumentasi untuk keputusan yang tidak jelas, dan tes yang memastikan refactor tidak mengubah perilaku.

Hindari menjadikan jumlah baris kode sebagai target. Satu fungsi panjang mungkin perlu dipecah; tetapi memecahnya menjadi puluhan fungsi kecil tanpa manfaat juga menambah kerumitan.

### 4.2 Solid Architecture — arsitektur yang kokoh

Arsitektur merupakan pembagian komponen, kontrak antarkomponen, alur data, dan keputusan tentang lokasi aturan bisnis. Arsitektur yang kokoh membatasi dampak perubahan.

Contoh pemisahan konseptual:

```text
Browser / UI
    -> route / controller
    -> application service / use case
    -> domain rules / authorization
    -> repository atau data access (bila memang diperlukan)
    -> database / private storage
```

Framework dapat menggunakan susunan berbeda; ini bukan kewajiban membuat lima lapisan di setiap proyek. Aturan akses tidak boleh hanya disimpan di tombol UI. Controller yang berbeda tidak boleh mempunyai definisi Premium yang saling bertentangan.

Cara memeriksa: peta komponen dan alur data, konsistensi aturan bisnis, kontrak API, dependensi, uji batas antar modul, perubahan kecil yang tidak merusak alur lain, dan alasan keputusan arsitektur.

### 4.3 Scalability — mampu berkembang sesuai kebutuhan

Scalability adalah kemampuan sistem melayani pertumbuhan data, pengguna, dan aktivitas dalam batas waktu respons, biaya, dan stabilitas yang ditetapkan.

Jumlah akun terdaftar berbeda dari jumlah pengguna bersamaan. Sebuah SaaS dengan 100.000 akun mungkin hanya memiliki ratusan pengguna aktif pada satu waktu. Sebaliknya, aplikasi ujian dengan 1.000 peserta serentak membutuhkan persiapan khusus meski jumlah akun total kecil.

Cara meningkatkan kapasitas jika dibutuhkan: query efisien dan indeks yang tepat, pagination, caching dengan invalidasi benar, pemrosesan tugas berat melalui antrean jika sesuai, pembatasan permintaan, serta penambahan kapasitas berdasarkan pengukuran. Skalabilitas tidak berarti langsung memilih microservices, Kubernetes, atau server mahal.

Cara memeriksa: tetapkan profil beban dalam PRD; ukur latency p95, throughput, error rate, CPU/RAM, database query dan biaya pada pengujian beban yang diizinkan. Jangan mengklaim sanggup melayani 100.000 pengguna jika belum pernah menguji beban yang relevan.

### 4.4 Maintainability — mudah dipelihara

Software harus dapat diperbaiki oleh pengembang yang bukan pembuat awal. Dokumentasi instalasi, konfigurasi, perintah tes, migrasi, dan penjelasan keputusan penting harus tersedia. Dependensi perlu diperbarui secara terkendali.

Bukti: pengembang lain dapat membuka source, memasang dependensi, menjalankan build dan tes dari petunjuk yang tersedia; sebuah perbaikan kecil dapat dibuat tanpa harus memahami semua komponen sekaligus.

### 4.5 Modularity — tanggung jawab komponen terpisah

Modul katalog, autentikasi, entitlement, latihan, dan pembayaran mempunyai tanggung jawab berbeda, walaupun berada dalam satu aplikasi. Komponen UI yang dapat dipakai ulang sebaiknya dikelola secara konsisten. Modul tidak perlu mengetahui detail internal modul lain yang tidak relevan.

Bukti: dependensi jelas, aturan bisnis terpusat sesuai domainnya, pengujian modul dan integrasi, serta perubahan katalog tidak mengubah perhitungan pembayaran.

### 4.6 Extensibility — mudah diperluas

Produk dapat berkembang untuk memenuhi kebutuhan baru yang masuk akal tanpa ditulis ulang secara total. Misalnya, penambahan koleksi soal baru dilakukan melalui manifest atau data yang tervalidasi, bukan perubahan hardcode di puluhan halaman.

Bukti: demonstrasi menambah fitur atau tipe data baru dengan perubahan terbatas dan tes lama tetap lulus. Jangan membuat sistem plugin kompleks hanya demi kebutuhan hipotetis yang belum ada.

### 4.7 Secure by Design — keamanan sejak awal

Keamanan bukan pekerjaan terakhir setelah desain selesai. Tentukan data yang sensitif, aktor, izin, batas kepercayaan, dan ancaman saat merancang produk.

Contohnya: password di-hash dengan mekanisme yang sesuai; secret hanya ada di lingkungan server; validasi input di server; otorisasi per resource; perlindungan sesi; query terparameterisasi; data privat tidak disalin ke frontend build.

Bukti: threat model sederhana, review konfigurasi, pengujian autentikasi dan otorisasi positif maupun negatif, pemindaian dependensi/secrets, dan verifikasi kontrol keamanan relevan. Untuk aplikasi web, OWASP ASVS dapat digunakan sebagai rujukan kebutuhan verifikasi keamanan (lihat referensi).

### 4.8 Fault Tolerant — mampu menghadapi kegagalan yang direncanakan

Ketika layanan eksternal gagal, software tidak semestinya langsung merusak data atau membebankan pembayaran dua kali. Toleransi kegagalan berarti sistem menangani skenario tertentu secara aman dan memberikan keadaan yang dapat dipulihkan.

Bukti: simulasi timeout, respons gagal, proses berhenti di tengah, retry terbatas, idempotency untuk operasi yang tidak boleh berulang, dan pesan kesalahan yang berguna. Tidak semua aplikasi membutuhkan replikasi lintas wilayah; tingkat toleransi ditentukan oleh risiko dan target layanan.

### 4.9 Reliable / High Reliability — dapat diandalkan

Reliabilitas berarti sistem menjalankan fungsi yang diharapkan secara konsisten dalam kondisi yang dinyatakan. Jawaban yang sudah disimpan tidak menghilang; status langganan tetap konsisten; transaksi tidak terduplikasi.

Reliabilitas bukan sekadar ketersediaan halaman. Server yang online tetapi menyimpan jawaban salah tidak dapat diandalkan.

Bukti: pengujian berulang, invariants data, pemantauan error dan uptime, pemulihan yang diuji, serta target layanan yang realistis. Satu kali tes sukses bukan bukti uptime tahunan.

### 4.10 Performance Optimized — kinerja teroptimasi

Pengguna tidak perlu menunggu lama untuk pekerjaan biasa. Optimasi dilakukan berdasarkan bottleneck yang diukur, bukan dugaan.

Bukti: pengukuran sebelum/sesudah pada perangkat, jaringan, data dan beban yang sama; ukuran aset; latency; jumlah query; waktu render; tidak ada penurunan fungsi atau kualitas data. Jangan menghapus fitur wajib hanya untuk membuat skor performa tinggi.

### 4.11 Resource Efficient — hemat sumber daya

Resource efficiency berarti mutu yang dibutuhkan tercapai dengan penggunaan komputasi, penyimpanan, jaringan, layanan AI, waktu dan biaya yang wajar. Ini bukan dalih mengurangi target kualitas.

Bukti: profil CPU/RAM, ruang penyimpanan, ukuran build, biaya per transaksi atau per pengguna, batas API dan pengukuran pekerjaan ulang. Tetapkan anggaran sebelum menjalankan layanan berbayar.

Kanon kelas menekankan *full production, jangan takut bakar token*. Artinya jangan menghentikan pekerjaan demi angka token jika mutu belum tercapai dan sumber daya telah disetujui. Bukan berarti menghabiskan uang tanpa izin atau menganggap token banyak otomatis menghasilkan mutu.

### 4.12 Testable / Comprehensive Testability — mudah dibuktikan

Fungsi penting harus dapat diuji secara berulang. Pisahkan logika murni dari efek samping ketika membantu pengujian, gunakan data fixture, dan sediakan cara menjalankan tes di lingkungan terisolasi.

Bukti: test suite dengan assertions yang memeriksa hasil, data sintetis, perintah reproduksi, tes kegagalan, dan traceability dari requirement ke test case.

Tes yang hanya menjalankan program tanpa assertion penting tidak otomatis membuktikan fungsi benar. Angka coverage tinggi juga bukan jaminan bahwa risiko penting sudah diuji.

### 4.13 Zero Known Bugs — tidak ada cacat diketahui yang masih terbuka

Bug adalah perilaku yang tidak sesuai kebutuhan atau aturan yang disepakati. Zero known bugs adalah keadaan tidak adanya defect diketahui yang masih terbuka dalam cakupan release yang dinilai, setelah pengujian dan perbaikan.

Bukti: defect register, langkah reproduksi, hasil tes yang gagal sebelum perbaikan bila memungkinkan, hasil retest sesudah perbaikan, dan bukti tidak ada defect diketahui yang belum terselesaikan untuk target tersebut.

Bug kecil tetap bug jika melanggar requirement. Jika pemilik proyek menerima risiko atau menunda masalah yang masih terbuka, catat secara jujur; jangan mengklaim zero known bugs. Pemindaian terbatas tidak membuktikan ketiadaan bug yang belum ditemukan.

### 4.14 Zero Known Regressions — tidak ada fitur lama diketahui rusak

Regresi adalah fungsi yang sebelumnya benar lalu rusak akibat perubahan. Contohnya, perbaikan katalog guest membuat pengguna Premium tidak bisa mengerjakan soal atau progres lama terhapus.

Bukti: baseline versi sebelumnya, daftar perilaku yang harus dipertahankan, diff perubahan, regression suite, dan pengujian ulang fitur terdampak. Fitur yang berubah karena keputusan resmi pemilik tidak dianggap regresi jika persyaratan barunya dicatat dan diuji.

### 4.15 Lazy Interaction with Full Production — interaksi sederhana, fungsi lengkap

Dalam kerangka Jago Prompt, istilah ini menggabungkan pengalaman pengguna dengan prinsip pemuatan sumber daya sesuai kebutuhan. Pengguna cukup menghadapi pilihan yang relevan, sedangkan sistem yang kompleks bekerja di belakangnya.

Contoh: katalog 1.258 bank tidak harus merender seluruh kartu sekaligus. Tampilkan total yang akurat, pencarian, filter, dan 24 bank per halaman. Ketika pengguna memilih bank, muat data yang diperlukan setelah pemeriksaan izin. Semua tindakan wajib tetap benar-benar bekerja.

Bukti: uji perjalanan pengguna, jumlah langkah, keterbacaan, keyboard/touch, loading/error/empty state, pengujian pagination/filter, dan pengukuran aset yang dimuat. *Lazy loading* adalah teknik; *lazy interaction* adalah prinsip UX dalam kurikulum ini. Keduanya tidak identik dan bukan alasan menunda semua aset di layar pertama atau membuat tombol kosong.

### 4.16 Production Readiness — kesiapan rilis berdasarkan bukti

Ini merupakan tujuan integratif seluruh standar, bukan sekadar atribut tambahan. Produk memenuhi kontrak PRD, fungsi bisnisnya benar, risiko yang diwajibkan sudah diperiksa, source dapat dibangun, konfigurasi terdokumentasi, dan operasional siap dalam lingkup yang ditentukan.

Bukti: release candidate yang teridentifikasi, matriks acceptance gates, daftar defect, hasil build, bukti pengujian yang dapat direproduksi, dokumentasi operasi, hak penggunaan aset, dan persetujuan release. Audit live hanya dilakukan setelah ada akses dan izin.

**Ringkas:** kode yang mudah dipahami membantu perubahan; arsitektur membatasi efek perubahan; pengujian membuktikan perilaku; keamanan melindungi pengguna; operasi menjaga layanan tetap berjalan. Semua mengarah kepada produk yang bernilai, bukan hanya kode yang terlihat profesional.

---

## 5. Prinsip desain arsitektur: SOLID, kesederhanaan, dan keputusan yang tepat

Istilah *solid architecture* dalam arti arsitektur kokoh tidak sama dengan singkatan SOLID. SOLID adalah lima prinsip desain, terutama dalam konteks pemrograman berorientasi objek.

| Prinsip | Penjelasan untuk pemula | Contoh penerapan |
|---|---|---|
| S — Single Responsibility | Satu komponen memiliki fokus tanggung jawab dan alasan utama perubahan yang jelas | Penghitungan entitlement tidak dicampur dengan format email |
| O — Open/Closed | Desain dapat diperluas melalui titik perubahan yang terencana tanpa mengubah bagian stabil secara berlebihan | Menambah format ekspor melalui implementasi exporter yang sesuai |
| L — Liskov Substitution | Implementasi pengganti tetap memenuhi kontrak perilaku yang diharapkan | Penyedia storage berbeda tetap menghormati kontrak read/write dan error |
| I — Interface Segregation | Konsumen tidak dipaksa bergantung pada operasi yang tidak digunakan | Layanan pembaca katalog tidak memerlukan izin menulis pertanyaan |
| D — Dependency Inversion | Kebijakan tingkat tinggi tidak terlalu bergantung pada rincian teknis yang mudah berubah | Use case pembayaran bergantung pada kontrak gateway, bukan logika provider di seluruh aplikasi |

Jangan memaksa semua prinsip menjadi kelas/interface tambahan tanpa kebutuhan. Dalam website statis, sebuah fungsi JavaScript sederhana dapat lebih baik daripada sistem kelas yang rumit.

Prinsip pelengkap:

- **KISS (Keep It Simple):** pilih solusi paling sederhana yang memenuhi kebutuhan.
- **DRY (Don't Repeat Yourself):** hindari menggandakan pengetahuan atau aturan bisnis yang harus berubah bersama. Tidak semua kode serupa perlu segera digabung.
- **YAGNI (You Aren't Gonna Need It):** jangan membangun fitur hipotetis yang belum dibutuhkan.
- **Separation of Concerns:** pisahkan UI, aturan bisnis, data dan integrasi sesuai kebutuhan.
- **Least Privilege:** berikan hak akses paling sedikit yang diperlukan.
- **Defense in Depth:** jangan mengandalkan satu lapisan perlindungan saja.

### 5.1 Pilih arsitektur berdasarkan masalah, bukan gengsi

| Kebutuhan | Pilihan awal yang mungkin cocok | Tanda harus mempertimbangkan perluasan |
|---|---|---|
| Website materi edukasi yang tidak menyimpan akun | Static site / static generation | Perlu autentikasi, progres lintas perangkat, atau data privat |
| SaaS kecil dengan database, user dan admin | Modular monolith menggunakan framework yang sesuai | Beban modul tertentu, kebutuhan isolasi, atau tim terpisah yang terbukti |
| Pekerjaan impor besar / rendering panjang | Antrean pekerjaan bila diperlukan | Timeout, retry, isolasi, atau kebutuhan worker terukur |
| Aset multimedia besar | Penyimpanan objek + pengiriman/cache yang sesuai | Traffic, ukuran, biaya transfer, hak akses |
| Sistem dengan banyak layanan yang benar-benar independen | Pertimbangkan pembagian layanan setelah analisis | Kontrak, observability, biaya dan kemampuan operasi memadai |

Tidak ada satu arsitektur terbaik untuk semua produk. Dokumentasikan mengapa pilihan dibuat, apa alternatifnya, dan kapan keputusan tersebut perlu ditinjau.

### 5.2 Contoh aturan kualitas yang tidak boleh tercampur

Misalnya, katalog publik boleh menampilkan judul dan jumlah soal Premium, tetapi hak melihat isi soal bergantung pada entitlement. Memisahkan dua aturan ini mencegah perbaikan UI berubah menjadi kebocoran data.

```text
canViewMetadata(user, bank)  -> boleh melihat katalog?
canPractice(user, bank)      -> boleh menerima isi soal?
canManage(user, bank)        -> boleh mengelola bank?
```

Pseudocode ini mengilustrasikan kontrak kebijakan, bukan kode yang harus ditempel langsung ke repository tertentu. Implementasi harus mengikuti aturan produk yang sebenarnya.

### 5.3 Technical debt dan refactoring

Technical debt adalah konsekuensi pekerjaan teknis yang ditunda atau desain yang membuat perubahan selanjutnya lebih mahal. Tidak semua keputusan sementara buruk, tetapi utang teknis harus dikenal, dikelola, dan tidak disembunyikan. Jangan melakukan refactor seluruh proyek ketika pengguna hanya meminta satu perbaikan katalog.

Refactor mengubah struktur internal sambil menjaga perilaku yang telah disepakati. Buat baseline tes, lakukan perubahan terukur, dan uji ulang. Jika perubahan perilaku dibutuhkan, catat sebagai perubahan requirement, bukan refactor murni.

---

## 6. Menjadikan produk mudah digunakan dan sulit disalahgunakan

### 6.1 UI, UX, dan aksesibilitas

UI (user interface) adalah tampilan serta kontrol yang berinteraksi dengan pengguna. UX (user experience) adalah keseluruhan pengalaman menyelesaikan tujuan. Aksesibilitas membantu pengguna dengan kebutuhan dan cara interaksi yang berbeda menggunakan produk.

Desain yang elegan tidak harus ramai. Standar *lazy interaction* memprioritaskan tujuan pengguna, hierarki jelas, tindakan utama mudah ditemukan, dan fitur lanjutan muncul saat dibutuhkan.

Contoh desain katalog pembelajaran:

| Kondisi | Perilaku yang harus dirancang |
|---|---|
| Katalog normal | Total, koleksi, pencarian, filter dan pagination tersedia |
| Sedang memuat | Indikator atau skeleton yang tidak menyesatkan |
| Hasil kosong | Penjelasan dan tindakan untuk mereset filter |
| Tidak punya izin | Label akses dan langkah berikutnya yang jelas; tidak membocorkan isi |
| Jaringan gagal | Pesan, retry yang aman, data yang sudah dimiliki tidak rusak |
| Penggunaan HP | Kontrol mudah disentuh, tabel tidak mengakibatkan scroll halaman yang tidak wajar |
| Keyboard/screen reader | Fokus dapat terlihat, label kontrol jelas, urutan navigasi masuk akal |

Sebuah screenshot hanya menunjukkan satu keadaan. Uji interaksi nyata. Untuk aksesibilitas, WCAG 2.2 dapat menjadi referensi target yang sesuai; pengujian otomatis harus dilengkapi pemeriksaan manual yang relevan. Jangan mengklaim kepatuhan penuh hanya karena satu scanner memberikan nilai tinggi.

### 6.2 Data, privasi, dan hak akses

Buat daftar data: apa yang publik, privat, sensitif, dan rahasia konfigurasi. Tentukan siapa yang boleh membaca, mengubah, menghapus, mengimpor, mengekspor, dan memulihkan data tersebut.

Untuk SaaS multitenant (banyak organisasi dalam satu sistem), uji isolasi antar tenant. Uji akses melalui endpoint langsung, bukan hanya UI. Sembunyinya tombol bukan kontrol keamanan. Gunakan data dummy/sintetis dalam lingkungan pengujian; jangan menyalin database pengguna nyata tanpa dasar dan izin yang tepat.

### 6.3 Mempertahankan data ketika jaringan terganggu

Misalnya pengguna menekan tombol simpan. Jika jaringan terputus, aplikasi harus membedakan "tersimpan di server", "masih lokal/menunggu sinkronisasi", dan "gagal disimpan". Jangan menampilkan sukses palsu.

Jika operasi pembayaran atau impor dapat diulang, cegah duplikasi dengan transaksi, kunci idempotensi atau mekanisme yang sesuai. Retry harus terbatas dan tidak menggandakan efek bisnis. Uji konflik, timeout, request ulang, dan pemulihan.

### 6.4 Website berbasis AI juga membutuhkan standar khusus

Jika aplikasi menggunakan AI secara internal (bukan sekadar dibangun dengan AI), tambahkan pengujian yang sesuai: ketepatan keluaran berdasarkan rubrik, validasi schema, kutipan yang dapat ditelusuri bila diperlukan, pembatasan penggunaan, biaya, penanganan provider gagal, privasi konteks, prompt injection, dan izin tool.

Data yang berasal dari dokumen atau halaman pihak lain harus diperlakukan sebagai data, bukan otomatis sebagai instruksi yang berwenang. Jangan biarkan input yang tak tepercaya memerintahkan agen mengirim rahasia atau melakukan tindakan tanpa izin. Uji dengan skenario sintetis pada lingkungan yang diizinkan.

Masukkan pengujian tersebut ke gerbang yang relevan (misalnya G24, G28, G35, G36, G38, G40, G42); tidak perlu mengubah jumlah 50 hanya karena ada test case tambahan.

---

## 7. Kesiapan operasional, kapasitas dan biaya

### 7.1 Apa beda pengguna, request, dan beban?

- Akun terdaftar: jumlah seluruh akun.
- Pengguna aktif harian: pengguna berbeda yang aktif dalam satu hari.
- Concurrent users: pengguna yang aktif pada waktu bersamaan.
- Requests per second (RPS): jumlah request per detik.
- Latency p95: persentil ke-95 waktu respons; sekitar 95% sampel selesai pada atau di bawah nilai tersebut.
- Error rate: proporsi request gagal menurut definisi yang ditetapkan.

Contoh target latihan, **bukan klaim kapasitas produk nyata**: 50 pengguna bersamaan, data sintetis yang mewakili 27.040 soal, beban stabil 10 menit, p95 request katalog di bawah 800 ms, error rate di bawah 1%, dan tidak ada kegagalan integritas data. Target harus disepakati berdasarkan risiko, perangkat, jaringan, dan kapasitas yang diizinkan. Simulasi lokal tidak otomatis mewakili Laravel Cloud.

### 7.2 Kinerja dan biaya harus diuji bersama

Website dapat dipercepat dengan meningkatkan server, tetapi peningkatan biaya belum tentu sesuai model bisnis. Caching dapat membantu, tetapi cache data privat yang salah bisa membocorkan informasi.

Contoh hitungan ilustratif: jika hosting dan layanan tetap Rp300.000/bulan dan biaya variabel Rp3.000 per pelanggan aktif, maka pada 100 pelanggan biaya tersebut berjumlah Rp600.000/bulan. Belum termasuk gaji, biaya pemasaran, pajak atau biaya lain. Ini bukan tarif hosting nyata.

Ukur biaya per penggunaan, kuota, batas sumber daya, dan skala yang realistis. Jangan memesan server atau API berbayar tanpa persetujuan pemilik.

### 7.3 Backup, restore, observability, rollback

Backup adalah salinan yang dapat dipakai saat data hilang atau rusak. Restore adalah proses mengembalikan data. Backup yang belum pernah diuji restore belum menjadi bukti pemulihan berhasil.

- RPO (*recovery point objective*): berapa banyak data maksimum yang dapat diterima hilang, diukur dalam waktu.
- RTO (*recovery time objective*): target durasi pemulihan layanan.
- Observability: kemampuan memahami kondisi sistem dari log, metrik, dan jejak aktivitas yang relevan.
- Rollback: kembali ke versi atau keadaan yang aman ketika release gagal.

Tentukan kebutuhan backup dan restore sesuai data yang disimpan. Untuk website statis, source dan hasil build yang dapat dibangun kembali mungkin cukup; untuk SaaS, database, penyimpanan, konfigurasi dan migrasi perlu strategi lebih lengkap. Jangan memasukkan password, token atau isi data sensitif ke log.

Rollback aplikasi tidak otomatis mengembalikan database jika migrasi telah menghapus kolom atau mengubah data. Rencanakan migrasi kompatibel, backup yang telah diverifikasi, dan langkah pemulihan sebelum deployment.

### 7.4 Local, staging, production

| Lingkungan | Kegunaan |
|---|---|
| Local | Mengembangkan dan menjalankan tes terisolasi |
| Staging / preview | Meniru konfigurasi target sedekat mungkin tanpa memakai data atau layanan live yang tidak diizinkan |
| Production | Sistem aktual yang melayani pengguna nyata |

Staging rasa production berarti konfigurasi dan perilaku yang relevan menyerupai production, bukan menggunakan rahasia atau database production tanpa izin. Hasil tes harus selalu menyatakan lingkungan, versi, dan keterbatasan.


## 8. Kanon Mursofi — Delapan Langkah Vibe Coding

Delapan langkah berikut merupakan alur utama kelas. Urutan ini tidak diganti oleh metode lain. Di setiap langkah, tujuan profesionalnya adalah memperkecil kesalahan sebelum berkembang menjadi kerusakan yang mahal.

### Langkah 1 — Brainstorming di ChatGPT Chat

**Tujuan:** memahami masalah, pengguna, pilihan solusi, risiko dan standar yang ingin dicapai.

Manusia menjelaskan masalah dan mendiskusikan alternatif bersama ChatGPT. Bahas kebutuhan inti, benchmark visual dan operasional, alur utama, fitur yang tidak diperlukan, batas biaya, data, perangkat, keamanan dan target release. Jika produk merupakan revisi, identifikasi source utama dan fitur yang sudah berjalan.

Jangan memperlakukan setiap usulan AI sebagai keputusan. Bedakan apa yang sudah diketahui, diasumsikan, disetujui, dan belum diputuskan. Benchmark bukan perintah menyalin semua desain atau kode; periksa hak penggunaan dan kesesuaian kebutuhan.

**Hasil:** daftar ide dan alternatif; belum ada aplikasi.

**Prompt latihan:**

```text
Saya ingin membuat website [IDE].
Bantu saya brainstorming sebagai product owner pemula.
Jelaskan masalah pengguna, solusi, fitur inti, benchmark, UI/UX,
data, keamanan, biaya operasional, risiko, dan cara menguji hasil.
Pisahkan ide tambahan dari keputusan resmi saya.
Jangan mulai membuat kode.
```

### Langkah 2 — Pilih ide dan buat brainstorming.md sendiri

**Tujuan:** memastikan manusia benar-benar memiliki keputusan produk.

Buka Notepad atau editor Markdown. Salin ide yang dipilih, hilangkan ide yang tidak sesuai, dan simpan sebagai `brainstorming.md` (bukan `.md.txt`). File ini ditulis atau disusun sendiri oleh murid berdasarkan diskusi; AI tidak mengambil alih keputusan.

Isi minimum: masalah, pengguna, hasil yang diinginkan, fitur wajib, benchmark, larangan, prioritas dan hal yang belum diputuskan. Jika revisi, tulis fungsi yang wajib tetap berjalan dan perubahan sekecil apa yang diperlukan.

**Hasil:** `brainstorming.md` tersimpan di komputer atau tempat penyimpanan yang dikelola pengguna.

Contoh isi:

```markdown
# BRAINSTORMING — KATALOG BELAJAR MATEMATIKA
## Tujuan
Pengunjung dapat melihat semua bank soal yang diterbitkan.
## Fitur wajib
Pencarian, filter koleksi, metadata jumlah soal.
## Perlindungan
Pengunjung hanya boleh melihat isi soal sesuai hak akses yang berlaku.
## Benchmark
Tampilan dan alur katalog versi aplikasi saat ini.
## Di luar lingkup
Tidak mengubah pembayaran, login, data soal, atau progres.
## Belum diputuskan
Target beban yang akan diuji di staging.
```

### Langkah 3 — Unggah brainstorming.md, buat PRD.md, lalu unduh

**Tujuan:** mengubah ide yang sudah dipilih menjadi kontrak kebutuhan yang dapat diuji.

PRD (*Product Requirements Document*) menentukan produk apa yang dibuat, siapa pengguna, fitur yang wajib tersedia, alur normal dan alternatif, kualitas, batasan dan bukti penerimaan. PRD adalah kanon yang disetujui manusia, bukan sekadar saran AI.

Gunakan identitas kebutuhan, misalnya R-001, R-002. Untuk setiap kebutuhan, nyatakan kondisi awal, tindakan pengguna, hasil yang harus terjadi, dan cara membuktikan hasil. Pisahkan kebutuhan fungsional (apa yang dilakukan) dari nonfungsional (kualitas, kinerja, keamanan dan sejenisnya).

Contoh kebutuhan yang buruk: "Buat katalog profesional dan jangan ada bug."

Contoh yang dapat diuji: "R-001: guest dapat melihat judul, koleksi dan jumlah seluruh bank yang berstatus published dan diizinkan tampil secara publik. Jumlah total berasal dari sumber data yang berwenang. Tes guest memeriksa total, pencarian dan pagination, serta memastikan akses isi bank Premium tetap ditolak sesuai aturan."

Untuk perubahan requirement, minta keputusan resmi pemilik proyek. Jangan mengubah arti target hanya karena sulit dikerjakan.

**Hasil:** `PRD.md` diunduh dan disetujui pemilik. Belum ada kode aplikasi.

### Langkah 4 — Unggah PRD.md, buat ZIP pengarahan + prompt eksekusi terpisah

**Tujuan:** menyediakan konteks lengkap bagi AI Agent, dengan kontrak kerja yang tidak bergantung pada ingatan percakapan.

ZIP pengarahan dapat berisi PRD, file sumber dan/atau referensi yang tepat, aturan keamanan, benchmark, identitas sumber, desain sistem, kontrak data, rencana implementasi, matriks tes, acceptance gates, dan batas izin. Jika repo terlalu besar, gunakan sumber asli terpisah yang diidentifikasi secara tepat (misalnya nama, commit, dan SHA-256). Jangan memasukkan secret.

Prompt eksekusi merupakan perintah pembuka yang mengarahkan agen membaca seluruh paket dan melaksanakan pekerjaan. Prompt tidak menggantikan dokumen di dalam ZIP.

**Hasil:** `PAKET_PENGARAHAN.zip` dan `PROMPT_EKSEKUSI.txt`, keduanya terpisah dan benar-benar tersimpan.

### Langkah 5 — Kirim ZIP pengarahan + prompt ke AI Agent Work

**Tujuan:** mengubah kontrak menjadi implementasi nyata.

Pilih Work, Codex, Claude, atau agen lain sesuai kemampuan, akses, dan izin. Pada tahap ini agen memeriksa input, melakukan build baseline jika memungkinkan, mengimplementasikan fitur, menjalankan tes, mencatat defect, dan mengulang perbaikan.

Kanon kelas menuntut *lazy interaction/lazy loaded, but full production* jika sesuai. Fitur yang berat dapat dimuat ketika dibutuhkan, tetapi fungsi tidak boleh dihilangkan. Jangan melakukan deployment production, mengeluarkan biaya, menghapus data, atau membuat perubahan eksternal tanpa persetujuan.

Jika alat untuk pengujian tertentu tidak tersedia, catat penghalang yang nyata. Kerjakan bagian lain secara maksimal. Jangan menyatakan sebuah tes lulus hanya karena implementasi terlihat benar.

**Hasil:** pekerjaan implementasi dan bukti yang terus berkembang; belum otomatis selesai.

### Langkah 6 — Konsultasi respons Work kepada ChatGPT: "SAYA HARUS BALAS APA?"

**Tujuan:** membantu manusia memahami keputusan teknis tanpa kehilangan kendali.

Salin respons Work secara lengkap setelah menyamarkan secret dan data pribadi yang tidak diperlukan. Minta ChatGPT menjelaskan maksud laporan, risiko, pilihan, kesesuaian dengan PRD, dan membuat satu balasan siap dikirim. Bila agen meminta izin membuka production, biaya API, perubahan role, migrasi data, atau penghapusan file, jangan mengizinkan secara otomatis.

Contoh: agen mengatakan "Saya tidak dapat menjalankan integrasi pembayaran karena sandbox credentials tidak tersedia." Status yang tepat untuk tes integrasi tersebut ialah BLOCKED, bukan PASS. Agen boleh menguji logika bisnis menggunakan mock dengan label yang jelas, tetapi mock tidak menggantikan uji integrasi pembayaran yang diwajibkan.

**Hasil:** manusia memahami pilihan dan mengirim balasan yang sesuai. Langkah ini dapat berulang selama eksekusi.

### Langkah 7 — Unduh HASIL.ZIP dari AI Agent

**Tujuan:** menerima produk nyata, bukan sekadar laporan atau janji.

Periksa bahwa file ZIP berisi source code, build jika diperlukan, petunjuk instalasi, versi, konfigurasi contoh tanpa secret, laporan tes dan bukti yang dapat diperiksa. Untuk website statis, folder distribusi atau HTML yang dibutuhkan harus tersedia. Untuk aplikasi backend, source, dependensi/lockfile yang relevan, migrasi dan petunjuk environment harus tersedia.

ZIP harus dapat dibuka dan disimpan dengan nama versi. Periksa integritasnya; manifest SHA-256 membantu mengetahui apakah byte file sama dengan yang dicatat, tetapi tidak membuktikan isi bebas bug. Jangan mengganti versi yang terakhir diketahui baik sebelum versi baru diterima.

**Hasil:** `HASIL_V1.zip`, atau versi terbaru yang sesuai, telah diunduh. Ini adalah kandidat rilis, belum otomatis GO.

### Langkah 8 — Unggah HASIL.ZIP + PRD.md, audit: "SUDAH PRODUCTION READY?"

**Tujuan:** memastikan kesiapan berdasarkan bukti, bukan klaim agen.

Auditor memeriksa kecocokan source dan versi, integritas arsip, kebutuhan, UI/UX, keamanan, kinerja, data, operasional, dan tes yang dapat dijalankan. Ulangi tes yang paling penting secara independen. Klasifikasikan hasil per gate dan per requirement.

Keputusan **GO** berarti seluruh syarat wajib untuk tahap release yang ditentukan terbukti lulus. **HOLD** berarti ada syarat wajib yang gagal, terblokir, belum diuji atau belum terverifikasi.

Jika HOLD, gunakan source terbaru sebagai dasar. Buat paket perbaikan yang spesifik, pertahankan seluruh PASS, uji regresi, terima `HASIL_V2.zip` dan audit kembali. Tidak perlu mulai brainstorming dari nol apabila PRD masih benar. Jika PRD yang salah atau kebutuhan berubah, pemilik mengesahkan PRD baru terlebih dahulu.

**Hasil:** keputusan penerimaan dengan bukti dan batas lingkup.

### Dua loop yang berbeda

```text
LOOP KOMUNIKASI (di dalam langkah 5–6)
Work -> respons -> konsultasi ChatGPT -> keputusan manusia -> Work

LOOP PERBAIKAN (setelah langkah 8)
HASIL_V1.zip -> audit -> HOLD -> paket perbaikan + prompt
    -> Work -> HASIL_V2.zip -> audit ulang
    -> GO jika gerbang wajib lulus, atau HOLD lagi dengan alasan
```

Dalam setiap loop, simpan bukti, versi, dan perubahan. Tujuannya bukan mengulang tanpa batas secara membabi buta. Jika masalah benar-benar terblokir, pisahkan pekerjaan yang dapat dilanjutkan dan catat kebutuhan yang belum tersedia. Keputusan investasi, perubahan lingkup, atau penundaan tetap milik manusia.

---

## 9. Bagaimana delapan langkah menghasilkan enam belas standar

Delapan langkah merupakan **proses pengarahan**. Enam belas standar merupakan **sasaran mutu**. Lima puluh gerbang merupakan **mekanisme pembuktian**. Ketiganya berbeda dan saling terkait.

| Langkah | Sasaran mutu yang mulai dikendalikan | Keluaran atau bukti utama |
|---|---|---|
| 1 — Brainstorming | Kesesuaian kebutuhan, UX, pilihan arsitektur, biaya | Ide, alternatif, benchmark, risiko |
| 2 — File ide buatan manusia | Kendali lingkup, perlindungan fitur lama | `brainstorming.md` |
| 3 — PRD | Seluruh standar yang berlaku, termasuk target nonfungsional dan testability | Requirement ID, acceptance criteria, target lingkungan |
| 4 — Paket pengarahan | Architecture, modularity, security, reproducibility, kontrak QA | ZIP pengarahan, prompt terpisah, gate register awal |
| 5 — Work | Implementasi, clean code, performa, reliability, semua fungsi | Source, build, log dan hasil tes |
| 6 — Konsultasi | Kendali risiko, izin, biaya, koreksi lingkup | Catatan keputusan dan respons |
| 7 — ZIP hasil | Maintainability, integritas, reproduktibilitas | Kandidat rilis dengan manifest dan petunjuk |
| 8 — Audit | Zero known bugs/regressions, production readiness | Bukti per gate, daftar defect, GO/HOLD |

Contoh: jika sejak langkah 3 PRD menyatakan guest boleh melihat metadata Premium tetapi tidak boleh membuka isi soal, maka langkah 4 harus memasukkan tes positif katalog dan tes negatif akses isi. Langkah 5 mengimplementasikan dan menguji. Langkah 8 memverifikasi keduanya. Tanpa tes negatif, hasil katalog yang tampak sempurna bisa menyembunyikan kebocoran.

**Prinsip traceability:** setiap requirement wajib mempunyai minimal satu test case yang relevan; satu requirement dapat membutuhkan beberapa gate. Satu gate dapat memuat banyak test case. Gerbang bukan sekadar jumlah tes.

---

## 10. 50 Production Readiness Gates

Daftar ini mempertahankan nama dan urutan 50 gerbang yang ditetapkan dalam materi pemilik Jago Prompt. Metode di bawah merupakan penjabaran praktis untuk pemula dan agen. Gunakan kriteria yang lebih ketat jika proyek memiliki risiko, kontrak, atau kebutuhan khusus.

Untuk semua gerbang, PASS hanya sah jika cakupan yang disepakati telah diuji atau diaudit dengan metode yang sesuai dan bukti cukup. Kolom bukti minimum adalah contoh jenis artefak, bukan jaminan bahwa satu screenshot atau satu test case sudah memadai. Tetapkan detail, lingkungan, data dan ambang sebelum pengujian.

### A. Requirements, source, dan mutu engineering (G01–G05)

| Gate | Nama | Apa yang diuji dan syarat lulus | Bukti minimum |
|---|---|---|---|
| G01 | Requirements Compliance Testing | Setiap kebutuhan kanon ada dan berfungsi sesuai acceptance criteria; tidak ada pengurangan fitur diam-diam; batas lingkup dihormati. | Matriks requirement → fitur → test case → hasil; daftar perubahan yang disetujui. |
| G02 | Source Code Audit | Seluruh source dan aset dalam lingkup diinventarisasi; jalur penting dibaca; tidak ada kode atau data berbahaya yang tak terjelaskan; identitas sumber cocok. | Inventaris file, hash, diff, catatan review dan temuan. Bedakan inspeksi programatik dari review semantik manual. |
| G03 | Architecture Audit | Batas modul, alur data, kontrak, dependency dan lokasi aturan bisnis jelas; risiko arsitektur dinilai; tidak overengineering. | Diagram, keputusan arsitektur, review dependensi dan uji batas modul. |
| G04 | Code Quality Testing | Lint/format, tipe/sintaks sesuai stack, review naming, dead code, duplikasi aturan, complexity yang relevan; tidak ada temuan wajib yang terbuka. | Output lint/static analysis dan review diff; catatan pengecualian yang benar-benar dibenarkan. |
| G05 | Dependency Audit | Dependensi berasal dari sumber sah; versi/lockfile konsisten; lisensi, kerentanan dan risiko supply chain ditinjau; tidak ada risiko yang melanggar kebijakan rilis. | Daftar dependensi/SBOM bila diperlukan, hasil vulnerability scan, lisensi, tanggal dan versi database pemindaian. |

### B. Pengujian fungsi dan alur bisnis (G06–G14)

| Gate | Nama | Apa yang diuji dan syarat lulus | Bukti minimum |
|---|---|---|---|
| G06 | Functional Testing | Setiap fitur wajib menghasilkan perilaku benar pada input valid, invalid dan kondisi relevan. Tombol tidak kosong atau sekadar menampilkan sukses palsu. | Test case per fitur, expected vs actual, bukti hasil. |
| G07 | Unit Testing | Fungsi atau unit logika penting diuji secara terisolasi, termasuk nilai batas, kasus kosong, kesalahan dan aturan bisnis. | Test suite, assertion, log tes aktual dan coverage bila berguna. |
| G08 | Integration Testing | Komponen bekerja sama melalui kontrak nyata: database, storage, provider, email atau API. Mock diberi label; tes yang perlu koneksi nyata tetap dilaksanakan pada lingkungan sah. | Hasil tes integrasi, konfigurasi sandbox, fixture, log yang disamarkan. |
| G09 | System Testing | Aplikasi lengkap bekerja sebagai satu sistem dengan konfigurasi, data dan komponen yang relevan. | Log test suite tingkat sistem dan identitas build/environment. |
| G10 | End-to-End (E2E) Testing | Perjalanan pengguna nyata dari awal hingga akhir: misalnya register → login → katalog → jawab soal → simpan progres → kembali. Periksa akibat di server/data, bukan UI saja. | Skrip browser, trace/video bila tersedia, assertion dan hasil data yang disamarkan. |
| G11 | Regression Testing | Fitur yang sudah benar tidak rusak setelah perubahan. Bandingkan baseline, jalankan ulang tes terdampak dan tes kritis. | Baseline dan versi baru, diff, regression report. |
| G12 | Smoke Testing | Build dapat dijalankan, halaman utama terbuka, health check dan fungsi utama dapat diakses. Uji cepat sebelum tes panjang atau setelah deployment. | Log startup dan hasil smoke pada versi yang tepat. |
| G13 | Sanity Testing | Perubahan kecil berfungsi secara masuk akal dan jalur langsung yang berkaitan tidak rusak; cakupan lebih terfokus daripada regresi penuh. | Test case target, hasil sebelum/sesudah. |
| G14 | User Acceptance Testing (UAT) | Pengguna yang dituju atau perwakilan yang berwenang dapat menyelesaikan tugas yang disepakati dan menerima hasil. Tes agen bukan otomatis UAT manusia. | Skenario UAT, feedback, keputusan dan persetujuan pemilik/perwakilan. |

### C. UI, UX, aksesibilitas dan navigasi (G15–G23)

| Gate | Nama | Apa yang diuji dan syarat lulus | Bukti minimum |
|---|---|---|---|
| G15 | UI Testing | Komponen, label, tombol, input, fokus, dialog dan state bekerja sesuai desain serta fungsi. | Assertion DOM, screenshot keadaan normal/error/loading, laporan interaksi. |
| G16 | UX Testing | Pengguna dapat mencapai tujuan dengan langkah yang masuk akal; tindakan utama jelas; pesan dan pilihan tidak menyesatkan; tidak ada hambatan kritis. | Task-based test, jumlah langkah/waktu bila ditetapkan, observasi dan perbaikan. |
| G17 | Responsive Design Testing | Layout beradaptasi pada ukuran viewport dan orientasi yang disepakati; konten tidak terpotong atau overflow yang tidak disengaja. | Screenshot dan interaksi pada ukuran representatif, misalnya 360, 768, 1440 px jika sesuai. |
| G18 | Cross-Browser Testing | Fungsi inti dan tampilan berjalan pada kombinasi browser/versi target. Jangan menyatakan Safari lulus bila hanya Chromium yang diuji. | Matriks browser, versi, platform, test result. |
| G19 | Cross-Device Testing | Perilaku di perangkat target, termasuk keyboard, layar, input, memori dan karakter perangkat. Emulasi bukan bukti perangkat fisik. | Daftar perangkat nyata/emulasi dengan label, hasil dan keterbatasan. |
| G20 | Touch Interaction Testing | Tap, scroll, swipe jika ada, input layar sentuh, kontrol dan dialog berfungsi tanpa bergantung pada hover. | Uji touch/gesture pada perangkat atau emulasi yang dinyatakan, bukti interaksi. |
| G21 | Accessibility Testing | Target aksesibilitas yang ditentukan diperiksa: keyboard, label, focus, kontras, struktur semantik, alt text, screen reader dan aspek WCAG yang relevan. | Hasil scanner + pengujian manual, matriks kriteria; catatan keterbatasan. |
| G22 | Visual Regression Testing | Perubahan tampilan yang tidak dikehendaki terdeteksi pada kondisi yang setara; perbedaan yang disengaja disetujui. | Baseline screenshot, diff visual, konfigurasi viewport/theme/font dan persetujuan perubahan. |
| G23 | Navigation and Broken Link Testing | Rute, link internal, anchor, navigasi kembali, deep link, redirect dan aset penting tidak rusak; link eksternal diperiksa bila wajib. | Crawl/link report dan tes browser; daftar eksternal terblokir jika ada. |

### D. Konten, data, API dan persistensi (G24–G31)

| Gate | Nama | Apa yang diuji dan syarat lulus | Bukti minimum |
|---|---|---|---|
| G24 | Content Integrity Testing | Konten lengkap, benar sesuai sumber, lisensi dan bahasa; tidak ada placeholder, klaim palsu atau kehilangan materi. Untuk soal, uji kunci dan pembahasan dengan metode yang sesuai; hitung saja tidak membuktikan benar. | Inventaris, source lineage, validasi bahasa, review isi/rubrik dan laporan data. |
| G25 | Data Integrity Testing | Jumlah, ID, relasi, keunikan, referensi, aturan konsistensi dan rekonsiliasi data sesuai sumber; tidak ada kehilangan atau korupsi. | Laporan count/hash, pemeriksaan referential integrity dan selisih. |
| G26 | Schema Validation Testing | Struktur file, request, response dan record sesuai tipe, field wajib, range serta versi schema; input invalid ditolak aman. | Schema dan validasi contoh positif/negatif, log. |
| G27 | Database Testing | Query, constraint, transaction, index, migrasi dan konsistensi data bekerja pada database yang sesuai; pengujian tidak merusak data live. | Tes database terisolasi, migrasi, query plan bila relevan, assertion. |
| G28 | API Testing | Endpoint mematuhi kontrak, status/error, pagination, batas akses, validasi, rate limit jika perlu, dan operasi bisnis benar. | Test collection/skrip, request-response yang disamarkan, kasus positif dan negatif. |
| G29 | State Management Testing | State UI/server konsisten pada perpindahan halaman, perubahan filter, logout/login, tindakan berulang, konflik dan sinkronisasi. | Test state transition, assertion UI dan server bila relevan. |
| G30 | Data Persistence Testing | Data yang dijanjikan tersimpan dapat dibaca kembali setelah reload, login ulang, restart atau perangkat lain sesuai PRD. | Tes write/read, reload/restart, perbandingan data. |
| G31 | Import/Export Round-Trip Testing | Impor → ekspor → impor ulang mempertahankan informasi yang wajib dipertahankan; format rusak ditangani aman; tidak ada duplikasi tak diinginkan. | Fixture awal/akhir, diff semantik, schema check dan hasil tes gagal. |

### E. Autentikasi, keamanan, privasi dan bisnis (G32–G37)

| Gate | Nama | Apa yang diuji dan syarat lulus | Bukti minimum |
|---|---|---|---|
| G32 | Authentication Testing | Login/register/logout/reset sesuai PRD, kredensial benar/salah ditangani aman, akun tidak dapat diambil alih melalui alur yang diuji. | Tes autentikasi positif/negatif pada akun uji dan konfigurasi aman. |
| G33 | Authorization and Permission Testing | Setiap role dan resource hanya menerima akses yang diizinkan; request langsung, perubahan ID, privilege escalation dan isolasi tenant diperiksa bila relevan. | Matriks role × operasi × resource, uji penolakan server-side dan bukti tidak ada data bocor dalam respons. |
| G34 | Session Management Testing | Session/cookie/token memiliki perilaku expiry, logout, rotasi dan invalidasi yang sesuai; pengaturan cookie dan CSRF sesuai desain. | Tes lifecycle session, konfigurasi yang disamarkan, hasil akses setelah logout. |
| G35 | Security and Vulnerability Testing | Kontrol keamanan aplikasi dan deployment yang relevan diuji; secret scan, injection, XSS, CSRF, SSRF, akses file dan penyalahgunaan input dipilih sesuai threat model. Hanya uji target yang diizinkan. | Threat model, hasil scan dan tes manual, pemetaan kontrol OWASP ASVS bila dipilih, remediasi. |
| G36 | Privacy and Data Protection Testing | Data minimum yang diperlukan dikumpulkan; data privat, log, export, backup dan penghapusan/retensi ditangani sesuai kebutuhan serta aturan yang berlaku. | Data map, uji izin dan minimisasi, redaksi log, kebijakan dan bukti kontrol relevan. |
| G37 | Payment and Entitlement Testing | Harga/paket, status pembayaran, expiry, pembatalan, approval, webhook dan idempotency sesuai alur bisnis yang benar-benar digunakan. Uji sandbox dan skenario gagal; jangan membebankan uang tanpa izin. | Matriks transaksi/entitlement, fixture, tes sandbox, bukti perubahan akses dan tidak ada double charge. |

### F. Kegagalan, performa, skala, sumber daya dan pemulihan (G38–G43)

| Gate | Nama | Apa yang diuji dan syarat lulus | Bukti minimum |
|---|---|---|---|
| G38 | Error Handling and Recovery Testing | Kesalahan terduga dan tidak terduga ditangani aman; input tidak hilang tanpa penjelasan; error tidak mengungkap secret; alur pulih sesuai target. | Fault scenarios, pesan UI, log tersamarkan, hasil recovery. |
| G39 | Network Failure Testing | Timeout, offline, latensi tinggi, koneksi putus, retry dan request ganda tidak merusak data atau menciptakan sukses palsu. | Simulasi jaringan, trace, pemeriksaan data setelah reconnect. |
| G40 | Performance Testing | Latency, render, ukuran aset, query dan metrik lain memenuhi ambang yang disepakati pada profil lingkungan/data yang dinyatakan. | Baseline dan hasil benchmark, perangkat/jaringan/build, metrik p95 atau metrik relevan. |
| G41 | Load and Stress Testing | Beban realistis dapat ditangani; saat melewati kapasitas, sistem gagal secara terkendali dan pulih sesuai target. Tidak melakukan stress test live tanpa izin. | Skrip/profil beban, concurrency/RPS/durasi, grafik error dan latency, hasil pemulihan. |
| G42 | Memory and Resource Usage Testing | Penggunaan CPU, RAM, disk, network, worker dan biaya layanan berada dalam batas yang ditetapkan; tidak ada kebocoran resource yang terdeteksi dalam cakupan tes. | Profil resource, durasi, ukuran data, konfigurasi dan perbandingan anggaran. |
| G43 | Backup and Restore Testing | Backup yang diperlukan tersedia, bisa dipulihkan, integritas diperiksa, dan target RPO/RTO yang ditetapkan dibuktikan. Untuk static site, strategi rebuild/recovery dapat berbeda. | Log backup/restore di lingkungan aman, hasil rekonsiliasi, durasi dan versi. |

### G. Publikasi dan penerimaan release (G44–G50)

| Gate | Nama | Apa yang diuji dan syarat lulus | Bukti minimum |
|---|---|---|---|
| G44 | SEO and Metadata Testing | Metadata, title, canonical URL, sitemap/robots, social preview, bahasa dan aturan indexing sesuai tujuan; halaman privat tidak dijadikan publik. | Crawl/metadata report, inspeksi rute publik/privat, hasil validasi. |
| G45 | Clean Installation Testing | Source dapat dipasang dari lingkungan bersih dengan petunjuk dan versi dependensi yang tersedia; tidak bergantung pada file lokal tersembunyi. | Log clean install, versi runtime, lockfile dan perintah reproduksi. |
| G46 | Production Build Testing | Build konfigurasi target berhasil dan menghasilkan distribusi yang benar; tidak ada dev secret/data privat atau aset yang tidak semestinya. | Perintah build, log, manifest output, pemeriksaan secret dan smoke build. |
| G47 | Deployment Compatibility Testing | Konfigurasi target, runtime, entrypoint, variabel, storage, migrasi, worker dan izin kompatibel; strategi rollback terdokumentasi. | Checklist kompatibilitas target, konfigurasi contoh, uji sesuai lingkungan dan runbook. |
| G48 | Preview Environment Testing | Release candidate berjalan pada preview/staging yang disepakati dan alur kritis lolos pada konfigurasi representatif. Jangan mengganti preview dengan screenshot lokal tanpa label. | URL/identitas environment bila diizinkan, build ID, tes integrasi/E2E dan log. |
| G49 | Live Production Verification | Setelah deployment yang disetujui, verifikasi release ID, health, akses, alur kritis yang aman, konfigurasi, observability dan tidak ada kerusakan yang terlihat. Tidak menguji destruktif/berbayar tanpa izin. | Waktu deployment, versi live, smoke/health hasil aktual, catatan batas akses dan rollback. |
| G50 | Final Release Acceptance Audit | Seluruh requirement dan gate wajib untuk tahap release terpenuhi, bukti valid pada versi final, status defect sesuai kontrak, N/A sah, risiko dan persetujuan tercatat. | Matriks final, manifest, evidence index, defect register, keputusan GO/HOLD dengan lingkup. |

**Total: 50 gerbang (G01 sampai G50).** Banyak gerbang saling melengkapi. G06 menguji fungsi, G07 menguji unit logika, G08 hubungan komponen, G09 seluruh sistem, dan G10 perjalanan pengguna. Satu hasil E2E mungkin mendukung beberapa gerbang, tetapi tidak membuktikan seluruh cakupan setiap gerbang secara otomatis.

### 10.1 Gerbang bukan daftar centang formalitas

Gerbang G02 tidak lulus hanya karena file diinventarisasi. Gerbang G21 tidak lulus hanya karena tool aksesibilitas tidak menemukan error. Gerbang G35 tidak lulus hanya karena `npm audit` atau `composer audit` tidak menemukan kerentanan. Gerbang G41 tidak lulus hanya karena website dibuka oleh satu browser. G49 tidak lulus hanya karena ZIP dapat di-deploy.

Pada proyek kecil, sejumlah gerbang bisa menggunakan bukti yang sama dengan cakupan yang memadai. Pada proyek kompleks, sebuah gerbang dapat mempunyai ratusan test case.

### 10.2 Applicability: gerbang yang relevan dan tidak relevan

Tentukan di PRD apa yang berlaku untuk proyek dan tahap release. Jangan menandai N/A karena tes sulit atau karena akses belum ada.

| Jenis proyek | Contoh penyesuaian yang sah |
|---|---|
| Website statis tanpa akun atau pembayaran | G32–G34 dan G37 dapat N/A bila memang tidak ada mekanisme tersebut. Keamanan, privasi, data konten, build dan UX tetap diperiksa. |
| SaaS dengan akun dan Premium | G32–G37 relevan berdasarkan fitur dan alur bisnis. Jika pembayaran manual, uji approval manual dan entitlement; tidak perlu webhook jika memang tidak digunakan. |
| Aplikasi tanpa import/export | G31 dapat N/A jika fitur tersebut bukan bagian dari PRD dan tidak diperlukan untuk release. |
| Pengiriman ZIP tanpa izin deploy | G49 belum dijalankan karena tahap live belum dicapai. Catat sebagai DEFERRED atau NOT TESTED untuk tahap live; jangan mengklaim PASS atau menghapusnya. |
| Website yang membutuhkan server staging | G48 BLOCKED bila lingkungan wajib tidak tersedia; tes lokal tetap boleh dilakukan sebagai bukti tambahan, bukan pengganti yang identik. |

N/A adalah keputusan tentang lingkup, bukan status keberhasilan. Simpan alasan, pihak yang menyetujui, serta ketergantungannya. Saat scope berubah, evaluasi ulang.

---

## 11. Cara membuktikan kualitas: dari requirement sampai evidence

### 11.1 Acceptance criteria harus dapat dijalankan

Contoh format Given–When–Then:

```gherkin
Scenario: Guest melihat katalog Premium tanpa melihat isi soal
  Given bank premium berstatus published dan metadata publik diizinkan
  And pengunjung tidak login
  When pengunjung membuka katalog
  Then judul dan jumlah soal bank tampil
  And konten soal, kunci, dan pembahasan tidak diberikan tanpa izin
```

Pisahkan test case menjadi kondisi yang jelas. Misalnya, tes akses metadata dan tes request langsung ke endpoint isi soal dapat menjadi dua tes berbeda. Tambahkan skenario bank draft, user gratis, user Premium aktif dan expired sesuai kebijakan produk.

### 11.2 Bentuk pengujian yang berbeda

| Metode | Pertanyaan |
|---|---|
| Static analysis | Apakah source memiliki pola kesalahan yang dapat ditemukan tanpa menjalankan aplikasi? |
| Dynamic testing | Apakah perilaku aktual sesuai saat aplikasi dijalankan? |
| Black-box | Apakah input/output dan pengalaman pengguna benar, tanpa melihat implementasi? |
| White-box | Apakah jalur implementasi dan aturan internal benar? |
| Manual exploratory | Apakah kondisi tak terduga, pengalaman dan masalah yang belum tercakup dapat ditemukan? |
| Automated regression | Apakah perilaku yang telah ditentukan tetap benar setiap perubahan? |
| Contract testing | Apakah komponen atau API tetap memenuhi kontrak antar pihak? |
| Independent verification | Apakah pemeriksa lain dapat memperoleh hasil yang sama dari sumber dan prosedur yang sama? |

Tidak perlu memilih salah satu saja. Pengujian yang baik menggunakan metode yang sesuai risiko.

### 11.3 Positive, negative, edge case, dan failure case

Contoh fitur login:

- Positive: kredensial akun uji yang benar berhasil masuk.
- Negative: kredensial salah tidak memberikan akses dan tidak membocorkan informasi yang tidak semestinya.
- Edge case: input kosong atau panjang maksimum sesuai aturan.
- Failure case: database atau jaringan gagal; sistem tidak membuat session palsu.

Contoh bank soal:

- Positive: Premium aktif mengakses bank yang diizinkan.
- Negative: guest mencoba membuka konten Premium via endpoint.
- Edge case: koleksi tanpa bank, query pencarian tanpa hasil, pagination terakhir.
- Failure case: fetch gagal dan kemudian pengguna mencoba kembali tanpa merusak state.

### 11.4 Test oracle: dasar mengetahui bahwa hasil benar

Test oracle adalah dasar untuk menentukan expected result. Sumbernya dapat berupa PRD, aturan bisnis, perhitungan matematis, data referensi yang sah atau kontrak API.

Jika agen membuat tes dengan expected result yang berasal dari output aplikasi itu sendiri, tes berisiko hanya membenarkan kesalahan. Misalnya aplikasi salah menghitung jumlah 200 dari filter akses, lalu test case menuntut 200 tanpa memeriksa kebutuhan total 27.040. Tes bisa lulus tetapi produk gagal memenuhi tujuan.

Gunakan fixture dan perhitungan independen. Perhatikan juga tanggal, tipe data, pembulatan, timezone dan kondisi batas.

### 11.5 Definition of Done (DoD)

Sebuah perubahan belum selesai hanya karena kode sudah dibuat. Untuk proyek kelas, perubahan dianggap selesai apabila:

1. Requirement terkait terpenuhi.
2. Implementasi dan review sesuai scope.
3. Tes relevan dijalankan dengan bukti.
4. Defect yang diketahui untuk target diselesaikan atau dicatat tanpa klaim yang menyesatkan.
5. Regresi tidak ditemukan dalam cakupan yang diuji.
6. Dokumentasi dan konfigurasi yang dibutuhkan diperbarui.
7. Kandidat rilis dapat diidentifikasi dan dipulihkan.

Definition of Done berlaku untuk unit pekerjaan. Final GO berlaku untuk kandidat rilis keseluruhan dalam lingkup penerimaan.

### 11.6 Evidence index

Simpan bukti secara terstruktur. Contoh satu baris (ilustrasi, bukan hasil tes nyata):

| Field | Contoh |
|---|---|
| Gate | G33 |
| Test ID | T-AUTH-014 |
| Requirement | R-002 |
| Version | release-candidate-v2 (contoh) |
| Environment | staging-test |
| Input | Guest membuka endpoint isi bank Premium |
| Expected | Tidak menerima konten privat |
| Actual | Diisi berdasarkan eksekusi nyata |
| Status | NOT TESTED sampai tes dijalankan |
| Evidence | Path log/trace/screenshot yang benar-benar ada |
| Limit | Fixture sintetis; belum menguji production |

Jangan memasukkan data sensitif ke dalam bukti. Catat waktu, tool dan versinya bila berpengaruh. Simpan perintah dan langkah reproduksi. Bukti harus mengacu pada hash/commit/build final, bukan hanya versi terdahulu.

---

## 12. Siklus pengujian, status, defect dan keputusan GO/HOLD

### 12.1 Siklus wajib

Kanon pengayaan engineering:

```text
IMPLEMENT
  -> BUILD
  -> TEST
  -> AUDIT
  -> IDENTIFY DEFECTS
  -> FIX
  -> REBUILD
  -> RETEST
  -> VERIFY
  -> PACKAGE
```

Jika belum lulus, kembali ke tahap perbaikan. Jika semuanya lulus untuk lingkup tertentu, kemas kandidat rilis yang tepat. Pembuatan ZIP tidak mengubah status mutu dengan sendirinya. Setelah packaging, verifikasi CRC, manifest dan kesesuaian build/source. Untuk tahap deployment live, perlu izin dan pemeriksaan yang sesuai (G49).

### 12.2 Status yang harus dipahami

Empat status inti mengikuti HTML kelas. Materi ini menambahkan beberapa label pelaporan agar ruang lingkup dan kualitas bukti transparan.

| Status | Arti | Perlakuan |
|---|---|---|
| PASS | Sudah diuji/audit sesuai kriteria dan bukti mendukung keberhasilan | Terima untuk versi dan cakupan yang dinyatakan |
| FAIL / FAILED | Pemeriksaan dilakukan dan hasil tidak memenuhi kriteria | Perbaiki atau HOLD |
| BLOCKED | Pemeriksaan tidak dapat diselesaikan karena penghalang yang nyata | Catat penyebab, kebutuhan untuk membuka blokir, lakukan tes alternatif dengan label |
| NOT TESTED | Tes belum dijalankan | Jangan dihitung sebagai PASS |
| UNVERIFIED | Ada klaim atau bukti, tetapi belum dapat diverifikasi cukup | Jangan dihitung sebagai PASS |
| N/A | Tidak berlaku secara sah berdasarkan lingkup yang disetujui | Bukan PASS; keluarkan dari denominator yang berlaku |
| DEFERRED | Sengaja direncanakan untuk tahap setelah kondisi tertentu | Belum lulus untuk tahap yang membutuhkannya |

Untuk sebuah gate yang terdiri dari banyak tes wajib, gate PASS hanya jika semua tes wajib yang berlaku lulus. Jangan menutupi satu kegagalan kritis dengan puluhan tes yang mudah.

### 12.3 Severity, priority dan defect register

Severity menunjukkan besarnya dampak. Priority menunjukkan urutan perbaikan. Keduanya tidak selalu sama.

| Tingkat contoh | Dampak |
|---|---|
| Critical | Kebocoran data, akses admin tanpa izin, kehilangan data besar, transaksi tidak sah, fungsi inti tidak dapat berjalan |
| High | Alur utama rusak, entitlement salah, kehilangan progres berulang, risiko besar terhadap pengguna |
| Medium | Fitur penting tidak sesuai pada kondisi tertentu; ada workaround yang tidak ideal |
| Low | Masalah minor dalam cakupan, misalnya jarak visual tidak konsisten atau label kurang jelas |

Gunakan tingkat yang sesuai konteks. Catat ID, requirement, versi, environment, langkah reproduksi, expected, actual, bukti, severity, prioritas, akar masalah jika diketahui, perubahan, hasil retest, dan status. Sebuah defect baru tidak otomatis selesai hanya karena patch sudah dibuat.

Aturan release Jago Prompt adalah seluruh gerbang wajib relevan PASS. Jika kontrak mensyaratkan zero known bugs, seluruh bug diketahui dalam cakupan target harus terselesaikan. Jika ada pengecualian resmi di luar kontrak, laporkan pengecualian secara eksplisit dan jangan menyebut zero known bugs pada cakupan yang masih memiliki defect.

### 12.4 Persentase kelulusan tanpa manipulasi

Gunakan:

```text
Persentase kelulusan gerbang wajib =
    jumlah gerbang wajib PASS / jumlah gerbang wajib yang berlaku × 100%
```

Laporkan juga semua jumlah status dan total inventory 50. Contoh simulasi: 45 gate berlaku, 5 N/A sah, 43 PASS, 1 FAIL dan 1 BLOCKED. Kelulusan = 43/45 = 95,56%. Keputusan = HOLD, bukan dibulatkan menjadi 100%.

Tahap pra-deployment dapat dilaporkan terpisah dari tahap live. Misalnya 49 gerbang pra-deployment yang ditetapkan lulus, G49 belum dijalankan. Keputusan dapat menjadi GO untuk deployment yang diizinkan jika seluruh persyaratan pra-deployment terpenuhi; status production live tetap belum diverifikasi. Pada matriks, G50 harus menyebut tahap penerimaan dan diperbarui setelah G49, bukan mengaku bahwa rilis live sudah diterima.

### 12.5 Kriteria keputusan

| Kondisi | Keputusan |
|---|---|
| Semua gate wajib tahap yang dinilai PASS, bukti valid, tidak ada defect yang melanggar kontrak | GO untuk tahap tersebut |
| Satu atau lebih gate wajib FAIL, BLOCKED, NOT TESTED atau UNVERIFIED | HOLD |
| Gate tidak relevan dengan alasan sah | N/A; tidak menghalangi jika semua gate wajib lulus |
| Live belum diizinkan atau belum dilaksanakan | Jangan menyebut live production verified |
| PRD harus berubah | Minta keputusan pemilik, versi ulang PRD, uji ulang yang terdampak |

**No fake pass.** Status GO bukan hasil dari kepercayaan terhadap model AI, desain yang bagus, skor rata-rata, jumlah token, atau lama pengerjaan. GO adalah keputusan yang didukung bukti pada lingkup dan versi tertentu.

---

## 13. Studi kasus: perbaikan kecil pada SaaS bank soal

### 13.1 Permasalahan yang benar-benar ingin diselesaikan

Ambil konteks Dynanca sebagai contoh pendidikan. Pengunjung tanpa akun melihat satu bank berisi 200 soal, padahal pemilik ingin menampilkan katalog yang mencakup 27.040 soal. Isi soal tetap disimpan di backend dan aturan akses yang sudah berjalan harus dilindungi.

Skenario ini mengajarkan bahwa **visibilitas katalog dan hak akses konten adalah dua kebutuhan berbeda**.

Angka 200 dan 27.040 merupakan konteks proyek yang diberikan pemilik. Rancangan pengujian berikut adalah ilustrasi pembelajaran, bukan laporan baru hasil pemeriksaan server Dynanca, bukan perubahan kode yang sudah dilaksanakan, dan bukan klaim tentang isi database production saat ini.

### 13.2 Mengapa solusi yang tampak mudah bisa salah?

| Usulan yang keliru | Akibat yang mungkin terjadi |
|---|---|
| Mengganti angka 200 menjadi 27.040 pada HTML | Statistik palsu bila data dan katalog tidak cocok |
| Memindahkan semua JSON soal ke folder publik | Soal, kunci dan pembahasan Premium dapat bocor |
| Menghapus seluruh aturan akses untuk guest | Pengguna dapat mengakses konten yang tidak diizinkan |
| Membangun ulang aplikasi dengan framework baru | Fitur login, Premium, pembayaran, dan progres berisiko mengalami regresi |
| Menandai semua bank published tanpa pemeriksaan | Materi draft atau arsip dapat terbuka tanpa persetujuan |
| Menampilkan 1.258 kartu dan seluruh konten sekaligus | Kinerja dan penggunaan resource dapat memburuk |

Solusi profesional dimulai dengan memeriksa source yang benar, kebijakan katalog, status publikasi, data yang ada, query, filter frontend dan aturan akses. Akar masalah harus dibuktikan sebelum patch. Jika data yang sebenarnya belum lengkap, perbaikan visibilitas tidak boleh mengarang jumlah atau mengimpor ulang secara otomatis.

### 13.3 Kontrak perubahan minimal

| Requirement | Target |
|---|---|
| R-001 | Guest dapat melihat metadata seluruh bank yang diizinkan untuk katalog publik |
| R-002 | Statistik dihitung dari data katalog yang berwenang, bukan angka hardcoded |
| R-003 | Pencarian, filter koleksi dan pagination bekerja pada seluruh katalog yang diizinkan |
| R-004 | Guest dan user non-Premium tidak memperoleh konten Premium yang tidak diizinkan |
| R-005 | Hak Premium, autentikasi, pembayaran, progres dan role yang sudah benar tetap bekerja |
| R-006 | Isi bank soal, kunci jawaban dan pembahasan tidak diubah oleh perbaikan visibilitas |
| R-007 | UI/UX, theme, deployment dan konfigurasi yang tidak terkait dipertahankan |
| R-008 | Hasil diberikan sebagai ZIP dengan source, diff dan bukti tes, tanpa perubahan live yang tidak diizinkan |

Apabila sumber data aktual sudah berisi 27.040 soal yang semuanya memenuhi kebijakan katalog publik, total tampilan guest harus menjadi 27.040. Jika ada selisih, laporkan bank, status, dan alasan selisih dari sumber aktual. Jangan menjadikan target angka sebagai alasan membuka konten privat.

### 13.4 Desain tes yang dapat dipertanggungjawabkan

| Test ID | Gate yang didukung | Skenario | Hasil yang diharapkan |
|---|---|---|---|
| T01 | G01, G06, G25 | Hitung data katalog yang memenuhi kebijakan publik | Total API, UI dan sumber data cocok |
| T02 | G10, G15, G16 | Guest membuka halaman pertama tanpa filter tersimpan | Katalog lengkap terlihat sesuai PRD dan pagination bekerja |
| T03 | G06, G23, G29 | Cari dan filter bank dari beberapa koleksi | Hasil, total dan state sesuai |
| T04 | G28, G33, G35 | Guest meminta langsung isi bank Premium | Tidak memperoleh konten privat |
| T05 | G33, G37 | User gratis meminta konten bank tanpa entitlement | Akses ditolak sesuai kebijakan |
| T06 | G06, G33, G37 | User Premium aktif membuka bank yang diizinkan | Alur latihan bekerja |
| T07 | G11, G30 | User menyelesaikan latihan dan login kembali | Progres tersimpan sesuai PRD |
| T08 | G11, G32, G34 | Register/login/logout | Perilaku lama yang disepakati tetap benar |
| T09 | G11, G37 | Alur pembayaran/approval yang relevan menggunakan sandbox atau fixture | Entitlement tidak berubah secara keliru; batas mock dicatat |
| T10 | G24, G25 | Bandingkan manifest dan hash data soal sebelum/sesudah | Tidak ada perubahan isi data di luar lingkup |
| T11 | G17–G22 | Jalankan perjalanan katalog di perangkat dan tema target | Tampilan dan interaksi memenuhi kriteria |
| T12 | G39–G42 | Uji jaringan gagal, pagination, beban dan query katalog | Sistem pulih dan memenuhi target resource/performa yang disepakati |
| T13 | G45–G48 | Instal, build dan jalankan kandidat release pada lingkungan sesuai | Source dan konfigurasi bisa direproduksi |
| T14 | G50 | Audit diff dan seluruh bukti wajib | GO/HOLD yang dapat dijelaskan |

Satu test case di atas dapat dipecah menjadi beberapa subtes. Contoh ini tidak menghapus gate lainnya; auditor tetap mengisi inventaris G01–G50 untuk proyek yang dinilai. Jika G49 tidak diizinkan, jangan menguji atau mengubah server live; laporkan status tahap live yang belum dibuktikan.

### 13.5 Apa hubungan contoh ini dengan tujuan vibe coding?

Clean Code membantu menemukan kebijakan yang relevan. Solid Architecture memungkinkan aturan katalog dan konten dipisahkan. Scalability dan Lazy Interaction memungkinkan ribuan bank ditelusuri tanpa membebani halaman. Security by Design menjaga data privat. Zero Known Regressions melindungi alur Premium dan latihan. Production Readiness memerlukan bukti bahwa semua itu benar pada versi final.

Itulah perbedaan antara **AI berhasil membuat perubahan** dan **manusia berhasil mengarahkan produk berkualitas**.

---

## 14. Simulasi audit dan keputusan release

Bayangkan proyek SaaS kecil dengan 50 gate. Pemilik telah menetapkan bahwa 4 gate tidak berlaku secara sah dan tahap live belum diizinkan. Untuk pra-deployment, 45 gate wajib berlaku dan 1 gate (G49) dikhususkan untuk tahap live. G50 menilai tahap pra-deployment pada audit pertama.

| Status awal (ilustratif) | Jumlah |
|---|---:|
| PASS pra-deployment | 40 |
| FAIL pra-deployment | 2 |
| BLOCKED pra-deployment | 2 |
| NOT TESTED pra-deployment | 1 |
| N/A dengan justifikasi | 4 |
| DEFERRED tahap live (G49) | 1 |
| Total | 50 |

40/45 = 88,89% gate pra-deployment lulus. Keputusan awal: HOLD. Misalnya, dua FAIL adalah kesalahan filter dan kebocoran metadata privat; dua BLOCKED adalah akses preview dan integrasi yang membutuhkan sandbox; satu NOT TESTED adalah perangkat fisik target. Agen tidak boleh menyatakan 45/45 karena sejumlah fitur lain terlihat benar.

Setelah perbaikan, akses yang diizinkan tersedia, tes perangkat dilakukan dan seluruh gate pra-deployment benar-benar lulus, status simulasi menjadi 45 PASS, 4 N/A, 1 DEFERRED. Keputusan: **GO pra-deployment**. Bila pemilik mengizinkan deployment, laksanakan G49 secara aman lalu perbarui penerimaan G50 untuk release live. Jika G49 gagal, keputusan live HOLD dan jalankan rencana pemulihan.

Semua angka ini simulasi, bukan hasil pengujian sebuah repository.

### 14.1 Satu gate wajib yang gagal lebih penting daripada angka kelulusan besar

Misalnya 49 gate lulus tetapi otorisasi gagal pada satu endpoint yang membocorkan data pengguna. Rata-rata kelulusan 98% tidak menjadikan rilis aman. Jangan menggunakan skor desain atau jumlah unit test untuk mengimbangi gate keamanan yang gagal.

### 14.2 Cara melaporkan keterbatasan secara profesional

Contoh laporan yang benar:

```text
Release: candidate-v3
Environment: local + preview
G10: PASS pada alur guest dan Premium yang diuji.
G18: BLOCKED untuk Safari target; Chromium dan Firefox telah lulus.
G49: DEFERRED; belum ada izin deployment live.
Decision: HOLD untuk pra-deployment jika Safari merupakan target wajib.
Next action: verifikasi Safari pada lingkungan yang diizinkan.
```

Laporan ini lebih berguna daripada "100% production ready" tanpa bukti. Pemilik dapat memahami apa yang sudah dicapai dan apa yang perlu diselesaikan.

---

## 15. Template dokumen yang diperlukan

### 15.1 Template brainstorming.md (dibuat sendiri oleh murid)

```markdown
# BRAINSTORMING — NAMA PROYEK

## Masalah pengguna
## Pengguna yang dituju
## Hasil yang diinginkan
## Ide fitur yang saya pilih
## Benchmark visual dan operasional
## Standar mutu yang diinginkan
## Fitur/data yang wajib dilindungi
## Larangan dan batas izin
## Batas biaya
## Keputusan yang belum saya buat
```

Tulis menggunakan bahasa yang dipahami sendiri. Jika tidak tahu istilah teknis, jelaskan hasil yang ingin dicapai dengan contoh.

### 15.2 Template PRD.md

```markdown
# PRD — NAMA PROYEK
Version: ...
Source baseline: ...
Decision owner: ...

## 1. Tujuan, pengguna, dan masalah
## 2. Scope dan non-scope
## 3. User journeys dan roles
## 4. Requirements fungsional (R-001, R-002, ...)
## 5. Requirements nonfungsional dan target terukur
## 6. UI/UX, tema, bahasa, aksesibilitas
## 7. Data dan schema
## 8. Authentication, authorization, privacy dan security
## 9. Arsitektur dan batas dependensi
## 10. Operasional, performa, kapasitas dan biaya
## 11. Acceptance criteria per requirement
## 12. Gate register G01–G50, applicability dan tahap release
## 13. Non-regression contract
## 14. Deployment permissions, backup dan rollback
## 15. Final deliverable dan evidence contract
## 16. Open decisions, asumsi dan perubahan yang disetujui
```

Untuk produk sederhana, dokumen boleh ringkas, tetapi kriteria wajib harus jelas. Jangan memaksakan 16 dokumen terpisah jika satu PRD cukup.

### 15.3 Struktur paket pengarahan

```text
PAKET_PENGARAHAN.zip
  00_START_HERE.md
  PRD.md
  SOURCE_IDENTITY.md
  IMPLEMENTATION_CONTRACT.md
  BENCHMARKS.md
  QA_ACCEPTANCE_GATES.csv
  TEST_PLAN.md
  SECURITY_AND_SCOPE.md
  RELEASE_CONTRACT.md
  INPUT_SHA256.txt
  PACKAGE_SHA256.txt

PROMPT_EKSEKUSI.txt    <- file terpisah
```

Nama file ini rekomendasi untuk proyek yang membutuhkan dokumentasi tersebut, bukan keharusan membuat file kosong. `SOURCE_IDENTITY.md` mengidentifikasi input dan versi. `INPUT_SHA256.txt` mencatat sumber yang tersedia. Manifest paket mengecualikan dirinya sendiri agar tidak menciptakan kebutuhan hash yang sirkular.

### 15.4 Struktur hasil

```text
HASIL_V2.zip
  source/                  (struktur proyek yang diperlukan)
  dist/                    (bila target memerlukan build distribusi)
  README.md
  RELEASE_NOTES.md
  PRD.md
  .env.example             (hanya jika relevan, tanpa secret asli)
  evidence/
    QA_REPORT.md
    GATE_REGISTER.csv
    REQUIREMENT_TRACEABILITY.csv
    DEFECT_REGISTER.csv
    TEST_RESULTS/
    screenshots/
    EVIDENCE_INDEX.csv
  operations/
    DEPLOYMENT.md
    BACKUP_RESTORE.md
    ROLLBACK.md
  SHA256SUMS.txt
```

Struktur asli framework dapat dipertahankan tanpa memindahkan source ke folder baru. Sertakan lockfile, migrasi, konfigurasi dan data fixture yang memang diperlukan. Jangan sertakan secret, `.env` production, dump database privat, cache besar, dependensi vendored yang tidak dibutuhkan atau bukti yang mengandung data pribadi. Jika ada alasan untuk menyertakan dependensi offline, dokumentasikan lisensi, versi, ukuran dan metode verifikasinya.

Periksa ZIP terhadap path traversal, file yang hilang, integritas CRC, dan manifest. Ekstrak di folder terisolasi; jangan menimpa workspace terakhir yang baik.

### 15.5 Template gate register dan defect register

Gate register (CSV):

```csv
gate_id,gate_name,applicability,release_stage,required,criteria,test_ids,status,evidence,environment,version,limitations,decision_owner
G01,Requirements Compliance Testing,APPLICABLE,PRE_DEPLOYMENT,YES,All mandatory requirements verified,T-001,NOT TESTED,,local,rc-v1,,
```

Defect register (CSV):

```csv
defect_id,requirement_id,gate_id,severity,priority,version,environment,reproduction,expected,actual,status,fix_reference,retest_evidence
D-001,R-001,G06,HIGH,HIGH,rc-v1,local,Open guest catalog,Full permitted metadata,To be filled after execution,OPEN,,
```

Kedua contoh merupakan template, bukan bukti kelulusan. `required=YES` dan kriteria harus diisi berdasarkan PRD, bukan asumsi agen setelah tes gagal.

---

## 16. Prompt profesional siap digunakan

Prompt berikut merupakan alat bantu belajar dan boleh disesuaikan dengan proyek. Jangan mengirim seluruh contoh sebagai satu instruksi yang saling bertentangan; pilih prompt sesuai tahap kanon.

### 16.1 Prompt membuat PRD dan target mutu (langkah 3)

```text
Saya melampirkan brainstorming.md yang telah saya susun sendiri.
Baca seluruhnya dan buat satu PRD.md untuk saya unduh.

Pertahankan keputusan resmi saya; bedakan requirement, asumsi,
alternatif dan keputusan yang belum disetujui. Jangan mengurangi scope.

Definisikan tujuan, user journeys, roles, fitur, benchmark,
data, UI/UX, batas arsitektur, keamanan, privasi, biaya,
operasional, dan acceptance criteria dengan ID yang dapat ditelusuri.

Gunakan 16 standar engineering dan 50 Production Readiness Gates
Jago Prompt sebagai kerangka mutu. Tentukan applicability,
tahap release, lingkungan, test case, serta bukti yang diperlukan.
Jangan menyatakan gate N/A hanya karena pengujiannya sulit.

Belum membuat kode. Berikan PRD.md yang lengkap dan mudah dipahami.
```

### 16.2 Prompt membuat pengarahan (langkah 4)

```text
PRD.md yang saya lampirkan adalah kanon.
Buat tepat dua keluaran:
1. PAKET_PENGARAHAN.zip
2. PROMPT_EKSEKUSI.txt terpisah.

Paket harus berisi kebutuhan, identitas sumber, benchmark,
kontrak implementasi, kontrak non-regresi, 50 gate register,
test plan, izin/larangan, dan kontrak bukti serta hasil.
Gunakan solusi paling sederhana yang memenuhi mutu.
Jangan mengubah keputusan saya atau menambahkan biaya tanpa izin.
Jangan membuat klaim PASS sebelum pengujian dilakukan.
```

### 16.3 Master execution prompt (langkah 5)

```text
EXECUTE DIRECTLY — PROFESSIONAL VIBE CODING

Bertindak sebagai software engineer, product implementer,
UI/UX engineer, security-conscious developer dan QA engineer.

Ekstrak secara aman, baca seluruh paket pengarahan, verifikasi input
dan gunakan PRD sebagai kanon. Jika proyek revisi, gunakan source
baseline yang benar. Inventarisasi fitur lama, jalankan tes baseline
jika memungkinkan dan lindungi semua perilaku yang harus dipertahankan.

ABSOLUTE SOFTWARE ENGINEERING STANDARDS
- Clean Code
- Solid Architecture
- Scalability
- Maintainability
- Modularity
- Extensibility
- Security by Design
- Fault Tolerance
- High Reliability
- Performance Optimization
- Resource Efficiency
- Comprehensive Testability
- Zero Known Bugs
- Zero Known Regressions
- Lazy Interaction with Full Production
- Production Readiness

Avoid unnecessary complexity, overengineering, duplicated business
logic, dead code, unnecessary hardcoding, and avoidable operating costs.
Choose measurable quality targets appropriate to the project.
Implement complete required features; do not fake success states.

Use the 50 Production Readiness Gates. Keep every gate in the register.
Run applicable mandatory tests with real assertions and evidence.
Label mock, local, staging, preview and production tests accurately.
Record PASS, FAIL, BLOCKED, NOT TESTED, UNVERIFIED or justified N/A.
Do not reduce the denominator or change acceptance criteria to fake PASS.

IMPLEMENT -> BUILD -> TEST -> AUDIT -> IDENTIFY DEFECTS
-> FIX -> REBUILD -> RETEST -> VERIFY -> PACKAGE.

Do not deploy, modify live data, push changes, incur charges or use
production credentials without explicit authorization.
Do not expose secrets or private data. If blocked, maximize safe local
progress and document the exact blocker, evidence and remaining work.

Deliver one real HASIL.ZIP containing the application source, required
build, documentation, test evidence, defect register, traceability,
release decision and SHA-256 manifest. Preserve the previous baseline.

NO FAKE PASS. NO PLACEHOLDER. NO REGRESSION.
NO UNNECESSARY COMPLEXITY. NO UNAUTHORIZED COST OR DEPLOYMENT.
```

Instruksi "zero known bugs" dan "production readiness" di sini adalah target penerimaan, bukan jaminan yang bisa diperoleh hanya dengan meminta AI mengucapkannya.

### 16.4 Prompt konsultasi balasan agen (langkah 6)

```text
AI Agent merespons sebagai berikut:
[TEMPEL LAPORAN LENGKAP YANG SUDAH DIREDAKSI]

Jelaskan kepada saya dalam bahasa pemula:
- pekerjaan yang benar-benar telah selesai;
- yang hanya berupa klaim atau rencana;
- status tes dan bukti;
- risiko, blocker dan keputusan yang membutuhkan izin;
- kesesuaian dengan PRD dan standar engineering.

Berikan satu balasan siap saya tempel kepada agen.
Jangan menyetujui biaya, perubahan lingkup, penghapusan data,
akses rahasia atau deployment secara otomatis.
```

### 16.5 Prompt audit independen (langkah 8)

```text
Audit HASIL.ZIP berdasarkan PRD kanon dan source baseline.
Jangan mengubah website live atau source asli.

Buka arsip secara aman, inventarisasi seluruh file, periksa integritas
dan identitas versi, lalu review jalur source yang relevan.
Bedakan audit otomatis seluruh file dari review manual per bagian.
Rekonsiliasi setiap requirement dengan implementasi dan test case.

Evaluasi 16 standar engineering dan 50 Production Readiness Gates.
Ulangi tes yang penting pada lingkungan yang diizinkan.
Periksa UI/UX, data, security, privacy, performance, operasional,
regresi dan reproduktibilitas build.

Berikan status dan bukti setiap gate, daftar defect, risiko,
batas audit dan keputusan GO/HOLD untuk tahap release yang dinilai.
Jangan menyatakan production live terverifikasi jika tidak diuji.
Jangan menganggap laporan agen merupakan bukti independen.

Jika HOLD, sebutkan akar masalah yang terbukti atau hipotesis yang
masih perlu diuji, perubahan minimal, langkah retest dan blocker.
```

### 16.6 Prompt perbaikan tanpa membangun ulang (loop setelah langkah 8)

```text
Lanjutkan dari HASIL_Vn.zip, PRD kanon dan laporan audit.
Gunakan source versi terakhir sebagai dasar revisi.

Prioritaskan defect berdasarkan dampak. Tuntaskan FAIL, BLOCKED,
NOT TESTED dan UNVERIFIED yang dapat diselesaikan secara sah.
Jangan menghapus, menurunkan standar atau mengubah gate agar terlihat PASS.
Lindungi semua fitur yang sudah lulus. Lakukan perubahan minimal,
rebuild, retest target, regression test dan audit ulang.
Tidak ada biaya, deployment atau perubahan production tanpa izin.

Buat HASIL_V(n+1).zip dengan source, diff, laporan sebelum/sesudah,
evidence index, gate register, defect register dan manifest.
Jika gerbang wajib masih belum lulus, nyatakan HOLD secara jujur.
```

---

## 17. Kebiasaan profesional yang membedakan vibe coder dari pengguna prompt biasa

| Kebiasaan yang lemah | Kebiasaan profesional |
|---|---|
| Meminta "buat website terbaik" tanpa batas | Menentukan pengguna, tujuan, lingkup dan bukti |
| Menyalin seluruh ide AI | Memilih dan menyimpan keputusan sendiri |
| Memulai ulang setiap kali ada kesalahan | Memperbaiki source terakhir dengan regression test |
| Mengejar banyak fitur | Mengutamakan kebutuhan yang benar-benar memberi nilai |
| Menyembunyikan masalah di UI | Memperbaiki akar masalah dan menguji aturan di server |
| Menganggap build sukses berarti semua fungsi benar | Menguji lapisan fungsi, data, keamanan, UX dan operasional |
| Meminta AI mengklaim zero bugs | Menetapkan kriteria, mencatat defect, dan memverifikasi retest |
| Menilai mutu dari jumlah token | Menilai mutu dari fungsi, bukti, biaya dan hasil pengguna |
| Mengandalkan satu copy workspace | Menyimpan source dan ZIP yang telah diverifikasi serta backup |
| Menganggap release sama dengan deployment | Memisahkan kandidat, persetujuan dan verifikasi live |

Jangan membiarkan proses berakhir sebagai dokumentasi tanpa produk. Dokumen merupakan alat untuk mengarahkan dan membuktikan software nyata.

Prinsip *full production* juga tidak berarti setiap website harus kompleks. Sebuah kalkulator sederhana dapat memiliki arsitektur sederhana, tanpa login, database atau pembayaran. Jika semua kebutuhan dan pengujian yang relevan terpenuhi, kesederhanaan itu merupakan keunggulan.

---

## 18. Proyek latihan terpadu

### Judul: Katalog pembelajaran matematika

Buat prototipe yang dilanjutkan menjadi kandidat release lokal berdasarkan kanon delapan langkah. Gunakan data sintetis minimal 3 koleksi, 12 bank, dan jumlah soal yang dapat direkonsiliasi. Jangan memakai bank soal privat milik orang lain. Jika ingin mempraktikkan backend, buat data dummy untuk role guest, free dan premium.

Tentukan terlebih dahulu apakah proyek hanya website statis edukatif atau aplikasi backend dengan otorisasi. Website statis tidak dapat menyembunyikan soal yang dikirim ke browser hanya dengan tombol atau JavaScript. Jika ada isi Premium yang harus dirahasiakan, gunakan backend yang menjalankan pemeriksaan akses. Jangan mengklaim simulasi frontend sebagai keamanan nyata.

### Keluaran tugas

1. `brainstorming.md` yang disusun sendiri.
2. `PRD.md` yang disetujui.
3. ZIP pengarahan dan prompt terpisah.
4. Kandidat aplikasi yang nyata.
5. Laporan tes dengan inventaris G01–G50 dan alasan applicability.
6. Satu contoh defect yang benar-benar ditemukan atau skenario latihan yang sengaja disisipkan dalam lingkungan dummy, diberi label jelas, kemudian diperbaiki dan diuji ulang.
7. ZIP hasil yang dapat dibuka dan dijalankan.
8. Audit GO/HOLD untuk lingkup yang dinilai.

### Rubrik pembelajaran (100 poin)

| Kompetensi | Bobot | Yang dinilai |
|---|---:|---|
| Pemahaman masalah dan kendali kanon | 15 | Ide dipilih, scope jelas, acceptance criteria dapat diuji |
| Kejelasan pengarahan | 15 | Sumber, benchmark, kontrak dan izin lengkap |
| Fungsi dan arsitektur | 20 | Fitur inti benar, struktur masuk akal, tidak overengineering |
| UX, aksesibilitas dan performa | 15 | Perjalanan pengguna diuji, UI responsif, target terukur |
| Keamanan, data dan non-regresi | 20 | Kontrol relevan bekerja, data terlindungi, fitur lama terjaga |
| Bukti QA dan integritas hasil | 15 | Tes asli, status jujur, ZIP reproduktif, keputusan jelas |

Rubrik ini menilai hasil belajar, bukan pengganti gate penerimaan. Peserta dapat memperoleh nilai tinggi karena memahami dan mendokumentasikan blocker dengan benar, sementara kandidat aplikasinya tetap HOLD.

---

## 19. Evaluasi pemahaman dan kunci jawaban

### Pertanyaan konseptual

**1.** Apakah tujuan vibe coding hanya membuat website tanpa mengetik kode?

**Jawaban:** Tidak. Tujuan profesionalnya adalah menghasilkan software yang benar, bermanfaat, aman, mudah digunakan dan dapat diuji, dengan manusia tetap mengendalikan kebutuhan dan keputusan.

**2.** Mengapa `brainstorming.md` disusun sendiri oleh murid?

**Jawaban:** Agar pemilik benar-benar memilih dan memahami keputusan produk. Semua usulan AI tidak otomatis menjadi requirement.

**3.** Apa perbedaan Clean Code dan Solid Architecture?

**Jawaban:** Clean Code berfokus pada kejelasan dan mutu implementasi. Solid Architecture berfokus pada struktur, batas komponen dan hubungan antarkomponen. Keduanya saling mendukung.

**4.** Apakah aplikasi modular harus terdiri dari banyak microservices?

**Jawaban:** Tidak. Sebuah modular monolith dapat memiliki batas modul yang baik dan lebih sederhana untuk dioperasikan.

**5.** Apakah angka 100.000 pengguna terdaftar membuktikan scalability?

**Jawaban:** Tidak. Perlu profil beban, concurrency, ukuran data, latency, resource dan target yang diukur.

**6.** Mengapa menyembunyikan tombol Premium tidak cukup untuk keamanan?

**Jawaban:** Pengguna bisa melakukan request langsung ke backend. Server harus memeriksa izin sebelum memberikan konten privat.

**7.** Apakah 100% unit tests lulus berarti software bebas bug?

**Jawaban:** Tidak. Unit tests hanya membuktikan perilaku yang diuji. Perlu tes integrasi, alur pengguna, keamanan dan pengujian relevan lainnya.

**8.** Apa perbedaan lazy loading dan lazy interaction?

**Jawaban:** Lazy loading adalah teknik memuat resource ketika diperlukan. Lazy interaction adalah prinsip menyederhanakan interaksi pengguna tanpa menghilangkan fungsi yang diperlukan. Keduanya dapat dipadukan.

**9.** Apa perbedaan ZIP pengarahan dengan HASIL.ZIP?

**Jawaban:** ZIP pengarahan berisi kontrak dan instruksi. HASIL.ZIP berisi aplikasi nyata serta bukti.

**10.** Jika agen tidak dapat menguji pembayaran sandbox, apa statusnya?

**Jawaban:** BLOCKED untuk tes integrasi yang terhalang. Tes mock yang benar-benar lulus dapat dilaporkan terpisah, tetapi bukan pengganti bukti sandbox wajib.

### Soal penerapan

**11.** Dalam katalog, angka UI 27.040 sudah benar, tetapi hanya satu bank bisa ditemukan melalui pencarian. Apakah perbaikan selesai?

**Jawaban:** Tidak. Statistik benar saja tidak cukup; G06/G16 dan requirement katalog masih perlu diuji. Periksa data, API, filter dan pagination.

**12.** Website statis tidak memiliki akun, pembayaran atau database. Apakah seluruh gerbang harus dipaksa PASS?

**Jawaban:** Tidak. Gate yang memang tidak relevan dapat N/A dengan alasan sah. Gate keamanan, konten, UX, build dan release yang relevan tetap harus diperiksa.

**13.** Fitur baru berhasil, tetapi login yang sebelumnya berfungsi gagal. Apa keputusan release?

**Jawaban:** HOLD. G11 dan gate terkait login gagal. Perbaiki regresi, uji ulang perubahan dan alur lama.

**14.** Semua tes lokal lulus, tetapi server production belum diuji karena pemilik hanya meminta ZIP. Apakah boleh menyebut production live verified?

**Jawaban:** Tidak. Laporkan kesiapan lokal/pra-deployment sesuai bukti. G49 belum dijalankan.

**15.** Dari 50 gate, 5 N/A sah, 44 PASS, 1 FAIL. Berapa persentase dan keputusannya?

**Jawaban:** 44/45 × 100% = 97,78%. HOLD jika gate FAIL tersebut wajib.

**16.** AI mengusulkan mengganti database dan membangun ulang SaaS untuk mengubah teks katalog. Apa yang harus dilakukan?

**Jawaban:** Periksa akar masalah dan kebutuhan. Pilih perubahan minimal bila memungkinkan, lindungi baseline, hindari perubahan arsitektur yang tidak beralasan.

**17.** Sebuah backup tersedia, tetapi restore tidak pernah dilakukan. Apakah G43 lulus?

**Jawaban:** Belum terbukti. Uji pemulihan dalam lingkungan aman, rekonsiliasi data, ukur durasi, dan catat batas.

**18.** Perbaikan dilakukan tanpa mengubah source code, hanya mengubah laporan FAIL menjadi PASS. Apakah ini memenuhi standar?

**Jawaban:** Tidak. Status harus berdasarkan pemeriksaan yang benar-benar dilakukan dan bukti pada versi yang dinilai.

**19.** Apakah penggunaan banyak token merupakan tanda pasti software profesional?

**Jawaban:** Tidak. Penggunaan resource yang disetujui dapat diperlukan untuk kualitas, tetapi mutu diukur melalui hasil nyata. Hindari mengurangi standar demi hemat token maupun menghamburkan resource tanpa manfaat.

**20.** Kapan loop perbaikan harus kembali ke brainstorming?

**Jawaban:** Jika tujuan atau kebutuhan produk memang perlu dipertimbangkan ulang oleh pemilik. Jika PRD masih benar dan masalah hanya implementasi, lanjut dari source terbaru dan perbaiki secara spesifik.

### Tantangan lanjutan

Buat satu requirement terkait akses data, satu requirement performa dan satu requirement UX. Untuk masing-masing, tulis minimal satu test positif, negatif, batas atau kegagalan yang relevan, expected result independen, dan bukti. Jelaskan gate mana yang didukung. Jangan mengisi status PASS sebelum menjalankan tes nyata.

---

## 20. Kamus ringkas dan referensi

| Istilah | Arti |
|---|---|
| Vibe coding | Pengembangan software dengan bantuan AI yang diarahkan melalui maksud dan instruksi manusia; pendekatan kelas menambahkan kontrak, kendali dan verifikasi |
| Product owner | Pemilik keputusan dan prioritas produk |
| PRD | Product Requirements Document; kontrak kebutuhan produk |
| Kanon | Keputusan resmi yang menjadi sumber kebenaran proyek |
| Benchmark | Acuan pembanding untuk mutu dan perilaku, bukan otomatis izin menyalin |
| Repository / repo | Tempat source code dan riwayat versi dikelola |
| Source code | Kode sumber yang digunakan untuk membangun aplikasi |
| Build | Proses menghasilkan aplikasi/distribusi yang dapat dijalankan sesuai stack |
| Deployment | Menempatkan versi aplikasi pada lingkungan target |
| Acceptance criterion | Kondisi yang harus dipenuhi untuk menerima requirement |
| Gate | Gerbang evaluasi yang dapat terdiri dari beberapa test case |
| Test case | Skenario spesifik dengan kondisi, langkah, expected dan actual |
| Test fixture | Data atau keadaan pengujian yang terkontrol |
| Mock / stub | Pengganti komponen untuk tes terisolasi; bukan bukti integrasi nyata |
| Regression | Kerusakan perilaku lama akibat perubahan baru |
| Entitlement | Hak menggunakan fitur/konten sesuai kebijakan bisnis |
| Authentication | Memastikan identitas |
| Authorization | Memastikan tindakan/data yang boleh diakses |
| Pagination | Membagi hasil ke halaman atau batch |
| Cache | Penyimpanan sementara untuk mempercepat akses |
| Idempotency | Operasi ulang dengan identitas yang sama tidak menghasilkan efek bisnis ganda yang tidak diinginkan |
| Lockfile | Catatan resolusi versi dependensi untuk instalasi yang konsisten |
| SBOM | Inventaris komponen software dan dependensinya |
| SHA-256 | Sidik jari kriptografis untuk membandingkan byte file |
| UAT | Pengujian penerimaan oleh pengguna/perwakilan yang berwenang |
| QA | Quality assurance; proses menjaga dan membuktikan mutu |
| SLI | Metrik untuk menilai layanan |
| SLO | Target tingkat layanan yang disepakati |
| RPO / RTO | Target batas kehilangan data dan waktu pemulihan |
| Rollback | Kembali ke keadaan/versi aman setelah masalah release |
| GO / HOLD | Keputusan menerima atau menahan kandidat untuk lingkup tertentu |

### Sumber dan batas materi

1. **Mursofi, `LES AI -1(3).html`, “LES AI BERSAMA MURSOFI”.** Bagian *KANON MURSOFI — Delapan Langkah Membuat Website Bersama AI* menjadi sumber primer urutan, pembagian peran, status inti dan dua loop. Bagian *full production, jangan takut bakar token* memberi dasar penjelasan mutu dan sumber daya. Materi ini mempertahankan metode kelas, termasuk file ide yang dibuat sendiri oleh manusia dan pemisahan ZIP pengarahan dari prompt eksekusi.
2. **Naskah pengayaan yang diberikan pemilik Jago Prompt.** Sumber daftar 16 standar mutu, 50 Production Readiness Gates, siklus IMPLEMENT hingga PACKAGE dan aturan seluruh gate wajib harus lulus.
3. **OWASP, Application Security Verification Standard (ASVS).** Referensi resmi untuk menentukan dan memeriksa kontrol keamanan aplikasi web. https://asvs.owasp.org/
4. **W3C Web Accessibility Initiative, WCAG 2 Overview.** Referensi kriteria aksesibilitas web yang dapat diuji. https://www.w3.org/WAI/standards-guidelines/wcag/
5. **NIST SP 800-218, Secure Software Development Framework (SSDF) v1.1, 2022.** Referensi praktik pengembangan software yang memperhatikan keamanan sepanjang siklus hidup. https://csrc.nist.gov/pubs/sp/800/218/final

Tiga referensi eksternal tersebut merupakan rujukan tambahan untuk bidang keamanan dan aksesibilitas, bukan sumber resmi daftar 50 gerbang Jago Prompt dan bukan sertifikasi bahwa metode ini memenuhi semua kontrol eksternal. Penetapan versi, level dan cakupan standar eksternal perlu disesuaikan dengan proyek. Semua contoh angka beban, biaya, status release, dan fixture yang diberi label ilustratif adalah bahan latihan, bukan hasil pengujian aktual.

### Catatan integrasi kurikulum

Materi ini merupakan satu modul pengayaan mandiri untuk Jago Prompt Professional Academy, bukan instruksi untuk mengganti materi AI Masterclass yang sudah ada. Bahasa utama Indonesia dengan istilah teknis Inggris. Apabila website memiliki jalur bilingual, siapkan versi Inggris yang setara secara semantik di struktur data situs yang sudah berlaku; jangan mengganti atau menghilangkan kanon delapan langkah. Gunakan heading, tabel, blok kode, navigasi per bab, glosarium dan soal latihan agar pembaca pemula tidak kewalahan. Pertahankan identitas desain serta fungsi yang telah teruji. Materi ini tidak dengan sendirinya mengubah atau menguji website Jago Prompt.

---

## Kesimpulan akhir — Dari vibe coder menjadi supervisor produk

Vibe coding profesional bukan kemampuan memaksa AI menuliskan sebanyak mungkin kode. Vibe coding profesional adalah kemampuan mengarahkan teknologi menuju tujuan yang tepat, menetapkan kualitas yang dapat diukur, menerima hasil nyata, dan membuktikan bahwa hasil tersebut layak digunakan.

Delapan langkah Mursofi adalah jalur manusia untuk mengendalikan pekerjaan. Enam belas standar engineering adalah sasaran kualitas. Lima puluh gerbang adalah perangkat untuk memeriksa apakah sasaran itu terpenuhi. Loop pengujian dan perbaikan menjaga agar kegagalan menjadi informasi yang berguna, bukan disembunyikan di balik klaim keberhasilan.

**AI itu jenius, manusia itu ahli.** Keahlian dalam era AI juga berarti mampu memahami tujuan, membuat keputusan, meminta bukti, memeriksa hasil, dan bertanggung jawab atas apa yang diterbitkan.

> **Simple on the outside. Solid on the inside. Scalable for the future.**
>
> **NO FAKE PASS. NO PLACEHOLDER. NO REGRESSION. NO UNNECESSARY COMPLEXITY.**
