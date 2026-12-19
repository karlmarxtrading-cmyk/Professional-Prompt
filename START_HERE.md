# Jago Prompt Professional Academy
## Professional Vibe Coding · Rekayasa Sistem AI / AI Systems Engineering

**GO · Paket lokal untuk peninjauan privat / Local package for private review**

### Bahasa Indonesia

Ekstrak seluruh ZIP ke direktori baru dengan jalur pendek. Buka terminal di direktori yang berisi dokumen ini. Untuk meninjau hasil yang sudah dibangun, jalankan perintah berikut.

~~~powershell
python -B -X utf8 PROJECT/tests/serve.py --port 8000
~~~

Buka [Beranda](http://127.0.0.1:8000/) lalu pilih **Rekayasa Sistem AI**, atau buka [peta belajar](http://127.0.0.1:8000/vibe-coding/systems/). Coba batalkan satu jawaban benar atau salah. Pilih Mulai belajar, buat prediksi, lalu buka Bandingkan jawaban. Ketik A25 untuk kasus usaha atau V01 untuk dasar. Tombol ID dan EN mempertahankan bagian yang sama. Aktifkan penyimpanan lokal bila ingin melanjutkan di browser ini. Untuk menghentikan pratinjau, tekan Ctrl+C.

### English

Extract everything to a new short path. From the folder containing this guide, run the same preview command. Open the [English home](http://127.0.0.1:8000/en/) and choose **AI Systems Engineering**, or visit the [learning map](http://127.0.0.1:8000/en/vibe-coding/systems/). Try cancelling a correct answer, then an incorrect one. Start the lesson, predict the outcome and compare your answer. Use A25 for entrepreneurship or V01 for fundamentals. The language switch follows the current section. Optional local storage supports progress in this browser. Stop with Ctrl+C.

### Build dan verifikasi / Build and verify

Windows 10 · Python 3.12.16 · Node 24.18.0 untuk tes tambahan / additional tests only.

Generator dan server memakai pustaka standar Python. Situs statis membuka berkas relatif melalui HTTP. Gunakan direktori keluaran baru dan kosong. Generator dapat menulis ulang berkas di lokasi tujuan. / Both generator and local server use the Python standard library. Use HTTP so that search can fetch local data. Build in a fresh directory to avoid overwriting existing work.

~~~powershell
python -B -X utf8 PROJECT/src/build.py --out rebuilt
python -B -X utf8 PROJECT/tests/serve.py --root rebuilt --port 8001
~~~

[Pratinjau build / Rebuilt preview](http://127.0.0.1:8001/) · [English](http://127.0.0.1:8001/en/)

- Arsip unduhan latihan bisa berbeda byte dengan versi Python atau kompresi lain. Periksa isi arsip. Alat tinjauan privat memeriksa hash website bawaan. / Download ZIP bytes may differ with Python and compression versions. Check their members. The private review desk is bound to the supplied website hashes.
- Untuk tinjauan dua bahasa / To use the bilingual review desk, jalankan / run `python -B -X utf8 PROJECT/qa/review.py --port 8787` lalu buka / then open [review](http://127.0.0.1:8787/_review/). Alat ini hanya untuk loopback. / Keep it local.
- Snapshot website SHA-256 · `e03a2ed871f8066e391b460d20f796fc9b44b2c449017fad9aa696c3d0fe4f63`.

### Batas publikasi / Publication boundary

Satu-satunya akar publikasi adalah **PROJECT/website/**. Jika pemilik kelak mengizinkan publikasi, gunakan isi folder ini dengan index.html pada akar dan pertahankan struktur direktori, en/, kebijakan keamanan, 404 dan konfigurasi hosting. Jangan sertakan src, qa, tests, review, evidence, dokumen atau keseluruhan ZIP. Status situs privat, noindex dan syarat izin aset tetap berlaku. Noindex tidak membatasi akses. Jangan menempatkan pratinjau privat di lokasi publik. Tidak ada perubahan live, GitHub atau Cloudflare.

The only publish root is **PROJECT/website/**. If separately authorized, the contents of that directory belong at the host root with index.html there. Preserve relative paths, en/, security policies, 404 and host configuration. Exclude project internals and this wrapper. The original private-preview posture, noindex and rights review remain in force. Noindex provides no access control. Keep private previews off public hosts. No live publication, GitHub push or Cloudflare change occurred.

### Pemulihan / Rollback

Ekstrak ZIP asal ke direktori terpisah dan gunakan website/ di sana. Jangan campur dua versi. / Extract the untouched baseline ZIP separately and select its website/ tree. Avoid mixing versions.

`HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_RELEASE_CANDIDATE_FINAL.zip`  
SHA-256 · `fae872278da0985d0f92ee8f23cd52ef452fdc7b90fb3ab16578275fb9a87365`

### Berkas utama / Key files

- [Laporan bilingual / Bilingual report](RELEASE_EVIDENCE/FINAL_REPORT.md)
- [Gerbang / Gates](RELEASE_EVIDENCE/GATE_RESULTS.csv) · [Tes / Tests](RELEASE_EVIDENCE/TEST_RESULTS.csv) · [Performa / Performance](RELEASE_EVIDENCE/PERFORMANCE.md)
- [Kurikulum / Curriculum](PROJECT_DOCUMENTATION/CURRICULUM_MAP.csv) · [Ledger](PROJECT_DOCUMENTATION/KNOWLEDGE_TRACEABILITY.csv) · [Peninjauan / Review](PROJECT_DOCUMENTATION/REVIEW.md)
- [Master asli / Original master](PROJECT_DOCUMENTATION/MASTER_KNOWLEDGE_PROFESSIONAL_VIBE_CODING.md)
- [Manifest SHA-256](RELEASE_EVIDENCE/PROJECT_FILE_MANIFEST_SHA256.txt)

Untuk rilis ini, gunakan laporan dan manifest di RELEASE_EVIDENCE. Dokumen dan hasil uji lama dalam PROJECT tetap menjadi catatan historis. / Use RELEASE_EVIDENCE for this edition. Earlier receipts, hashes, handover documents and decisions inside PROJECT describe their original versions.

