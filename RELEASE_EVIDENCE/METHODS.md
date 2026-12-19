# Protokol dan ruang lingkup / Method and scope

## Indonesia

Pekerjaan berlangsung di workspace terisolasi v26. Arsip asal diverifikasi saat ekstraksi dan dicocokkan dengan pohon baseline sesudah pengujian. Paket arahan pertama kali dibuka memakai Expand-Archive, kemudian diverifikasi, diekstrak ulang sesudah pemeriksaan nama dan CRC, dan dibandingkan byte demi byte. Jalur absolut di log merekam komputer pengujian. Hanya PROJECT/website yang dapat disajikan. Lihat INPUT_MANIFEST.json untuk versi dan pemilihan berkas. Angka waktu memakai jam sistem setempat UTC+7 atau UTC sesuai offset masing-masing log. Nama berkas di status M00–M09 merujuk ke RELEASE_EVIDENCE atau PROJECT_DOCUMENTATION.

Pengujian lama berasal dari versi yang terikat pada snapshot asal. Pertahankan semua skrip asal. Jalankan tes fungsional yang berlaku untuk hasil ini. Jalankan locale8 pada seluruh 886 pasangan asal karena tes tersebut mengunci jumlah 1.772. Audit tambahan mencakup 50 pasangan baru dan seluruh daftar rute. Uji meja privat versi asal mengunci indeks 886 sebagai indeks terlarang. Tes baru mempunyai pemeriksaan yang sama dengan batas 936 dan menambahkan pemeriksaan 50 pasangan baru. Server meja privat tetap memeriksa hash halaman dan rilis. Indeks aktif ada di PROJECT/evidence/systems. Catatan historis di PROJECT/evidence/final tidak mengesahkan build baru.

Periksa fungsi melalui journeys dalam mode smoke, interactions lengkap, semantics8, race8, checkpoints di Chrome, fieldwork dalam mode pilot, validate dan media. Pertahankan kegagalan lama termasuk kendala direktori laporan, timeout di mesin yang sibuk dan binary Chromium bawaan yang tidak terpasang. Ulangi memakai Chrome terpasang. Cakupan tidak termasuk semua kombinasi lintas mesin, skrip migrasi historis, tes yang memerlukan arsip eksternal, Firefox, Safari, pembaca layar atau perangkat fisik. Edge dan Chrome sama-sama berbasis Chromium. Pemeriksaan 404 di server menggunakan mekanisme asal.

Proyek memakai Python, CSS, HTML, JavaScript dan aset lokal. Tidak ada instalasi runtime tambahan, pengumpulan jawaban atau layanan baru. Pemindaian pola kredensial dan pemeriksaan kebocoran teks terlindungi dilakukan terpisah. Satu kecocokan teks terlindungi di src/data/records.json berasal dari sumber privat lama dan berkasnya identik. Tidak ada kecocokan di website/. Halaman memakai CSP lama. Tautan artikel HTTPS diaktifkan oleh pembaca. Pencarian peta hanya memuat indeks bahasa aktif setelah masukan. Status soal serta kata pencarian dapat muncul di URL lokal. Jangan memasukkan informasi rahasia. Hak media dan atribusi lama tetap berlaku. Tidak ada klaim izin baru.

## English

Work took place in isolated workspace v26. The input archive and extracted tree were verified before work. The baseline was fully rehashed after testing. The guidance archive was initially opened with Expand-Archive, then checked for safe names, CRC and byte identity and extracted again after validation. Absolute paths in logs describe the original test environment. Only PROJECT/website is served. See INPUT_MANIFEST.json for file selection and versions. Times use local UTC+7 or explicitly marked UTC. Milestone paths resolve inside RELEASE_EVIDENCE or PROJECT_DOCUMENTATION.

Original checks remain in place. The legacy locale8 assertion locks the earlier page count, so its scope is exactly the 886 preserved pairs. Additional tests cover all 50 additions and the complete registry. The original private review test locks index 886 as the first invalid record. The additional test uses 936 for the same boundary and asserts exactly 50 extra pairs. The private review tool still checks every page and release digest against its active manifest in PROJECT/evidence/systems. Original receipts in PROJECT/evidence/final are historical.

Runs include journeys in smoke mode, the complete interactions test, semantics8, race8, Chromium checkpoints, fieldwork pilot, validate and media. Initial failures include the missing report directory, host contention timeout and missing bundled browser. Retests used installed Chrome. No claim of exhaustive combination testing, past migration checks, external archive checks, Firefox, Safari, physical devices or screen reader testing. Edge and Chrome use Chromium.

No new website dependency, service or response collection. Credential patterns and protected record leakage were checked separately. An expected private record occurs only in the original unchanged source data, outside the web root. No public-output match. Existing CSP, asset licences, attribution and rights restrictions remain. Readers can follow HTTPS source links explicitly. Searching the map loads only the current language index on demand. Query and example selection appear in local URLs. Keep sensitive text out of search.

## Verifikasi mandiri / Independent rerun

Run the optional read-only check from the extracted root using Python 3.12 with lxml installed. / Pemeriksaan tambahan ini hanya membaca berkas dan memerlukan lxml.

~~~powershell
python -B -X utf8 RELEASE_EVIDENCE/verify_release.py
~~~

It verifies project and master hashes, rendered anchors, every mapped passage, internal paths, alternate language links and ledger identities. It cannot evaluate teaching quality or translation by itself. / Skrip memeriksa hash, teks, tautan dan unit. Penilaian pedagogi dan makna tetap memerlukan peninjauan.

TOOLS contains the working audit scripts for method inspection. These scripts refer to the original workspace, sibling inputs, derived intermediates, local Python Playwright, lxml, Markdown-It, Pillow, imageio-ffmpeg, Chrome, Edge, Node and axe. They are provenance records and should not be run against the release folder. For a local preview, follow START_HERE.md. No QA package is required by the website.

TOOLS menyimpan skrip untuk memeriksa cara pengujian. Skrip itu menggunakan struktur workspace audit, input asli, berkas antara dan perangkat QA setempat. Jangan menjalankannya di folder rilis. Untuk pratinjau, ikuti START_HERE.md tanpa paket QA.

### Perintah utama di workspace asal / Main commands in original workspace

~~~text
python -B archive/PROJECT/src/build.py --out archive/PROJECT/website
python verify.py review
python meaning.py
python inventory.py CANDIDATE
python learn.py CANDIDATE
python learn.py CANDIDATE edge
python browser.py CANDIDATE validate legacy
python browser.py CANDIDATE legacy
python old.py CANDIDATE semantics8 interactions race8
python further.py CANDIDATE review_systems_test checkpoints_test fieldwork_test
python further.py CANDIDATE checkpoints_test fieldwork_test
python matrix.py CANDIDATE
python lightbox.py CANDIDATE
python screens.py CANDIDATE
python keys.py CANDIDATE
python safety.py
python securefmt.py
python compare.py CANDIDATE
python compare.py CANDIDATE MC10,home,image
python confirm.py CANDIDATE
python desktop.py CANDIDATE image
python stats.py
python auditfiles.py
python bundle.py pack1
python bundle.py pack2
~~~

Matriks browser pertama menandai dua elemen gambar tanpa src dalam dialog tersembunyi. Kasus lanjutan membuka semua enam gambar, menunggu decode, memeriksa alt dan mengembalikan fokus. Hasil awal tetap tersedia. / The initial matrix flagged two empty image slots inside closed dialogs. A focused follow-up exercised all six real triggers including decode, alternative text and focus return. The original diagnostic remains intact.

