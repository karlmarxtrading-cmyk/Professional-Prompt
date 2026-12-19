# Jago Prompt Professional Academy · PRD final

## Tujuan dan pengguna

Pemula memilih hasil kerja yang ingin dicapai dan belajar menilai keluaran. Praktisi menyunting prompt, menguji konteks dan membandingkan bukti. Pengajar menelusuri alasan, batasan, latihan transfer dan rubrik. Pemimpin proyek mengarahkan agent dari kebutuhan pengguna sampai keputusan GO atau HOLD.

Prioritas pertama adalah kebenaran materi, akses setara dan kontrol yang berfungsi. Prioritas berikutnya ialah efisiensi akses, penyimpanan progres, pembelajaran bertahap dan keterlacakan. Perubahan cakupan disahkan melalui PRODUCT_OWNER_SCOPE_CHANGE.md. Versi final merupakan penyerahan privat yang bisa dibangun ulang. Penerapan ke domain publik memerlukan keputusan baru.

## Ruang lingkup yang diterima

| Kebutuhan | Kriteria keberhasilan | Bukti utama |
| --- | --- | --- |
| Kontinuitas RC4 | Semua 865 pasangan rute lama, penanda elemen, aset, proyek dan identitas sumber terjaga. Tidak ada tautan internal rusak. | NEW-BASE01–03, ENG02, laporan integritas |
| Belajar dari dasar | 25 bab lama, 444 prompt, 40 modul akademi, 34 lab dan 20 proyek tetap tersedia. Bahasa, tema, pencarian dan progres dipertahankan. | FUN01–15, LOC01–06, NEW-PED01–02 |
| Program utama | PROFESSIONAL VIBE CODING — FROM IDEA TO PRODUCTION. Satu halaman program dan 20 bab per bahasa. Seluruh isi berkas pemilik termasuk kode, enam prompt profesional, templat, studi, latihan, 20 jawaban dan glosarium dapat dijangkau. | Q07–08, MC01–MC20 |
| Keputusan berbasis bukti | 50 gerbang dapat dicari dan dinilai. PASS memerlukan bukti saat ekspor. N/A memerlukan alasan. CSV latihan ditandai PRACTICE. Simulasi tidak mengubah register produk. | G06, G25–26, G29–30, Q08 |
| Pengalaman | Akses langsung bab, progres, tabel responsif, pencarian, keadaan kosong dan pemulihan. Hanya muat skrip khusus pada rute yang memerlukannya. Tidak ada MP4 sebelum interaksi. | VIS, NEW-UX, A11Y dan NEW-PERF |
| Media dan contoh | Relevansi, pemutaran, hak, analisis, keaslian dan ketersediaan harus terbukti. Seluruh media dibekukan pada data RC4. | Q01–06, MED01–04, NEW-MED03–05 |
| Performa | LCP median beranda paling lama 2,5 detik, CLS paling tinggi 0,1, muatan awal paling besar 600 KB pada metode uji yang dibekukan. | NEW-PERF01, PERFORMANCE_REPORT.md |
| Keamanan | Tanpa layanan backend, akun atau pihak ketiga saat belajar. Isolasi bukti, kredensial, registrasi dan izin publik. | ENG03–04, NEW-SEC01, NEW-TECH03 |
| Pemulihan | CRC seluruh entri, SHA-256 setiap berkas kecuali manifes yang mengindeksnya, build dari ekstraksi bersih dan smoke kedua bahasa. | ENG11 dan NEW-TECH04 |

## Ketentuan penerimaan

ACCEPTANCE_GATES_REGISTER.csv mempertahankan inventaris 100 gerbang proyek dan status asalnya. Sebanyak 97 gerbang proyek tetap aktif. QUALITY_GATES.csv memuat delapan syarat tambahan yang berdiri sendiri. PRODUCTION_READINESS_GATES_50.csv memerinci kerangka audit dan alasan penerapan per tahap. REQUIREMENT_TRACEABILITY_MATRIX.csv menghubungkan persyaratan, bukti dan bab.

Satu kekurangan dapat muncul di beberapa kerangka. Jangan menjumlahkan ketiganya menjadi satu persentase kesiapan. Gerbang dengan bukti terbatas tidak dapat menutup keputusan yang membutuhkan persetujuan manusia. GO publik membutuhkan seluruh gerbang wajib yang berlaku lulus, hak yang jelas, persetujuan pemilik dan pengujian pada lingkungan yang disetujui. Selama itu belum terjadi, gunakan keputusan pada GO_HOLD.md.

### Revisi FINAL lokal

Lindungi seluruh 886 pasangan rute FINAL dan hash 902 berkas pada register media. Izinkan sisipan teks bilingual yang dapat diungkap tanpa ketergantungan baru. Pertahankan batasan tanpa publikasi dan tanpa media belajar tambahan. Untuk 21 latihan Atlas, uji penempatan per ID, aktivasi, jawaban, bahasa dan keterbacaan. Tautkan perubahan ke bukti dengan SOURCE_REVIEW.md, REQUIREMENT_TRACEABILITY_MATRIX.csv dan evidence/revision/diff.json. Keputusan publik tetap pada GO_HOLD.md.

### Kriteria tambahan 14 Desember 2026

Revisi ini memakai RELEASE_CANDIDATE yang diperiksa pada evidence/release8/baseline.json. FINAL_REVISI adalah riwayat masukan yang tercantum di evidence/release7/intake.json. Audit wajib menelusuri keputusan atas antrean 1.152 anggota dan 3.926 identitas lokal. Perubahan yang diterima mencakup latihan dua bahasa, perbaikan pengungkapan jawaban, pemuatan Atlas, validasi data serta perbaikan batas server lokal. Pertahankan semua alamat, rekaman sumber, 902 aset dan 20 kontrak demo. Materi praktis dapat diperbaiki dengan syarat versi asli dan perubahan tetap dapat diverifikasi. Tidak ada pengadaan media atau penerbitan.

Baca ACCEPTANCE_GATES_REGISTER.csv untuk 100 gerbang. Tiga perubahan lingkup tetap dilacak melalui PRODUCT_OWNER_SCOPE_CHANGE.md. Persetujuan manusia, izin hak dan tes pada domain publik dinilai terpisah dari pemeriksaan lokal. Jika gerbang teknis atau produk masih terbuka, nama artefak harus RELEASE_CANDIDATE.
