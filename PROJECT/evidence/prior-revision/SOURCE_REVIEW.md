# Rekonsiliasi sumber dan batas peninjauan

**NEW-SRC02 dan NEW-SRC04 masih BLOCKED.** Tabel keputusan terbaru berada di evidence/revision. Hasil tahap awal pada evidence/release/source-members.csv, locale-reconciliation.csv dan source-proof.json tetap tersedia agar angka awal dapat dihitung ulang. Riwayat keputusan di evidence/rc4 tidak ditimpa.

## NEW-SRC02 · dari berkas ke materi

Keenam arsip dibandingkan dengan kunci SHA-256 asal. Pemeriksaan mencakup ukuran, jalur anggota, benturan nama, CRC dan hash anggota. Sebanyak 5.560 berkas diperiksa kembali dari hasil ekstraksi. Tabel members.csv memuat hash, sumber, keputusan sebelumnya, status saat ini, alasan, lokator ID dan EN, peran tautan dan lingkup peninjau.

| Korpus | Berkas | Keputusan yang sudah ada | Keputusan terbatas pada revisi | Masih terbuka |
| --- | ---: | ---: | ---: | ---: |
| Agent Skills | 469 | 466 | 3 | 0 |
| Awesome Nano Banana Images | 267 | 259 | 8 | 0 |
| GenMedia Creative Studio | 1.410 | 246 | 524 | 640 |
| Anthropic Interactive Tutorial | 51 | 45 | 6 | 0 |
| DAIR Prompt Engineering Guide | 1.559 | 568 | 479 | 512 |
| Jago Prompt Education | 1.804 | 1.751 | 53 | 0 |
| Total | 5.560 | 3.335 | 1.073 | 1.152 |

Keputusan terbatas mencakup berkas konfigurasi, pengujian, peran sel, pengecualian, penahanan hak, rujukan dan materi yang ditautkan. Status baseline mempertahankan keputusan sebelumnya, termasuk alias. Angka nol pada antrean berkas suatu korpus tidak membuktikan bahwa semua gagasan atau hak sudah ditinjau. Sebagian rute hanyalah usulan lokasi tinjauan. Periksa kolom link_role.

- archives.json, members-hashed.csv, spans-verified.csv dan spans.json merekam pembacaan ulang. Sebanyak 97.140 bagian diperiksa sesuai lokator dan hash, termasuk 10.128 alias yang sebelumnya ditandai. Unit dengan byte sama bisa memiliki peran berbeda. Deklarasi tambahan berada di declarations.csv. Penguraian statis mencakup 536 berkas Python dan 3.510 definisi. Terdapat 3.023 lokator deklarasi pelengkap.
- syntax.json berisi 20.770 rentang dalam 104 berkas JavaScript atau TypeScript dengan parser TypeScript 5.9.3. Salah satu berkas GEN pada assets/ffmpeg/ffmpeg-core.worker.js hanya memuat pesan Not found. Hash berkas tidak ditemukan di website. Masalah hulu masih dicatat pada antrean. Tidak ada dependensi yang diambil untuk menggantikannya.
- guide-cells.csv mencatat 279 sel di 12 notebook DAIR dan 150 sel di 7 notebook GenMedia. Peran isi dan batas yang hendak diuji dipetakan berdasarkan rangkaian sel. Sel tidak dieksekusi dan keluaran notebook tidak digunakan sebagai hasil lokal. lecture.csv mencatat 50 halaman PDF, dengan ekstraksi teks dan pemeriksaan visual sampel.
- genmedia.csv memeriksa 61 simbol pada 27 berkas. Setiap rentang dicocokkan dengan hash asal dan diberi kriteria penerapan. Rujukan modul, lab dan kasus di kedua bahasa diperiksa. Kecocokan satu simbol belum menutup berkas induk.
- member-remaining.csv memuat 27 berkas prioritas satu yang terkait latihan atau rentang simbol terpilih, 613 sumber GenMedia lainnya serta 512 berkas DAIR. Dahulukan kontrak templat, konsistensi karakter dan objek, batas tindakan, serta penilaian atas klip. Untuk tiap konsep, periksa cabang yang belum ditinjau, kaitkan contoh dengan hasil uji atau dokumentasikan alasan pengecualian. Jangan menutup berkas dari judul atau kesamaan topik.

## NEW-SRC04 · peninjauan DAIR

Acuan terdiri atas 134 halaman Inggris dan 1.099 halaman versi bahasa. Hash dipakai untuk melacak kesamaan isi persis dan pengulangan. Unit yang berbeda dibandingkan dalam konteks, termasuk contoh yang salah, batas peran, format jawaban, negasi, angka dan kondisi ketika bukti tidak cukup. Pemeriksaan aturan dan kelompok teks oleh Codex memiliki cakupan terbatas. Tidak ada persetujuan editor manusia.

