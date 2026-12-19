# Verifikasi ulang terhadap RELEASE_CANDIDATE

Bukti awal arsip ada di evidence/release8/baseline.json. CRC diperiksa saat ekstraksi, dan 9.214 hash anggota cocok. Enam arsip sumber, keputusan, pemetaan dan cakupan diperiksa kembali pada hash situs revisi. Antrean NEW-SRC02 dan NEW-SRC04 tetap nol. Bukti sumber terlebih dahulu di bawah ini menjelaskan asal keputusan. Dokumen asli ada di evidence/candidate-history/SOURCE_REVIEW.md.

# Tinjauan sumber dan penerapan kurikulum

**NEW-SRC02 dan NEW-SRC04** diselesaikan melalui tinjauan internal Codex AI. Status ini mencakup disposisi pendidikan, pengaitan dan pengecualian atas sumber yang teridentifikasi. Penerjemah manusia belum memberi persetujuan pada NEW-I18N01. Lisensi perangkat lunak tidak digunakan sebagai izin umum untuk isi media.

## Rekonsiliasi

| Objek | Cakupan akhir |
|---|---:|
| ZIP sumber yang identitas dan CRC-nya diperiksa | 6 |
| Anggota sumber | 5560 |
| Rentang struktural yang direkonstruksi | 97140 |
| Anggota dalam antrean sebelum dan sesudah | 1152 → 0 |
| Halaman Inggris dan halaman lokal DAIR | 134 dan 1099 |
| Identitas konten lokal dan seluruh posisi yang dirujuk | 11757 dan 14457 |
| Antrean identitas DAIR sebelum dan sesudah | 3926 → 0 |
| Penerapan | 47 latihan dan 118 rujukan |

**Disposisi anggota** {"technical": 745, "existing": 3254, "duplicate": 532, "irrelevant": 66, "restricted": 884, "integrated": 79}.

**Telaah GEN** {"existing": 349, "technical": 199, "restricted": 45, "irrelevant": 15, "integrated": 32}.

**Telaah tambahan DAIR** {"existing": 2685, "integrated": 82, "duplicate": 18, "irrelevant": 389, "technical": 523, "restricted": 229}.

## Cara memeriksa keputusan

1. Cari sumber pada evidence/final/source-member-ledger.csv menggunakan gabungan source dan path. Hash archive_sha256 merujuk pada arsip asal. Hash sha256 mengacu ke byte anggota. Verifikasi ulang terdapat dalam evidence/revision/archives.json dan spans-verified.csv. Salinan identik diperiksa sebagai byte, termasuk berkas kosong atau lisensi yang sama pada dua arsip. Gunakan alias_source bersama alias. Kolom licence tetap spesifik lokasi.
2. Di semantic-unit-ledger.csv, periksa locator, metode ekstraksi, simbol dan hash rentang. Jumlah 97.140 adalah rentang struktur, bukan jumlah gagasan pedagogis unik. Keputusan berkas berlaku untuk bagian struktural, sedangkan local_decisions menautkan identitas konten yang lebih rinci. Disposisi per bagian lokal mengendalikan penggunaan. Rentang yang identik tidak secara otomatis memiliki kegunaan yang identik.
3. Untuk 512 anggota DAIR dari antrean, ikuti file dan line di locale-positions.csv menuju digest di locale-review.csv. Bandingkan reference dan english_line dengan dokumen asal. Normalisasi menggabungkan spasi untuk baris biasa dan mempertahankan isi blok kode sesuai qa/dair_review.py. Kemunculan ulang ditandai dengan alamat utama. Seluruh halaman acuan memiliki catatan di evidence/release7/dairb/english.csv. Lihat alignment.csv untuk bagian A serta comparison.csv dan repetitions.csv untuk bagian B. Pemeriksaan tambahan atas contoh aritmetika, satuan, negasi dan batas klaim ada dalam fixture-checks.csv, teaching-checks.csv dan checks.csv.
4. Untuk 640 anggota GEN dari antrean, buka evidence/release7/gen/review.csv. Kolom locator dipasangkan dengan 1351 rentang dan hash pada anchors.csv. Baca keputusan substantif sebelum mengecek hasil pemrosesan otomatis. Catatan verification menjelaskan cara menguji konsep, tidak mengklaim setiap layanan atau program pihak ketiga dijalankan.
5. Di evidence/release7/concept-application.csv, periksa dua URL dari setiap rujukan dan pertanyaan aslinya di src/curriculum/fieldwork.json. Contoh B13 mengikat tinjauan lokal Jerman dengan proposisi Inggris pada L15. Penerapan mengoreksi klaim yang gagal di nol. Pada A13, catatan pembatasan justru menjelaskan mengapa hasil penelitian tidak dipakai sebagai bukti lokal. Seluruh rujukan aset dipisahkan dari izin penerbitan.

**Batas temuan** Semua keputusan dalam antrean yang teridentifikasi punya tujuan penggunaan atau alasan pengecualian. Tidak ditemukan konsep relevan terbuka pada inventaris ini. Tidak ada klaim setiap unit sintaks merupakan pelajaran terpisah atau semua kalimat lintas bahasa setara. Materi teknis, sumber historis, ilustrasi tanpa izin dan isi berisiko dapat dikecualikan. Tautan modul pada baris yang dikecualikan menjelaskan konteks penelaahan. Laporan tahap sebelumnya dengan baris OPEN tetap tersedia agar rekonsiliasi dapat diulang.

**Riwayat kustodi** FINAL_REVISI cocok dengan SHA-256 dan CRC serta 8.122 hash anggota. Enam ZIP sumber tersedia dan telah diperiksa. Berkas luar ZIP pengarahan tidak ditemukan saat penelusuran. Sebanyak 38 berkas yang diekstrak diverifikasi dari PACKAGE_SHA256 dan disalin di evidence/release7/brief. CRC pembungkus pengarahan tidak dapat diuji ulang. Lihat intake.json, brief-check.csv serta contract.csv.