| Ukuran | Jumlah |
| --- | ---: |
| Unit berbeda yang dilacak | 11.757 |
| Keputusan yang ada sebelum revisi | 2.724 |
| Antrean awal revisi | 9.033 |
| Keputusan tambahan dari aturan editorial terarah | 3.919 |
| Keputusan tambahan per hash pada contoh berpagar | 189 |
| Pemetaan tambahan per hash pada prosa | 999 |
| Masih terbuka | 3.926 |

Setiap baris tambahan menyatakan alasan pemetaan atau pengecualian pada lingkup tertentu. Keputusan yang menggolongkan rujukan model sebagai riwayat tidak memverifikasi klaim hasilnya. Larangan mengeksekusi kode yang tidak tepercaya, tanpa pemeriksaan isi, juga tidak menjadi bukti bahwa seluruh materi sudah diterapkan.

### Contoh yang memengaruhi cara menilai

| Temuan | Implikasi untuk latihan |
| --- | --- |
| Ada jawaban yang menyebut 107 genap. Dalam contoh lain, paritasnya benar tetapi jumlahnya salah. | Hitung ulang bilangan ganjil dalam deret 15, 32, 5, 13, 82, 7, 1. Hasilnya 41. Nilai jumlah dan paritas secara terpisah. Lihat PA08. |
| Bahasan empat unsur prompt dalam materi Italia muncul pada halaman dasar. | Tinjau tugas, konteks, data dan bentuk keluaran secara terpisah. Jangan mencocokkan halaman hanya dari urutannya. Lihat PA02, PA04, PA05 dan PA07. |
| Tahap pertama pencarian kutipan bisa mengembalikan hasil kosong. | Tahap jawaban tidak boleh membuat bukti pengganti. Cocokkan kutipan dan sumber sebelum penyerahan. Lihat PA11 dan PA13. |
| Uraian pergerakan kamera dapat dinilai tanpa menonton klip, sementara kelancaran gerak tidak bisa. | Pisahkan nilai brief dari pemeriksaan realisasi. Tahan skor visual hingga ada pengamatan bertanda waktu. Lihat PA35. |

### Menelusuri antrean

1. Buka dair-remaining.csv dan gunakan file, line dan digest untuk menemukan unit asal. Kolom kandidat memberi petunjuk perbandingan. Kecocokan angka atau URL dapat terjadi pada bagian yang bertentangan makna.
2. Cari semua kemunculan hash di dair-occurrences.csv. Ada 14.457 kemunculan untuk 11.757 hash di register. Sebanyak 3.926 hash terbuka muncul 4.232 kali pada 673 halaman. Pengulangan dalam sebuah halaman menghasilkan 4.182 pasangan halaman dan hash. Dari 673 halaman, 161 sudah memiliki penanganan tingkat berkas di register asal tetapi tetap bergantung pada unit yang belum tuntas.
3. Baca pasangan paragraf sebelum menerima istilah, cakupan, negasi, label, kondisi kosong atau hasil yang dilaporkan. Rekam penolakan, pengalihan, atau bukti uji pada dua bahasa. Periksa kembali seluruh alias yang terpengaruh.
4. Lacak status pada dair-units.csv, ringkasan halaman pada dair-pages.csv dan agregat pada dair.json. Pemetaan per hash yang ditambahkan ada pada qa/example-decisions.csv dan qa/passage-decisions.csv. Perubahan satu hash membatalkan asumsi pemetaan lama.

## Pengulangan lokal

Gunakan salinan kerja terpisah. Simpan enam ZIP asli sebagai KODE.zip dalam direktori masukan dan hasil ekstraksi sesuai struktur asli di folder KODE di bawah raw. Kode sumber mengikuti kolom corpus. Sumber eksternal tidak dikemas ulang. Pengujian tidak memerlukan internet. Siapkan alat uji pada mesin pemeriksa sesuai ENGINEERING.md.

~~~powershell
python -B -X utf8 qa/source_reconciliation.py raw
python -B -X utf8 qa/spans.py raw
node qa/static_inventory.cjs raw evidence/revision/code-inputs.json
python -B -X utf8 qa/lecture.py raw
python -B -X utf8 qa/dair_review.py raw
python -B -X utf8 qa/members.py raw
python -B -X utf8 qa/archive_check.py recovered-inputs
python -B -X utf8 qa/symbols.py raw
python -B -X utf8 qa/revision_checks.py
~~~

Pemeriksaan terakhir memakai pula bukti browser pada pohon situs yang sama. Bukti lengkap memerlukan masukan FINAL, RC4 dan alat QA lokal. Untuk melihat website cukup gunakan README_OWNER.md.
