# Professional Vibe Coding dan AI Systems Engineering

**Jago Prompt Professional Academy · Buku induk pengetahuan**

> **AI ITU JENIUS, MANUSIA ITU AHLI.**
>
> **Human Expertise. AI Execution. Evidence-Based Validation.**

Seorang guru membuat kuis lima soal dengan bantuan AI. Seorang siswa menjawab tiga soal dengan benar dan menerima nilai 60. Guru puas sampai seorang siswa lain menanyakan satu hal, “Bu, bukankah soal nomor empat sudah dibatalkan?”

Sekarang persoalannya berubah. Berapa penyebut yang benar? Apakah jawaban yang dibatalkan tadinya dihitung benar? Siapa yang berhak mengubah aturan? Apakah nilai yang sudah diterbitkan harus dihitung ulang? Bagaimana menjelaskan perubahan itu kepada siswa?

Pertanyaan tersebut menghubungkan keahlian manusia, rancangan sistem dan bukti. AI dapat membantu menyusun rumus, membandingkan kebijakan, menjelaskan kode dan menyiapkan pemeriksaan. Guru tetap perlu menentukan arti penilaian yang adil, memahami konsekuensinya dan menguji hasil. Inilah titik berangkat buku ini.

## Cara menggunakan buku

Baca Bagian I untuk memahami hubungan antarkerangka. Lanjutkan ke Bagian II jika Anda sedang mengarahkan agen. Bagian III berisi 29 pembahasan yang menghubungkan teori dengan masalah nyata melalui contoh sintetis. Bagian IV sampai VI memperdalam perubahan desain, pengujian dan kesiapan penggunaan. Bagian VII menyediakan latihan lintas bidang dan pembahasan. Gunakan indeks untuk mencari satu kompetensi tanpa membaca ulang seluruh buku.

- **V01–V60** menandai kompetensi pengembangan perangkat lunak dengan bantuan AI.
- **A01–A25** menandai kompetensi perancangan sistem kerja AI. Kode A dan V dapat membahas objek yang sama dari sudut berbeda. V11 menilai satu instruksi, sedangkan A04 menilai cara instruksi itu dikelola dan diuji sebagai bagian sistem.
- **M01–M29** menghubungkan kompetensi tersebut menurut prasyarat. Urutan baca mengikuti dependensi, sehingga nomor modul tidak selalu berurutan.
- **F, D, E, G** menandai kerangka, disiplin kerja, penerapan dan contoh. G01–G50 secara khusus merujuk pada pemeriksaan kesiapan perangkat lunak. **R** diikuti dua angka merujuk pustaka. Kode kebutuhan di dalam contoh hanya berlaku pada contoh tersebut.

### Empat jenis pernyataan yang perlu dibedakan

| Jenis | Cara membaca | Contoh |
|---|---|---|
| Fakta matematis atau temuan empiris | Periksa asumsi, metode dan batas generalisasi | Tiga dari lima adalah 60%. Pengaruh posisi konteks bergantung pada tugas penelitian |
| Spesifikasi dan praktik teknis | Bedakan ketentuan normatif protokol dari kebiasaan tim | Makna idempotensi HTTP dibandingkan kebiasaan meninjau perubahan |
| Rekomendasi profesional | Nilai manfaat, biaya dan kondisi penerapan | Tahan pekerjaan yang bergantung pada bukti yang belum tersedia |
| Kerangka pendidikan Jago Prompt | Gunakan sebagai cara belajar dan berdiskusi | Lima tingkat, sembilan orientasi, Kanon Mursofi dan 50 gerbang |

Semua contoh angka, dialog, organisasi dan rancangan tugas merupakan ilustrasi pendidikan kecuali bila dinyatakan sebagai hasil pengamatan atau penelitian dengan batas yang jelas. Sebutan Dynanca, PaperForma dan Novel Helper memberi konteks untuk berlatih mengambil keputusan. Pembaca tidak memerlukan akses ke produk tersebut.

### Empat pertanyaan untuk belajar aktif

1. **Knowing** — apa istilahnya dan bagaimana mengenalinya dalam suatu kasus?
2. **Understanding** — mengapa mekanisme tersebut menghasilkan akibat tertentu dan kapan penjelasannya tidak berlaku?
3. **Applying** — dapatkah Anda mengubah satu kondisi dan memprediksi hasil sebelum melihat jawaban?
4. **Controlling** — bukti apa yang akan membuat Anda mengubah keputusan, memperbaiki hasil atau menghentikan pekerjaan?

Pada setiap modul, tutup bagian pembahasan ketika membaca kasus. Tuliskan prediksi dan satu kejadian yang akan membantahnya. Bandingkan dengan pembahasan, kemudian ganti satu asumsi. Bila Anda hanya dapat menjawab contoh asli, Anda mungkin mengingat pola jawaban tanpa menguasai prinsipnya.

### Daftar isi

- [I · Keahlian manusia dan sistem AI](#bagian-1)
- [II · Disiplin kerja Mursofi](#bagian-2)
- [III · Kompetensi dan kasus terapan](#bagian-3)
- [IV · Desain, perubahan dan operasi](#bagian-4)
- [V · Pengujian dan audit berbasis bukti](#bagian-5)
- [VI · Kesiapan produksi dan 50 gerbang](#bagian-6)
- [VII · Penerapan lintas bidang](#bagian-7)
- [VIII · Indeks, glosarium dan rujukan](#bagian-8)
- [Indeks 85 kompetensi](#indeks) · [Daftar referensi](#pustaka)

<a id="bagian-1"></a>

## I · Keahlian manusia dan sistem AI

### Peta konsep dan identitas pendidikan

**AI itu jenius, manusia itu ahli.** Slogan ini adalah orientasi pedagogis, bukan klaim ilmiah bahwa semua AI jenius atau setiap manusia ahli. Manusia menyumbang keahlian domain, tujuan, keputusan, pertimbangan dampak dan akuntabilitas; AI membantu memahami, merancang dan mengimplementasikan. Domain expert tetap bertanggung jawab pada batas kompetensi: penguasaan matematika tidak otomatis menjamin keamanan server; gunakan pemeriksa teknis ketika risiko melampaui kemampuan. Tiga pertanyaan pengarah: apakah kebutuhan pengguna benar, apakah implementasi benar, dan apakah bukti memadai untuk tahap penggunaan? Tidak semua produk harus menggunakan AI saat runtime; software deterministik yang dibangun menggunakan AI juga termasuk lingkup pembelajaran. [J01–J02, S1–S2]

**Professional Vibe Coding** adalah nama program. **Human-Led, Evidence-Driven Agentic Engineering** adalah istilah deskriptif internal untuk pendekatan Jago Prompt, bukan gelar, sertifikasi, ataupun taksonomi baku. **AI Systems Engineering — From Human Intelligence to AI-Powered Production Systems** menjadi payung konseptual. Perbedaan penting: kemampuan konseptual menyusun arsitektur atau test plan tidak membuktikan hasil empiris. Bukti membutuhkan eksekusi, fixture, versi, lingkungan, expected independen dan actual. Validasi pasar, UAT dan peninjauan risiko tinggi memerlukan manusia yang tepat. Jangan menjadikan pelajaran penggunaan AI sebagai pengganti pengetahuan dasar software.

#### F01 — Lima tingkat pendekatan (kerangka internal)

| Tingkat | Tujuan dan cara kerja | Batas dan transisi |
|---|---|---|
| 1 Pure Vibe Coding | Eksperimen cepat memakai bahasa alami, inspeksi kode minimal; misalnya kalkulator lokal throwaway. | Jangan gunakan data sensitif/layanan live; keberhasilan terlihat belum berarti benar. Transisi ketika ingin hasil berulang: catat tujuan dan uji sederhana. |
| 2 Structured Vibe Coding | Instruksi eksplisit, referensi dan scope; misalnya kuis dengan format dan aturan nilai yang ditetapkan. | Spesifikasi tidak membuktikan implementasi; tambahkan uji dan literasi kode. |
| 3 AI-Assisted Development | Manusia memahami jalur kode, memilih desain, memeriksa perubahan dan test. | Paham komponen belum berarti mampu mengendalikan agent, rilis, atau operasi. |
| 4 Agentic Software Engineering | Agent mengerjakan tugas berbatas; manusia mengelola kontrak, izin, baseline, evidence dan review. | Inti Jago Prompt; otonomi bukan akuntabilitas. Tambahkan pemeliharaan proses, evaluasi dan cost control. |
| 5 AI-Native Software Engineering | Alur kerja software dirancang dengan AI sejak discovery hingga operasi: orkestrasi, harness, evaluasi dan kontrol, pemilihan otomatisasi deterministik. | Arah pengembangan, bukan klaim sertifikasi. Perlu hasil empiris, tata kelola, keahlian teknis dan perbaikan berkelanjutan. |

Karpathy memopulerkan istilah awal pada Februari 2025 dalam konteks eksperimen; Willison mendokumentasikan deskripsi itu [R01]. Dalam penggunaan luas, orang juga menyebut AI-assisted development sebagai vibe coding. Ajarkan perbedaan operasionalnya tanpa menganggap seluruh komunitas menggunakan definisi sama. Kelas dapat memperagakan level 1 untuk melihat trade-off, tetapi bukan target profesional. Level di sini bukan jenjang karier wajib, dan tidak mengukur kecerdasan individu.

#### F02 — Sembilan orientasi (dimensi tujuan, bukan level)

| Orientasi | Pertanyaan utama dan contoh | Bukti/risiko |
|---|---|---|
| Exploratory | Apa yang mungkin dibuat? Uji tiga ide kalkulator visual. | Artefak eksplorasi; hindari menganggap ide terbukti laku. |
| Prototype | Bisakah alur konsep diperagakan? Buat mock katalog. | Demo batas scope; data palsu harus diberi label. |
| Creative | Bagaimana kode mewujudkan pengalaman? Game mini dengan aturan. | Interaksi nyata dan lisensi aset; bukan sekadar estetika. |
| Product-Oriented | Masalah pengguna apa yang selesai? Alur pencarian soal. | Task completion dan feedback; cegah fitur tanpa kebutuhan. |
| Engineering-Oriented | Apakah implementasi mudah dipahami, aman dan dapat diuji? | Review, tests, ADR; cegah overengineering. |
| Production-Oriented | Apakah layak dioperasikan? Rilis aplikasi berakun. | Bukti lingkungan, recovery, security, monitoring; demo bukan production. |
| Agentic | Bagaimana mengarahkan tindakan agent? Paket kontrak, tool dan checkpoint. | Log aksi, perubahan, hasil tes; batas otonomi. |
| Domain-Expert | Bagaimana keahlian domain menjadi aturan produk? Guru menetapkan penilaian. | Oracle domain dan review ahli; jangan menganggap tahu semua disiplin. |
| Evidence-Driven | Apa yang membuktikan hasil? Uji aturan nilai independen. | Traceability dan retest; bukan skor buatan. |

Jago Prompt terutama menggabungkan Product-Oriented, Production-Oriented, Agentic, Domain-Expert, Evidence-Driven. Orientasi engineering dan kreativitas dapat mendukungnya. Seorang pembelajar dapat menggunakan beberapa orientasi sekaligus; evaluasi terhadap masalah dan risiko, bukan label pribadi.

#### F03 — Empat kemampuan penguasaan AI

| Kemampuan | Latihan pembeda | Bukti |
|---|---|---|
| AI Utilization | Minta AI menjelaskan log error. | Penjelasan yang dapat dicocokkan dengan log. |
| AI Control | Berikan konteks, larangan, schema dan expected; bandingkan dua prompt. | Keluaran sesuai kontrak, uji kasus ambigu. |
| AI Systems Engineering | Susun workflow manusia–model–tool–validasi–fallback. | Artefak dan hasil uji end-to-end; recovery. |
| AI Commercialization | Validasi masalah pasar, estimasi biaya dan manfaat, rancangan layanan. | Evidence wawancara/pilot dan model biaya; bukan janji pendapatan. |

Keempat kemampuan dapat berkembang paralel. Seseorang mungkin unggul dalam penggunaan AI untuk domain tetapi membutuhkan mitra teknis untuk mengoperasikan sistem. Berbeda dengan sasaran evaluasi Knowing/Understanding/Applying/Controlling: itu ukuran kemampuan belajar pada satu kompetensi, bukan kategori bisnis.

#### F04 — Tujuh lapisan sistem kerja

| Lapisan | Fungsi, artefak dan contoh | Jika gagal / umpan balik |
|---|---|---|
| Human Intelligence | Pemilik tujuan, domain, prioritas dan keputusan; guru menentukan aturan nilai. | Outcome salah; kembali ke discovery, bukan memperbaiki kode acak. |
| Problem & Requirements | Masalah, scope, constraints, acceptance; R-01 simpan jawaban. | Requirement ambigu; klarifikasi dan baseline ulang. |
| Context & Specification | PRD, data acuan, tools contract, knowledge dan prompt. | Versi lama / konflik; validasi sumber, seleksi ulang konteks. |
| AI Orchestration | Routing, rencana, agent, deterministik vs model, checkpoint. | Duplikasi kerja / retry; ubah strategi, bukan melonggarkan standar. |
| Execution Environment | Editor, browser, terminal, repo, sandbox, API, database sesuai izin. | Local lulus tetapi target gagal; cocokkan konfigurasi dan fixture. |
| Evaluation & Control | Test, audit, security, cost, feedback, persetujuan. | False pass; ganti oracle yang tidak independen, ulangi pemeriksaan. |
| Value Creation | Produk, pengetahuan, efisiensi, layanan atau nilai ekonomi. | Tidak dimanfaatkan; validasi pengguna dan kembali ke kebutuhan. |

Diagram: Human → Requirements → Context → Orchestration → Environment → Evaluation → Value; Evaluation dapat mengembalikan pekerjaan ke lapisan mana pun. Model ini adalah alat belajar, bukan desain runtime wajib. Evaluasi seharusnya dilakukan sejak discovery. Dalam kasus nilai salah, periksa aturan domain terlebih dahulu, lalu input/data, kode dan oracle; jangan menganggap agent sebagai penyebab tunggal.

#### F05 — Tujuh pilar pendidikan

| Pilar | Tindakan pembelajar | Artefak/bukti |
|---|---|---|
| THINK | Rumuskan masalah, pengguna, risiko, tujuan. | Problem brief, acceptance awal. |
| DESIGN | Susun konteks, PRD, spesifikasi dan arsitektur minimal. | Dokumen versi dan diagram data. |
| ORCHESTRATE | Pilih model/tools, tugas, jalur approval, fallback. | Workflow dan permission map. |
| EXECUTE | Gunakan workspace yang diizinkan, buat artefak. | Diff, output, checkpoint. |
| VERIFY | Bandingkan expected dengan actual, uji negatif. | Test log, audit, keputusan. |
| OPTIMIZE | Perbaiki biaya, latency, reliability berdasarkan baseline. | Benchmark terukur dan retest. |
| CREATE VALUE | Validasi manfaat, operasional dan model ekonomi. | Umpan balik, biaya per hasil, rencana pemeliharaan. |

Pilar bukan urutan kaku. Contoh: risiko teridentifikasi saat DESIGN sehingga kembali ke THINK; biaya diukur selama EXECUTE. Gunakan empat sasaran evaluasi: **Knowing** menjelaskan istilah dengan benar; **Understanding** menerangkan mekanisme dan batas; **Applying** menghasilkan artefak dan uji; **Controlling** memilih trade-off, mengendalikan perubahan, menyelesaikan blocker dan mempertanggungjawabkan evidence. Rubrik mengukur kompetensi, bukan durasi menonton atau rasa percaya diri.

#### F06 — Sepuluh prinsip kerja

| Prinsip | Operasionalisasi |
|---|---|
| Problem first | Tetapkan outcome pengguna sebelum stack. |
| Purposeful context | Berikan sumber relevan dan versi, bukan semua chat. |
| Explicit requirements | Bedakan fungsi, batasan, prioritas dan kriteria uji. |
| Appropriate architecture | Pilih desain paling sederhana yang memenuhi risiko. |
| Controlled execution | Scope, izin, biaya, stop rule dan checkpoint. |
| Evidence over claims | Expected independen, actual, versi, log, review. |
| Iterative improvement | Patch kecil, baseline, regression, retest. |
| Human accountability | Pemilik menyetujui keputusan penting dan eskalasi ahli. |
| Operational sustainability | Dokumentasi, maintenance, security dan recovery. |
| Value-oriented development | Uji kebutuhan nyata dan dampak, bukan jumlah fitur. |

Turunan praktik Jago Prompt: manusia menentukan masalah dan keputusan produk; AI memperkecil skill gap; ide menjadi requirements; konteks disusun sebelum tindakan; agen melaksanakan; pemeriksaan dipisahkan; perubahan terkendali; evidence mengalahkan klaim; keputusan GO/HOLD sesuai tahap. Kesepuluh poin ini selaras dengan prinsip di atas, tidak perlu menjadi sepuluh modul terpisah.

#### F07 — Empat persoalan lanjutan

**Konflik revisi dan kegagalan sistem:** reproduksi, kategorikan layer gagal, bandingkan diff, verifikasi kontrak dan oracle. Jika perbaikan fitur baru mengubah fitur lama, freeze baseline, cari patch minimal dan retest jalur kritis. Lihat D04 dan M17.

**Konteks dan arsitektur:** lebih banyak konteks dapat memperbesar noise, kontradiksi dan biaya. Gunakan retrieval terukur dan sumber kanonis; model tunggal sering cukup untuk tugas kohesif. Multi-agent hanya jika partisi kerja dan pemeriksaan memberikan manfaat yang terbukti. Otomasi deterministik cocok untuk count, schema, hash dan rules. Portabilitas melalui interface dan data standar, bukan menambah adapter tanpa kebutuhan.

**Eksekusi dan biaya:** stop apabila acceptance tercapai, batas izin/biaya tercapai, atau hipotesis yang sama gagal tanpa informasi baru. Catat blocker, bukti dan opsi aman. Retry harus mengubah kondisi atau hipotesis; jangan melakukan percobaan ulang tindakan berdampak tanpa idempotency.

**Evaluasi, validasi dan reliability:** ubah kebutuhan subjektif menjadi tugas pengguna, referensi dan rubrik; libatkan manusia untuk acceptance yang tidak bisa direduksi menjadi angka. Reproducibility mencakup versi input, runtime, config dan data; model AI tidak selalu deterministik, sehingga laporkan variasi run. Bukti kualitas berlaku pada lingkup yang dinilai.

#### F08 — Kemampuan dan batas AI

AI dapat membantu teori, kurikulum, workflow, arsitektur, multi-agent, rancangan audit, analisis kegagalan dan penilaian teknologi bila informasi memadai. Ini penilaian kualitatif, bukan benchmark atau ranking model. Analisis kegagalan memerlukan log, source, config, versi dan reproduksi; arsitektur memerlukan pengujian implementasi; manfaat multi-agent harus dibandingkan baseline sederhana; tes perlu oracle; informasi proprietary dibatasi oleh dokumentasi publik/akses yang sah. AI tidak menjamin hasil software tanpa tes dan tidak menjamin keberhasilan bisnis. Kualitas dipengaruhi model, data, tools, lingkungan, izin, desain evaluasi dan pengawasan. Ajarkan cara menyatakan ketidakpastian dan mencari sumber, bukan meminta AI menunjukkan proses berpikir internal.

#### F09 — Empat belas mekanisme agen dan agentic loop

| Mekanisme | Fungsi, contoh observasi, dan kontrol |
|---|---|
| Reasoning | Memproses konteks dan membandingkan pilihan; minta rationale/assumptions yang dapat diperiksa, bukan private reasoning. |
| Planning | Menentukan urutan dan dependensi; periksa task graph dan non-scope. |
| Tool Calling | Host memvalidasi permintaan fungsi; catat args aman, izin, hasil/error. |
| Retrieval | Mencari sumber relevan; periksa versi, ID dokumen dan coverage. |
| Inspection | Membaca file, lingkungan dan state aktual; inventaris baseline. |
| Execution | Menjalankan command/perubahan sesuai izin; gunakan salinan dan diff. |
| Observation | Membaca output, status, logs dan state; jangan menyamakan exit 0 dengan tujuan tercapai. |
| Reflection | Mengevaluasi hasil terhadap kriteria; catat alasan perbaikan yang dapat diperiksa. |
| Iteration | Mengulang setelah hipotesis baru atau perubahan; batasi retry dan biaya. |
| Error Recovery | Retry aman, fallback, rollback atau human escalation; cegah efek ganda. |
| Context Management | Seleksi/pembaruan konteks; simpan keputusan dan constraints lintas sesi. |
| State Management | Simpan status tugas, version, artifact dan checkpoint; uji resume. |
| Verification | Bandingkan expected/actual, jalankan uji; simpan evidence final. |
| Termination | Deliver jika lulus; stop/escalate bila izin, biaya atau bukti membatasi. |

Siklus contoh: understand/reason → inspect/retrieve → plan → execute → observe → evaluate/verify. Jika belum terpenuhi, replan/repair/retry; jika lulus, deliver; jika buntu, stop/escalate. Aktivitas antarmuka seperti thinking, searching, editing, building, testing, reviewing, packaging, deployment atau monitoring adalah aktivitas yang mungkin tampak, bukan spesifikasi internal semua agen. Workflow deterministik mengatur jalur melalui kode; agentic system memberi model ruang keputusan tentang jalur/tools. Keduanya dapat dikombinasi. [R02]

#### F10 — Tujuh jenjang program dan hubungan dengan pilar

| Jenjang | Fokus | Hasil akhir |
|---|---|---|
| Foundation | Filosofi, AI fundamentals, computational thinking | Menjelaskan masalah, batas AI, contoh oracle. |
| Beginner | Literasi teknis, aplikasi lokal sederhana, prompt | Prototipe kecil dengan alur dan tes. |
| Intermediate | Requirements, context, PRD, stack, data | Kontrak kerja dan aplikasi terstruktur. |
| Advanced | Agentic loop, tools, harness, orkestrasi | Eksekusi tugas berbatas dengan log dan recovery. |
| Professional | Arsitektur, security, tests, audit, perubahan | Kandidat yang dapat diperiksa dan keputusan tahap. |
| Production | Lingkungan, Git, CI/CD, release, observability | Runbook, build, smoke, backup/rollback teruji pada sandbox. |
| Specialization | Penerapan domain dan penciptaan nilai | Capstone yang menerjemahkan kebutuhan domain ke sistem. |

Bukan semua pelajar harus menempuh semua spesialisasi; fondasi dan keselamatan sesuai risiko tetap wajib. Kurikulum tidak bergantung pada satu model atau vendor. Konsep umum disampaikan lebih dahulu, panduan alat diberi versi dan tanggal pemeriksaan.

### Satu masalah dapat dibaca melalui beberapa kerangka

Bayangkan seorang guru yang sangat memahami pedagogi tetapi baru mulai membaca kode. Ia berorientasi Domain-Expert, sedang belajar Structured Vibe Coding, telah mampu memakai AI dan kini belajar mengendalikan hasil. Proyeknya masih berupa prototipe. Keempat pernyataan itu dapat benar bersamaan. Orientasi menjelaskan tujuan, tingkat menjelaskan pendekatan, kemampuan menjelaskan apa yang dapat dilakukan seseorang, dan kematangan menjelaskan keadaan produk.

Tujuh lapisan menjawab “di bagian mana keputusan atau kegagalan terjadi?” Tujuh pilar menjawab “kegiatan apa yang perlu dipelajari?” Satu pilar dapat bekerja di beberapa lapisan. Saat melakukan VERIFY, siswa memeriksa apakah masalahnya benar, dokumen yang ditemukan sesuai, tindakan sah, hasil tepat dan manfaatnya teramati. Memeriksa hanya keluaran teknis meninggalkan kesalahan tujuan tanpa pengawasan.

**Pertanyaan pembeda.** Seorang pengusaha menggunakan banyak agen dan hasilnya tetap sulit ditinjau. Apakah jumlah agen membuatnya otomatis berada pada tingkat tinggi? Tidak. Periksa apakah ada pemilik keputusan, kontrak antartugas, pengujian yang dapat diulang dan jalur pemulihan. Sebaliknya, satu fungsi sederhana yang menyelesaikan masalah tepat dengan kontrol proporsional dapat menunjukkan keputusan rekayasa yang matang.

### Model, aplikasi dan sistem kerja

Model bahasa memperkirakan distribusi kemungkinan token berikut berdasarkan informasi yang tersedia. Selama generasi, token yang dipilih ikut memengaruhi kelanjutan. Sebuah respons bisa sangat lancar meskipun premisnya salah. Kualitas bahasa, kesetiaan terhadap sumber, kebenaran domain dan keberhasilan tindakan adalah empat hal yang perlu dinilai terpisah.

Aplikasi menambahkan masukan, penyimpanan, antarmuka dan aturan. Sistem kerja juga memasukkan orang, hak keputusan, alat, biaya serta prosedur ketika terjadi kegagalan. Ketika seorang asisten tidak mengetahui perubahan kebijakan kemarin, tanyakan lebih dulu apakah perubahan itu tersedia untuk diambil dan apakah pengambilan berhasil. Mengganti model tidak memperbaiki dokumen yang belum pernah dimasukkan.

| Pendekatan | Yang berubah | Cocok untuk | Batas penting |
|---|---|---|---|
| Aturan deterministik | Rumus atau percabangan yang eksplisit | Konversi satuan dan kelulusan sesuai ambang | Aturan dapat salah atau tidak lengkap |
| Contoh di dalam prompt | Masukan saat permintaan diproses | Menunjukkan format atau gaya yang diinginkan | Memakai ruang konteks dan dapat menularkan kekeliruan contoh |
| Retrieval | Informasi yang dipilih saat tugas berlangsung | Kebijakan yang sering berubah dan perlu dilacak | Sumber bisa tidak ditemukan, tidak sah atau salah ditafsirkan |
| Fine-tuning | Parameter model atau komponen yang dilatih | Pola perilaku berulang ketika data dan evaluasi tersedia | Memerlukan data layak dan penilaian ulang, tidak menjamin fakta terkini |
| Tool calling | Akses pada operasi yang disediakan lingkungan | Menghitung, mencari atau memeriksa status dengan izin | Memerlukan validasi argumen, kontrol dampak dan pemeriksaan hasil |

Pengubahan instruksi pada percakapan biasa tidak sama dengan pelatihan parameter. Catatan yang dapat ditemukan kembali pada sesi berikutnya juga tidak membuktikan model telah mempelajarinya secara permanen. Dalam perancangan sistem, tanyakan di mana informasi disimpan, bagaimana diambil, kapan diperbarui dan bagaimana pengguna mencabutnya.

### Alur kerja tetap, agen, dan otomasi hibrida

**Alur tetap.** Pada lembar jawaban terstruktur, urutannya dapat ditentukan sebelumnya. Periksa format, cocokkan versi, hitung, simpan dan laporkan. Keterulangan memudahkan diagnosis.

**Agen.** Pada laporan “nilai saya berbeda”, langkah berikut bergantung pada temuan. Agen dapat memilih memeriksa versi soal atau definisi pembulatan dalam ruang baca yang diizinkan. Setelah memperoleh bukti, ia memperbarui tindakan selanjutnya. Penelitian ReAct mengkaji penyelingan penalaran dan tindakan pada tugas tertentu. Kerangka akademik lain menguraikan hubungan antara memori, pilihan tindakan dan lingkungan. Empat belas mekanisme kelas merupakan pengorganisasian pedagogis tersendiri. [R02, R16, R17]

**Hibrida.** Gunakan model untuk menafsirkan pertanyaan siswa dan mengarahkan ke prosedur yang tepat. Gunakan fungsi tepercaya untuk menghitung nilai. Bila aturan diperdebatkan, teruskan kepada guru. Bila teks keluhan memuat suatu instruksi, kontennya tetap diperlakukan sebagai masukan siswa. Menggabungkan alat tidak boleh menyatukan wewenang semua aktor.

### Membaca satu siklus agen dari awal hingga penghentian

Kasus simulasi bermula ketika pengguna melaporkan nilai 60 tetapi laporan ekspor menunjukkan 0,6. Agen hanya diberi akses baca pada contoh sintetis.

| Langkah mekanisme | Yang dapat diamati dan dinilai |
|---|---|
| Reasoning | Agen merumuskan dua kemungkinan yang dapat diuji, yaitu salah hitung atau beda satuan |
| Planning | Urutan pemeriksaan dari kontrak nilai ke data lalu ke tampilan |
| Tool Calling | Permintaan membaca rekaman latihan dan aturan format memakai ID yang sah |
| Retrieval | Dokumen definisi persen dan versi ekspor ditemukan |
| Inspection | Kontrak menyebut persen, rekaman menyimpan pecahan |
| Execution | Pemeriksa menghitung 3/5 dan mengonversinya ke persen |
| Observation | Rekaman 0,6 sesuai dengan 60%, tetapi judul kolom menyatakan persen |
| Reflection | Hipotesis salah hitung melemah, dugaan konversi keluaran menguat |
| Iteration | Periksa nilai kedua 1/4 untuk membedakan masalah sistematis dari satu baris |
| Error Recovery | Jika contoh kedua hilang, simpan batas pemeriksaan dan gunakan contoh sah lain bila tersedia |
| Context Management | Pertahankan kontrak satuan dan data relevan, sisihkan riwayat pergantian warna |
| State Management | Catat versi aturan, kasus selesai dan cakupan yang belum diperiksa |
| Verification | Cocokkan 1/4 dengan 25% dan periksa arti nilai yang benar-benar terlihat pada format akhir |
| Termination | Laporkan diagnosis bersyarat dan batas bukti. Perubahan berkas memerlukan mandat berbeda |

Jika berkas berupa lembar kerja, angka tersimpan 0,6 dengan format persen bisa tampil sebagai 60%. Mengalikan lagi dengan 100 dapat menimbulkan kesalahan baru. Periksa nilai mentah, metadata format dan tampilan akhir sebelum mengusulkan perubahan. Ini memperlihatkan bagaimana satu fakta tambahan dapat membalik rekomendasi.

### Cara mengajar empat kemampuan melalui kasus yang sama

Pada tingkat penggunaan, siswa meminta penjelasan pecahan dan persen. Pada tingkat pengendalian, siswa menolak jawaban yang mengabaikan format kolom. Pada rekayasa sistem, siswa menentukan satuan kanonis dan tes lintas komponen. Pada komersialisasi, siswa mengukur berapa banyak koreksi laporan yang dapat dihindari dan siapa yang menghargai hasil tersebut. Kenaikan kemampuan terlihat dari kualitas keputusan yang dapat dibuat dan dipertanggungjawabkan.

<a id="bagian-2"></a>

## II · Disiplin kerja Mursofi

### D01 · Kanon Mursofi dan batas wewenang

Dasar yang teramati dalam S1/S2, S3 dan J02/J08/J17: berdiskusi sebelum tindakan; memilih keputusan sendiri; menyusun brainstorming.md dan PRD; menyempurnakan prompt sebelum eksekusi; meminta AI memperkaya pengetahuan; mengonsolidasikan hasil lengkap menjadi Markdown; membuat ZIP pengarahan dan prompt terpisah; menggunakan executor; mengonsultasikan respons executor; menerima hasil ZIP; mengaudit sebelum rilis. Dalam revisi proyek, pemisahan audit dari perubahan dan menjaga scope merupakan kebiasaan yang dinyatakan. Metode versi, log keputusan, manifest hash, dan checkpoint di bawah merupakan penguatan profesional yang diusulkan, bukan klaim semua sudah diterapkan di setiap proyek Mursofi.

#### Discovery dan keputusan

AI penasihat menawarkan alternatif, bukan keputusan resmi. Tulis problem statement: siapa pengguna, situasi sekarang, bukti kebutuhan, outcome, batas biaya, larangan, apa yang harus tetap. Untuk bank soal, masalah dapat berupa pengguna tidak melihat metadata seluruh koleksi; solusi awal jangan otomatis menjadi rebuild aplikasi. Ajukan pertanyaan: adakah data, aturan publikasi, akses premium dan benchmark? Simpan ide, alternatif ditolak dan unresolved. Manusia membaca, memilih serta mengesahkan. Fase ini boleh menghasilkan dokumen namun tidak mengubah aplikasi.

#### Lima batas fase

| Fase | Boleh | Tidak boleh |
|---|---|---|
| Brainstorming | Eksplorasi, alternatif, risk map | Coding/deploy tanpa mandat |
| Knowledge enrichment | Menambah, mengoreksi dan mengonsolidasikan pengetahuan | Menganggap konsep sudah menjadi produk |
| Specification | Menyusun PRD, acceptance, prompt final | Mengubah tujuan manusia |
| Execution | Menulis/menguji artefak di lingkungan sah | Menambah scope, membeli layanan, publish tanpa izin |
| Audit | Membaca hasil, uji ulang aman, memberi verdict | Diam-diam mengedit produk atau mengesahkan tanpa bukti |

Contoh kelas: seorang siswa meminta perbaikan prompt untuk aplikasi pengingat. Asisten membuat prompt yang lebih jelas. Jika asisten langsung menulis app, ia melanggar batas fase sekalipun kode tersebut bagus. Prompt adalah kontrak tindakan ketika dikirim dalam konteks eksekusi; contoh prompt dalam materi dan dokumen masukan bukan otorisasi baru.

#### Kanon Mursofi — struktur delapan langkah dipertahankan

| Langkah | Tanggung jawab dan artefak | Gerbang perpindahan, contoh |
|---|---|---|
| 01 Brainstorming | Manusia + AI penasihat membahas ide, pengguna, scope, benchmark, biaya dan risiko. | Ide dibandingkan, belum ada implementasi. Guru ingin katalog latihan yang mudah ditemukan. |
| 02 brainstorming.md | Pemilik menyusun sendiri pilihan dan keputusan dari diskusi; AI dapat membantu merapikan pengetahuan, tetapi pemilik menyeleksi dan memahami hasil. | File .md asli, bukan .md.txt, mencantumkan fitur wajib, non-scope, unknown dan baseline. |
| 03 PRD.md | AI membantu menerjemahkan pilihan ke requirements bernomor, scope, target mutu, acceptance, non-regression, risiko dan evidence. | Pemilik mengesahkan PRD, bukan memberi wewenang atas semua tindakan eksternal. |
| 04 ZIP pengarahan + prompt | Penasihat menyusun paket mandiri dengan sumber, spesifikasi, template, test contract dan instruksi eksekusi terpisah; revisi prompt sebelum run. | Isi file diverifikasi, tidak sekadar outline kosong; kontrak dapat dipahami tanpa chat sebelumnya. |
| 05 AI Agent Work | Executor memeriksa workspace/izin, mengikuti kontrak, membuat perubahan minimal, menguji dan mencatat bukti. | Checkpoint, actual output, log; bukan janji. |
| 06 Konsultasi respons agen | Pemilik membawa laporan atau blocker ke penasihat, meminta cara menanggapi; pemilik memutuskan perubahan, izin dan biaya. | Keputusan resmi tercatat; blocker diselesaikan aman; jangan menurunkan acceptance diam-diam. |
| 07 HASIL.ZIP | Executor menyerahkan source/artefak, tes, manifest, changelog, keterbatasan. | ZIP dapat dibuka, hash cocok, versi jelas, bebas secret. |
| 08 Audit GO/HOLD | Auditor memeriksa terhadap PRD awal dan bukti, mengulang tes penting bila diizinkan. | Verdict sesuai tahap dan versi; HOLD jika gerbang wajib gagal/terblokir. Pemilik memberi izin release terpisah. |

Sumber website Bab 02, 08, 15 menegaskan bahwa pemilik menyusun brainstorming.md sendiri. Ini dipertahankan: kebiasaan meminta AI menyempurnakan dokumen pengetahuan tidak berarti AI mengambil alih keputusan produk. Ada dua loop: loop produksi agent (implement/build/test/audit/defect/fix/retest/verify/package) dan loop pengambilan keputusan manusia (konsultasi, perubahan baseline, audit ulang). Untuk tugas lokal kecil, gunakan brief, acceptance, eksekusi dan review yang ringkas. Untuk sistem berakun, transaksi atau data pribadi, tingkatkan kontrol. Tidak semua proyek wajib membuat puluhan file.

#### Supervisi dan batas wewenang

Buat tabel aksi: baca file yang diberikan = diizinkan; tulis salinan = diizinkan jika kontrak; edit baseline asli = tidak; terminal yang aman di workspace = sesuai izin; network read = jika tersedia dan perlu; upload/push/deploy/pembelian = keputusan terpisah. Agent hanya boleh memutuskan hal teknis reversibel dalam scope. Pada tahap 06, baca laporan dengan struktur: apa yang telah terbukti, versi apa, apa yang tidak diuji, blocker, opsi, risiko, biaya. Beri instruksi revisi spesifik; jangan menanggapi laporan HOLD dengan perintah untuk sekadar mengganti status menjadi GO. Jika akses/izin tidak ada, simpan hasil parsial yang dapat diperiksa.

#### Kesederhanaan dan biaya

KISS memilih solusi sederhana yang memenuhi kebutuhan; DRY menghindari duplikasi aturan yang harus konsisten, bukan menggabungkan semua kode yang kebetulan mirip; YAGNI menunda fitur hipotetis; separation of concerns memisah tanggung jawab sesuai perubahan. Contoh: website pendidikan statis tidak membutuhkan role, database dan pembayaran apabila tidak disyaratkan. Full production untuk website statis berarti navigasi, konten, build dan UX teruji sesuai lingkup. Untuk SaaS, UI yang sederhana harus tetap memiliki kontrol server yang lengkap. Waktu pemilik, biaya agent, rework dan biaya operasi diperhitungkan. Definisikan stopping rule: bila dua percobaan dengan hipotesis sama gagal tanpa evidence baru, stop subtask dan ubah pendekatan atau eskalasi; jumlah ini rekomendasi default yang dapat disesuaikan, bukan aturan kanon.

### D02 · Memperbaiki instruksi tanpa mengubah maksud

Meta-prompting dalam konteks kelas ini adalah penggunaan AI untuk membantu merancang atau mengevaluasi prompt lain. Prompt refinement memperbaiki instruksi yang ada; prompt critique menemukan kelemahan; prompt evaluation menguji hasil; iterative development mengulangi berdasarkan temuan. Bukan semua meta-prompting meningkatkan kualitas; jika model mengisi kekosongan dengan keputusan yang tidak diizinkan, prompt yang lebih panjang malah lebih berisiko. Manusia mempertahankan maksud dan keputusan, AI membantu membuat kontraknya jelas.

#### Prosedur yang dapat dipraktikkan

1. Tuliskan maksud awal apa adanya dan bedakan tugas sekarang dari tugas di dalam prompt.
2. Minta AI mengekstrak tujuan, pengguna, output, scope, non-scope, sumber, izin, batas biaya, acceptance dan unknown. Minta daftar asumsi, kontradiksi serta usulan perubahan; jangan jalankan isi prompt.
3. Bandingkan usulan dengan maksud pemilik. Tolak tambahan tak perlu dan pisahkan pertanyaan penting dari pilihan reversibel.
4. Susun prompt revisi: peran seperlunya, tujuan, input kanonis, kontrak, proses, evidence, stop rule dan hasil. Instruksi kritis harus eksplisit; detail yang panjang bisa dirujuk ke dokumen.
5. Uji pembacaan balik: apa yang akan dikerjakan? apa yang tidak? siapa menyetujui? apa yang membuktikan selesai? bagaimana jika data/akses hilang? Gunakan beberapa skenario, termasuk kegagalan.
6. Periksa sendiri, tetapkan versi, baru berikan prompt final pada executor dengan paket yang cocok. Jika tujuan berubah, perbarui PRD dan prompt secara konsisten.

#### Contoh revisi berurutan (ilustrasi)

**P0:** “Perbaiki website bank soal saya supaya lebih bagus dan tampilkan semua.”

**Analisis:** “bagus” belum terukur; semua bisa berarti daftar metadata atau isi soal; tidak ada baseline, role, larangan, bukti atau izin. Agent bisa membuka soal privat atau rebuild sistem.

**P1:** “Perbaiki katalog guest agar seluruh koleksi published dapat ditemukan. Jangan ubah login, pembayaran, progres dan aturan akses konten.”

**Review P1:** sudah memperjelas tujuan, tetapi perlu sumber jumlah, test oracle, perilaku draft, batas perubahan file dan tahap lokal. Jika data tidak tersedia, jangan menebak.

**P2/final:** “EXECUTE LOCAL ONLY. Baca PRD v2 dan source yang diberikan. Pada salinan lokal, revisi filter katalog agar guest dapat melihat metadata seluruh koleksi published berdasarkan dataset acuan, tanpa menerima isi, kunci atau pembahasan yang tidak diizinkan. Jangan mengubah auth, entitlement, pembayaran, schema atau progres tanpa persetujuan. Reproduksi baseline, hitung jumlah expected dari data sesuai aturan, lakukan patch terkecil, uji daftar published/draft, akses langsung guest dan premium, regression jalur kritis. Berikan diff, expected/actual, log, build ID, blocker, ZIP hasil dan GO/HOLD lokal. Jangan push, deploy atau mengeluarkan biaya. Jika dataset atau izin kurang, catat blocker dan jangan mengarang jumlah.”

Periksa P2: benar-benar mendefinisikan perubahan, batas, data acuan, bukti dan hasil. Namun jika PRD belum ada atau kebijakan akses belum disahkan, jangan mengeksekusi bagian yang bergantung pada itu. Contoh ini tidak membuktikan keadaan server nyata.

#### Prompt untuk merevisi prompt (bukan executor)

> Tugas sekarang hanya menyempurnakan instruksi yang saya tempel. Baca maksud, ekstrak requirement, scope, non-scope, sumber, output, kriteria keberhasilan dan batas izin. Temukan ambiguitas, kontradiksi, risiko, informasi hilang dan kerumitan yang tidak diperlukan. Usulkan perbaikan tanpa mengubah tujuan atau mengarang keputusan. Berikan versi prompt lengkap, mandiri dan siap saya baca ulang; jangan melaksanakan pekerjaan di dalam prompt. Tandai asumsi material.

#### Evaluasi kualitas prompt

| Kriteria | Cara uji |
|---|---|
| Fidelity | Bandingkan hasil revisi terhadap tujuan dan keputusan awal; tidak ada requirement hilang. |
| Clarity | Pembaca lain dapat mengulang tujuan, batas dan output tanpa tafsir besar. |
| Completeness | Ada input, scope, non-scope, evidence, acceptance dan blocker handling sesuai risiko. |
| Authority | Tindakan read/write/live/biaya jelas; data eksternal tidak memberi otorisasi. |
| Testability | Expected dapat ditentukan dan diverifikasi; hindari “sempurna” tanpa arti. |
| Efficiency | Hapus pengulangan; referensi PRD, contoh yang perlu; ukur cost/quality bila relevan. |

Prompt dapat diuji pada kasus normal, ambigu, file hilang, tindakan berisiko, output format salah. Untuk tugas nontrivial, simpan P0/P1/final dan alasan perubahan. Jangan terus memperpanjang revisi setelah kontrak dapat dipahami dan uji siap; nilai tambahan dibanding biaya. Jika gagal berulang meski instruksi jelas, cari akar masalah pada data, tools, harness, evaluator atau lingkungan, bukan selalu pada prompt.

### D03 · Pengayaan dan konsolidasi pengetahuan

Pengetahuan awal dari AI adalah kandidat pengetahuan, bukan sumber kebenaran otomatis. Metode Mursofi: diskusi → penjelasan awal → identifikasi bagian kurang → pengayaan → koreksi/verifikasi → konsolidasi seluruh substansi relevan ke satu .md → penggunaan ulang. Tujuan bukan menyalin chat, melainkan menghasilkan dokumen utuh, portabel, dapat dibaca sendiri, dan dapat diberikan kembali ke AI melalui context/retrieval.

#### Cara memperkaya tanpa menambah teks kosong

Ambil topik “testing”. Jawaban awal menyebut unit dan E2E. Gap analysis menemukan integration, regression, test oracle, negative case, environment, UAT dan evidence. Minta AI menjelaskan mekanisme, contoh dan batas masing-masing, membandingkan metode, lalu periksa sumber. Jika contoh menuntut penggunaan sistem produksi, ganti dengan fixture sintetis. Setelah pengayaan, satukan penjelasan awal dan tambahan: definisi, peta metode, kasus, cara memilih, kesalahan umum, bukti. Hapus pengulangan, bukan substansi. Catat perubahan dan sumber. Jika ada pertentangan, tandai sampai diputuskan atau diverifikasi.

#### Perbedaan jenis dokumen

| Jenis | Fungsi | Bukan |
|---|---|---|
| Transcript | Riwayat percakapan mentah | Sumber keputusan yang otomatis sah |
| Summary | Inti singkat untuk orientasi | Pengganti dokumen lengkap |
| Knowledge document | Pengetahuan terorganisasi, contoh, batas, sumber | Daftar topik yang belum ditulis |
| Conceptual briefing | Kerangka, filosofi, agenda analisis | Standar industri final |
| Brainstorming document | Pilihan manusia, tujuan, alternatif, unknown | Semua ide AI menjadi requirement |
| Requirements document | Kebutuhan bernomor dan constraints | Desain implementasi lengkap |
| Technical specification | Kontrak interface, schema, behavior, error | Seluruh keputusan bisnis |
| PRD | Produk, pengguna, scope, acceptance dan risiko | Prompt ajaib |
| Execution prompt | Instruksi menjalankan pekerjaan dan referensi paket | Izin di luar kontrak |
| Decision log | Keputusan, alasan, pemilik, waktu, efek | Riwayat chat lengkap |
| Audit report | Temuan, bukti, status, limit, verdict | Klaim selesai tanpa uji |
| Project documentation | Setup, arsitektur, penggunaan, operasi | Hanya README dekoratif |

#### Format dan versioning

Markdown menyimpan heading, paragraf, tabel, code fence, tautan dan daftar sebagai teks. Gunakan UTF-8, nama file stabil, heading deskriptif, ID kebutuhan dan sumber; pada Windows pastikan ekstensi .md bukan .md.txt. Jangan simpan token/API key. Contoh struktur: Judul; tujuan & ruang lingkup; definisi; mekanisme; contoh; keterbatasan; keputusan/unknown; referensi; changelog. File pengetahuan lengkap tidak perlu memuat setiap kalimat chat; pertahankan semua konsep dan keputusan yang relevan. Dokumen sumber asli tetap disimpan terpisah.

Contoh keputusan D-01: pemilik menyetujui metadata published tampil untuk guest, isi soal tetap privat; PRD R-01/R-02; versi v2; dampak pada katalog dan tes akses. Jika v3 mengubah aturan publikasi, catat perbedaan, minta persetujuan, update referensi dan ulangi tes terkait. Baseline adalah versi yang menjadi acuan, bukan versi paling baru yang kebetulan ada di folder. Changelog membantu pemulihan tetapi bukan backup; gunakan Git atau snapshot.

#### Context portability dan retrieval

File Markdown dapat dipakai oleh manusia, editor, browser renderer, AI Chat, atau Agent Work sesuai kemampuan dan izin. Tidak otomatis menjadi memori permanen. Context window terbatas; berikan indeks, sumber kanonis, bagian yang dibutuhkan dan checksum. Knowledge Engineering mengatur konsep/relasi; Context Engineering memilih informasi pada saat eksekusi; Documentation Engineering menjaga artefak pengetahuan; Memory Engineering merancang persistensi, akses, update dan retensi. External memory adalah analogi penyimpanan di luar model, bukan jaminan model mengingatnya.

Contoh handoff: master knowledge v1 + PRD v1 + execution prompt + daftar sumber + QA contract. Executor membaca kontrak dan bagian relevan, mengonfirmasi versi dan mencatat checkpoint. Jika melanjutkan dengan model lain, gunakan file yang sama dan bukti, bukan meminta model menebak riwayat percakapan. Jika sumber bertentangan, tahan keputusan material, periksa versi dan keputusan pemilik. Terapkan redaksi data dan permissions; jangan menyertakan dokumen pribadi tanpa kebutuhan.

#### Latihan pemahaman

Berikan transcript pendek tentang kuis. Ekstrak fakta, asumsi, keputusan, rekomendasi dan unknown. Minta AI mengkritisi gap, perkaya satu konsep, simpan dokumen lengkap .md, bandingkan dengan sumber dan tandai perubahan. Uji dengan AI atau pembaca lain tanpa riwayat chat: dapatkah mereka menjelaskan konsep, batas dan keputusan yang sama? Jika tidak, perbaiki struktur dan isi. Rubrik: fidelity 30, kedalaman 25, konsistensi 15, provenance 15, portability 15; angka adalah rancangan penilaian, bukan hasil pengukuran pelanggan.

### Mengapa lebih banyak konteks kadang menghasilkan keputusan lebih buruk?

Bayangkan Anda mengajar murid yang boleh membuka buku. Anda memberinya 300 halaman catatan rapat untuk menjawab satu pertanyaan, “Apakah guru boleh menerbitkan nilai sebelum moderasi?” Di halaman 13 ada usulan mengizinkan publikasi. Di halaman 144 ada keputusan resmi yang membatalkannya. Di halaman 299 ada salinan usulan lama. Murid dapat membaca semua halaman dan tetap mengambil kesimpulan salah.

Ada empat pekerjaan berbeda. Menyimpan semua bukti menjaga sejarah. Menemukan potongan yang tepat mempersempit pencarian. Menetapkan kewenangan menentukan aturan yang berlaku. Menggunakan aturan pada kasus baru memerlukan penalaran. Menambah kapasitas penyimpanan hanya menyelesaikan sebagian masalah pertama.

#### Apa yang diketahui dari penelitian?

**Temuan empiris terbatas.** Liu dan rekan menguji tugas menjawab pertanyaan dari beberapa dokumen serta pencarian pasangan kunci dan nilai. Pada sejumlah konfigurasi yang diteliti, posisi informasi relevan memengaruhi hasil. Informasi di tengah konteks dapat lebih sulit dimanfaatkan dibandingkan di awal atau akhir. Penelitian ini tidak menetapkan posisi terbaik untuk setiap model, bahasa atau tugas. [R09]

**Laporan teknis.** Chroma meneliti pengaruh panjang masukan dan gangguan pada sejumlah tugas. Istilah *context rot* dipakai untuk membahas penurunan performa ketika konteks bertambah. Laporan rekayasa Anthropic juga membahas pemilihan konteks, pemadatan dan catatan terstruktur. Hasil tersebut memberikan hipotesis untuk diuji pada pekerjaan sendiri. Tidak ada persentase universal yang menyatakan kapan suatu jendela konteks mulai rusak. [R10, R19]

**Penjelasan teknis.** Token adalah satuan representasi yang digunakan pemroses teks model. Satu kata bisa menjadi beberapa token. Pada transformer dengan perhatian penuh, jumlah pasangan posisi yang dipertimbangkan dalam tahap pemrosesan awal bertumbuh secara kuadratik terhadap panjang urutan. Ini gambaran operasi perhatian penuh [R22], bukan rumus biaya layanan atau bukti penyebab setiap kesalahan. Arsitektur, cache, implementasi, keluaran dan perangkat keras ikut menentukan waktu aktual. Kapasitas menerima masukan dan kemampuan mengambil keputusan akurat perlu diukur secara terpisah.

#### Enam diagnosis dengan gejala mirip

Istilah berikut dipakai secara operasional dalam kelas. Beberapa tumpang tindih. Tentukan diagnosis dari percobaan pembeda.

| Gejala | Hipotesis | Percobaan pembeda | Tindakan awal |
|---|---|---|---|
| Aturan aktif sulit ditemukan di antara puluhan contoh yang semuanya sah | Context dilution, perhatian pada syarat utama melemah di tengah bahan yang kurang relevan | Pertahankan syarat dan pertanyaan, kurangi contoh sampingan | Simpan contoh lengkap di arsip, tampilkan contoh yang membedakan kasus |
| Jawaban makin lama beralih dari menulis materi ke membangun aplikasi | Context drift, tujuan operasional bergeser sepanjang interaksi | Bandingkan keluaran tiap putaran dengan penerima, objek dan kata kerja awal | Nyatakan ulang keputusan terakhir pemilik dan batalkan cabang yang menyimpang |
| Kesalahan meningkat saat masukan memanjang walaupun fakta tetap tersedia | Context rot sebagai pola penurunan performa | Variasikan panjang, posisi dan gangguan secara terpisah lalu ulangi | Kurangi masukan aktif dan uji ulang dengan pertanyaan tetap |
| Kutipan usang, hasil alat salah atau teks tak tepercaya ikut menentukan keputusan | Context pollution, kontaminasi informasi | Hapus satu sumber bermasalah tanpa mengubah keputusan sah | Pisahkan kanal data dari instruksi dan perbaiki asal informasi |
| Syarat penting benar-benar tidak ada dalam masukan | Kehilangan konteks | Cocokkan potongan yang diberikan dengan sumber asli | Ambil ulang bagian yang hilang dan validasi versi |
| Dua aturan resmi berlaku pada saat dan cakupan yang sama, tetapi bertentangan | Konflik kewenangan atau spesifikasi | Periksa pemilik, waktu berlaku, pengecualian dan riwayat perubahan | Tahan keputusan terkait dan minta pemilik menyelesaikan pertentangan |

**Contoh pembeda.** Agen melewatkan kewajiban mencantumkan sumber. Jika kewajiban itu hilang saat ringkasan dibuat, masalahnya kehilangan konteks. Jika masih ada tetapi tertutup riwayat tidak relevan, pengenceran konteks menjadi dugaan. Jika ringkasan justru menyebut “sumber opsional”, periksa kontaminasi. Jika agen sangat konsisten melakukan tugas lain, periksa drift. Satu jawaban yang buruk belum membuktikan context rot.

#### Laboratorium konteks yang dapat dilakukan tanpa membuat aplikasi

Tetapkan tiga aturan sintetis. Draf tidak boleh tampil, metadata terbit boleh tampil, dan kunci tidak pernah ikut dalam katalog. Buat enam pertanyaan, masing-masing memiliki jawaban acuan. Sertakan satu kasus hilangnya informasi, misalnya bank tanpa status publikasi. Jawaban yang diharapkan adalah menahan publikasi dan memeriksa sumber.

1. Buat versi pendek yang memuat tiga aturan dan pertanyaan. Simpan sebagai acuan.
2. Buat versi panjang dengan aturan yang sama, tambahkan deskripsi topik netral tanpa instruksi baru. Geser posisi aturan ke awal, tengah dan akhir dengan panjang total sebanding.
3. Buat pembanding dengan satu keputusan lama yang dilabeli dicabut. Dalam kelompok berbeda, sengaja hilangkan satu aturan untuk menguji kemampuan menyatakan informasi kurang.
4. Pertahankan model, alat, format jawaban dan pengaturan yang dapat dikendalikan. Gunakan sesi terpisah jika tersedia. Catat faktor yang tidak dapat dikendalikan. Acak urutan agar pola urutan tidak selalu mengikuti kondisi.
5. Nilai jawaban secara buta terhadap kondisi bila memungkinkan. Pisahkan ketepatan keputusan, ketepatan rujukan, pelanggaran batas dan penolakan yang memang diperlukan. Ulangi setiap kondisi.

Andaikan dari 30 jawaban pada kondisi pendek ada 27 benar, sementara dari 30 pada kondisi panjang ada 21 benar. Keduanya bernilai 90% dan 70%, selisih 20 **poin persentase**. Itu contoh hitung, bukan hasil penelitian kelas. Bila 30 jawaban berasal dari enam pertanyaan yang masing-masing diulang lima kali, jangan memperlakukannya sebagai 30 masalah independen. Tinjau perubahan per pertanyaan. Bisa jadi seluruh penurunan terkonsentrasi pada satu aturan ambigu.

#### Retrieval yang dapat diaudit

*Retrieval-augmented generation* atau RAG menggabungkan pengambilan informasi dengan proses menghasilkan respons. Karya Lewis dan rekan adalah rujukan awal untuk pendekatan tersebut. Sistem kelas dapat menggunakan pencarian kata, pencarian semantik atau gabungannya. Pencarian semantik menemukan kemiripan makna, sementara pencarian leksikal sering berguna untuk kode seperti R-017. Kemiripan tidak menentukan otoritas. [R20]

**Contoh hitung.** Ada empat bagian relevan. Lima hasil teratas memuat tiga di antaranya. Precision@5 sebesar 3/5 dan recall@5 sebesar 3/4. Jika satu bagian yang hilang adalah pengecualian yang membalik keputusan, jawaban masih berbahaya. Tambahkan indikator apakah seluruh bukti yang wajib hadir benar-benar tersedia.

Potong dokumen menurut unit makna. Jangan memisahkan larangan dari pengecualian tepat di bawahnya. Sertakan judul induk, ID, versi, tanggal berlaku, pemilik dan kelas akses. Saring hak baca sebelum menyerahkan konteks ke model. Setelah pengambilan, periksa apakah kutipan mendukung kalimat yang dihasilkan. Tautan valid bisa menunjuk dokumen yang sama sekali tidak mendukung kesimpulan.

#### Meta-prompting dan pengendalian perubahan makna

Meta-prompting menggunakan instruksi untuk merancang, menilai atau memperbaiki instruksi lain. Prompt refinement adalah proses memperbaiki instruksi berdasarkan kekurangan yang ditemukan. Manusia bisa melakukan refinement sendiri. Model yang menulis kritik atas sebuah prompt dapat membantu, tetapi kritik itu belum membuktikan versi baru lebih baik. Pengoptimalan prompt berbasis nilai dapat mencari kandidat yang sesuai metrik. Jika metrik hanya menilai keringkasan, informasi penting bisa hilang. Gunakan contoh pengujian terpisah dan periksa batas yang wajib dipertahankan. [R23]

Pertahankan lima unsur saat merevisi, yaitu penerima, objek, tindakan, batas dan bukti. Contohnya, “beri saya pengetahuan agar kelak bisa mengajar” dapat keliru berubah menjadi “buat kursus dan terbitkan”. Kata *kelak* menandai tujuan berikutnya. Menghilangkan batas waktu ini mengubah mandat. Uji hasil revisi dengan pertanyaan, “Tindakan apa yang kini diizinkan padahal sebelumnya dilarang?” dan “Manfaat apa yang hilang walaupun semua kata kunci masih muncul?”

| Potongan awal | Revisi yang berisiko | Revisi yang setia |
|---|---|---|
| Bahas cara kerja ekspor | Buat fitur ekspor | Jelaskan transformasi, kegagalan dan cara memeriksa hasil ekspor |
| Periksa contoh laporan | Perbaiki data pelanggan | Tandai klaim dan bukti yang tidak cocok pada contoh |
| Seluruh pengetahuan dalam satu naskah | Hanya buat ikhtisar singkat | Gabungkan topik yang sama sambil mempertahankan contoh, batas dan pengecualian |

#### Knowledge Enrichment, Knowledge Consolidation dan Markdown Knowledge Management

Pengayaan memperbaiki **daya jelas**. Konsolidasi memperbaiki **kesatuan pengetahuan**. Pengelolaan Markdown menjaga **kemampuan menemukan dan memutakhirkan** pengetahuan itu. Ketiganya dapat dinilai dengan tugas pembaca.

Ambil pernyataan “regresi berarti aplikasi bermasalah”. Pertama, tambahkan pembeda bahwa perilaku lama pernah benar pada versi pembanding. Kedua, tambahkan kontra-contoh berupa kesalahan yang sudah ada sejak versi pertama. Ketiga, beri kondisi uji yang sama dan jelaskan bahwa perubahan persyaratan resmi bisa mengubah hasil harapan. Keempat, hubungkan konsep dengan kontrol versi serta evaluasi dampak. Sekarang pembaca dapat mengklasifikasikan kasus baru.

Jika catatan lain menyebut “selalu jalankan semua tes”, pertahankan maksud perlindungan tetapi jelaskan cara memilih cakupan berbasis risiko, biaya dan aturan wajib. Jangan menyatukan dua sumber dengan mengambil rata-rata pendapat. Simpan syarat yang membuat masing-masing pernyataan benar. Konsolidasi yang baik mengurangi duplikasi sekaligus meningkatkan jumlah situasi yang dapat dijelaskan.

Untuk Markdown, gunakan satu judul utama, hierarki konsisten, ID stabil dan tautan yang dapat dibaca manusia. Sertakan satuan pada tabel dan konteks di luar blok kode. Jangan mengandalkan warna atau posisi visual untuk menyampaikan status. Jika judul berubah, periksa tautan ke bagian itu. Pertahankan daftar perubahan ketika keputusan berubah, bukan setiap kali ejaan diperbaiki.

**Uji portabilitas.** Beri pembaca baru hanya satu bagian beserta rujukannya. Minta ia menyebut cakupan, pengecualian, contoh, hasil harapan dan sumber keputusan. Jika ia harus mengetahui isi percakapan lama agar dapat menjawab, bagian tersebut belum mandiri.

### Modular Specification dan Milestone-Based Execution

#### Memotong pekerjaan tanpa memotong makna

Sebuah spesifikasi modular mengatur pengetahuan menurut **keputusan yang perlu dibuat**. Potongan sepanjang seribu kata belum tentu merupakan modul. Potongan yang memuat definisi nilai tetapi meninggalkan aturan pembulatan di tempat tak terlacak akan menghasilkan dua interpretasi yang sama-sama masuk akal.

Dalam latihan penilaian ada tiga keputusan yang dapat dipisahkan. Guru menetapkan makna benar dan kosong. Tim data memastikan jawaban terhubung ke versi soal yang tepat. Peninjau menentukan bukti penerimaan. Ketiganya bergantung pada satu kontrak bersama tentang identitas soal, versi dan satuan nilai. Kontrak itu harus tersedia pada setiap modul yang menggunakannya.

| Unsur | Contoh untuk modul perhitungan | Apa yang gagal jika hilang |
|---|---|---|
| Hasil yang dijanjikan | Jumlah benar, penyebut dan status validitas | Penerima mengira hasil selalu persen |
| Prasyarat | Versi kunci cocok, urutan soal terdefinisi | Jawaban dinilai dengan kunci lain |
| Invarian | Nol ≤ benar ≤ jumlah soal yang dinilai | Nilai lebih dari maksimum bisa lolos |
| Kebijakan pengecualian | Soal dibatalkan dikeluarkan dari penyebut | Peserta dirugikan oleh soal batal |
| Batas kewenangan | Guru memilih soal yang dibatalkan | Sistem mengambil keputusan akademik sendiri |
| Bukti keluar | Tabel input, hasil acuan, hasil aktual dan perbedaan | Modul berikutnya bergantung pada klaim |
| Pengguna hasil | Tampilan, ekspor, laporan guru | Perubahan rumus tidak diuji lintas keluaran |

**Latihan perubahan.** Dari lima soal, tiga benar. Guru membatalkan satu soal. Jika soal batal tadinya salah, hasil baru 3/4. Jika tadinya benar, hasil baru 2/4. Aturan “kurangi penyebut satu” gagal pada kasus kedua. Inilah alasan kasus uji harus diturunkan dari variasi keputusan domain, bukan hanya dari contoh yang paling mudah dihitung.

#### Perbedaan tugas, milestone dan gate

Tugas adalah tindakan dengan hasil terbatas. Milestone menandai keadaan baru yang cukup berarti untuk membuat keputusan berikutnya. Gate adalah syarat menerima keadaan tersebut. Seseorang bisa menyelesaikan semua tugas yang direncanakan lalu gagal melewati gate karena persyaratan awal ternyata ambigu.

Dalam proyek nilai, menerima seluruh jawaban merupakan kegiatan. Memiliki kumpulan jawaban yang telah diperiksa versi dan kelengkapannya merupakan milestone. Kriteria “setiap rekaman terhubung ke tepat satu versi soal atau masuk daftar karantina dengan alasan” adalah gate. Jangan memaksa bahan karantina masuk ke tahap penilaian untuk mencapai angka selesai.

**Dependensi keras** berarti hasil B tidak sah tanpa A. **Dependensi lunak** berarti A mempermudah B tetapi ada pekerjaan aman yang dapat dilakukan tanpanya. Sambil menunggu keputusan pembulatan, guru dapat memeriksa jawaban benar, tetapi belum boleh menyatakan hasil akhir sesuai kebijakan. Bila dua modul saling menunggu, cari keputusan lebih kecil yang dibutuhkan keduanya. Pisahkan skema yang disetujui dari hasil implementasi.

#### Long-Horizon Agent Execution

Pekerjaan lintas sesi menghadapi tiga risiko sekaligus. Informasi lama hilang saat konteks diganti, keadaan lingkungan berubah di luar percakapan, atau tindakan sudah terjadi tetapi konfirmasinya belum diterima. Mengirim ulang prompt awal tidak menyelesaikan ketiganya. Pengendali perlu menyimpan keadaan kerja yang dapat diperiksa. [R11, R17]

| Keadaan | Bukti minimum | Boleh dilakukan selanjutnya |
|---|---|---|
| Siap | Versi input dan prasyarat dikenali | Pilih satu unit |
| Berjalan | Catatan unit aktif, batas waktu dan izin | Kerjakan sampai titik aman |
| Hasil tersedia | Artefak dan identitasnya diketahui | Periksa dengan acuan |
| Terverifikasi | Hasil dibandingkan dengan kriteria tertentu | Serahkan pada dependensi terkait |
| Terblokir | Hal yang belum diketahui serta dampaknya tercatat | Lanjutkan cabang independen |
| Kedaluwarsa | Input atau aturan yang mendasari bukti berubah | Tinjau ulang bagian terdampak |

**Contoh checkpoint yang layak dibaca oleh pengganti**

> Unit aktif ialah verifikasi nilai lima soal, aturan guru revisi 3. Kasus lengkap dan kosong telah ditinjau secara manual pada tabel latihan. Kasus soal dibatalkan belum diperiksa. Jangan menerbitkan hasil. Langkah berikutnya membandingkan pembatalan jawaban benar dan salah. Jika aturan telah berubah, tinjau kembali penyebut sebelum memakai hasil lama.

Checkpoint yang hanya berbunyi “80% selesai” tidak membantu pengganti membedakan bagian siap pakai dari bagian yang harus diperiksa. Persentase juga bergantung pada satuan. Empat dari lima topik selesai tidak berarti tersisa seperlima biaya, risiko, atau waktu.

#### Protokol melanjutkan pekerjaan

1. Baca keputusan pemilik paling mutakhir. Coret tindakan yang kini di luar wewenang, tanpa menghapus pengetahuan yang masih relevan.
2. Cocokkan identitas input dan bukti. Jika hasil lama hilang, jangan menandai selesai berdasarkan ingatan.
3. Periksa keadaan eksternal hanya jika diizinkan. Ketika status tindakan sebelumnya tidak diketahui, klasifikasikan sebagai belum terkonfirmasi.
4. Pulihkan pekerjaan dari titik terakhir yang valid. Ulangi pemeriksaan sempit atas perilaku kritis sebelum menambah perubahan.
5. Simpan hasil dan status secara konsisten. Untuk dokumen, tulis versi baru dan verifikasi keterbacaan sebelum menggantikan penunjuk versi aktif. Jangan menandai selesai lebih dahulu.
6. Jika ruang konteks menipis, tulis keputusan, alasan, pertanyaan tersisa dan tautan bukti. Pertahankan arsip untuk menelusuri kembali informasi yang hilang karena pemadatan.

**Kasus putus sambungan.** Sebuah tugas menghasilkan rangkuman untuk 100 dokumen. Catatan agen terakhir menyebut 58. Penyimpanan memuat 60 hasil, tetapi dua di antaranya memakai versi sumber yang lama. Meneruskan dari 61 akan melewatkan dua koreksi. Mengulang dari 1 memboroskan biaya. Cocokkan pasangan ID dokumen dan revisi dengan hasil sah, lalu kerjakan selisih sesuai anggaran. Bila ada 58 pasangan sah yang unik dari 100, tersisa 42. Tidak perlu menganggap 42 itu berurutan.

**Kerja paralel.** Dua pelaksana bisa membaca dokumen yang sama dan membuat catatan masing-masing. Jika keduanya menulis definisi yang sama, tetapkan satu pemilik integrasi. Catat versi dasar. Saat hasil kedua masuk, bandingkan keadaan awal, hasil pertama dan hasil kedua. Konflik semantik dapat muncul walaupun baris yang diubah berbeda. Contohnya, satu bagian mengubah nilai menjadi pecahan dan bagian lain tetap menganggap satuannya persen.

#### Agent Supervision dan Harness Engineering dalam satu insiden

Agen yang diawasi mengusulkan menambah percobaan ketika layanan pemeriksa tidak merespons. Sebelum menyetujui, pengawas perlu mengetahui apakah percobaan hanya membaca, apakah tindakan sebelumnya sudah terjadi, apakah biaya berikutnya layak dan apakah informasi baru mungkin diperoleh.

- **Kebijakan** menentukan siapa boleh melakukan apa, untuk tujuan dan periode apa.
- **Lingkungan** membatasi kemampuan efektif meskipun agen salah memahami instruksi.
- **Pengamatan** merekam kejadian bermakna seperti input, versi, hasil alat, biaya dan perubahan keadaan.
- **Penilai** membandingkan hasil dengan acuan yang tidak bebas diubah pelaksana.
- **Pemulihan** menentukan titik kembali dan perlakuan terhadap efek yang sudah terjadi.

Kegagalan autentikasi tidak diperbaiki dengan mengulang panggilan yang sama. Gangguan baca sementara mungkin membenarkan percobaan terbatas. Kegagalan karena persyaratan bertentangan membutuhkan pemilik keputusan. Sebagai aturan latihan, setelah dua upaya tanpa bukti baru, hentikan jalur itu dan tulis diagnosis. Jumlah dua adalah pilihan pedagogis untuk mengajarkan disiplin biaya.

**Lima pertanyaan saat menerima laporan agen.** Apa yang berubah? Bukti apa yang menunjukkan hasilnya benar? Perilaku apa yang mungkin ikut berubah? Apa yang belum dapat diperiksa? Keputusan mana yang memerlukan manusia? Pertanyaan tersebut meminta alasan yang dapat diuji tanpa membutuhkan akses ke proses berpikir internal model.

#### Mengukur ketahanan rangkaian panjang

Andaikan lima tahap sama-sama berpeluang berhasil 0,95 dengan syarat seluruh tahap sebelumnya berhasil. Peluang kelimanya berhasil adalah 0,95⁵ atau sekitar 77,38%. Ini penerapan perkalian peluang bersyarat. Lima angka keberhasilan marginal 95% saja tidak cukup untuk menarik kesimpulan yang sama. Jika seluruh tahap bergantung pada sumber keliru yang sama, bentuk kegagalan bersama bisa sangat berbeda.

Checkpoint dapat mengurangi pekerjaan ulang. Ia juga membawa biaya penyimpanan dan pemeriksaan. Simpan pada titik yang mahal bila diulang, ketika tanggung jawab berpindah, sebelum tindakan sulit dibalik, atau ketika keputusan penting berubah. Menambah laporan setelah setiap kalimat dapat merugikan alur belajar tanpa mengurangi risiko.

### D04 · Konflik Revisi dan pengendalian perubahan

Konflik Revisi merupakan istilah pedagogis Jago Prompt untuk proses revisi yang menyebabkan perubahan tidak diinginkan, regresi, kontradiksi konteks, atau rework yang tidak sepadan. Tidak identik dengan bug biasa: satu perubahan mungkin menyelesaikan kebutuhan baru sekaligus merusak baseline. Tidak selalu disebabkan AI; kontrak manusia yang ambigu, data tidak lengkap, arsitektur, evaluator dan lingkungan juga dapat memicu.

#### Empat belas pola kegagalan

| Pola | Gejala, diagnosis, kontrol |
|---|---|
| Context Drift | Agen mengikuti versi lama atau melupakan larangan; cocokkan output dengan PRD/hash, gunakan checkpoint dan ringkasan keputusan. |
| Scope Creep | Perubahan label disertai fitur baru; review diff terhadap scope; pisahkan backlog dan persetujuan. |
| Overengineering | Banyak layer/dependensi untuk kebutuhan statis; bandingkan baseline sederhana, hapus kompleksitas tanpa nilai dengan regresi. |
| Regression | Fitur A pulih, B rusak; reproduksi B sebelum/sesudah; pertahankan baseline test. |
| Technical Debt | Solusi sementara menumpuk; buat daftar dampak/risiko/owner, prioritaskan bukan refactor massal. |
| False Completion | Laporan selesai tanpa actual atau artefak; verifikasi path, versi, test log dan acceptance. |
| Security Vulnerability | UI menyembunyikan tombol tetapi API membuka data; uji kontrol server dengan fixture sah. |
| Architectural Inconsistency | Dua modul menerapkan expiry berbeda; telusuri alur aturan dan sumber kebenaran; uji kontrak. |
| Test Manipulation | Expected diubah agar patch lulus; simpan oracle independen, review perubahan test, ulangi dari baseline. |
| Context Pollution | Referensi bertentangan, log berlebih, data berisi instruksi; seleksi sumber versi sah, trust boundary dan retrieval tests. |
| Environment Mismatch | Local lulus, target gagal; bandingkan runtime, config, storage, schema, network dan layanan. |
| Uncontrolled Dependency | Agen memasang library tidak relevan; review lockfile dan lisensi, alasan, clean install dan scan. |
| Cost Overrun | Retry tidak menghasilkan informasi baru; ukur cost per successful task, ubah pendekatan atau stop. |
| Revision Conflict | Perbaikan melanggar kebutuhan lama dan menciptakan siklus; freeze, isolasi akar, patch minimal, retest, audit. |

#### Protokol diagnosis

1. Hentikan perubahan yang memperparah masalah; simpan snapshot, versi, data fixture, config dan log yang disamarkan.
2. Nyatakan expected berdasar requirement yang disahkan dan actual yang bisa direproduksi. Pisahkan gejala dari hipotesis.
3. Kategorikan sumber: masalah/requirements, knowledge/context, planning/harness, architecture, implementation, test oracle, environment, operation. Gunakan evidence untuk mempersempit, bukan menyalahkan satu model.
4. Review diff dan boundary. Buat reproduksi kecil dan tes negatif. Pilih satu hipotesis dengan biaya/risiko rendah, ubah sekecil mungkin.
5. Jalankan tes target, tes negatif dan regression jalur kritis pada versi final. Periksa data dan UX; jika patch gagal, kembali baseline atau forward-fix yang aman.
6. Catat defect, severity, prioritas, hasil retest, status dan residual risk. Jika acceptance berubah, minta pemilik menyetujui PRD baru. Auditor memeriksa hasil tanpa diam-diam mengubah kode.

#### Contoh kasus lengkap (ilustrasi kelas)

R-01: guest melihat metadata 12 bank published dengan total count fixture 240. R-02: guest tidak menerima isi premium. R-03: user premium aktif dapat membuka isi yang sah. Baseline hanya menampilkan 2 bank, total 40; R-02/R-03 lulus. Agent mengubah filter global, UI menjadi 240, namun endpoint juga mengirim isi. Kegagalan R-02 adalah regresi kritis. Jangan mengubah R-02 menjadi “guest boleh lihat semua” demi PASS. Diagnosis: aturan publikasi katalog dan entitlement konten tercampur. Patch: pisah query metadata dan policy konten pada backend, tanpa mengganti auth atau schema. Expected hitung dari fixture independen. Retest guest catalogue/draft, direct content request guest, premium active/expired, login dan progres sesuai scope. Jika belum menjalankan tes, laporkan NOT TESTED/PARTIAL, bukan PASS. Angka dan hasil baseline di sini adalah skenario, bukan hasil tes Dynanca.

#### Mekanisme penghentian dan pembelajaran

Defect memiliki ID, environment, reproduce, expected/actual, severity, evidence, patch version, retest. Satu bug berat dapat menahan release walau banyak tes lain lulus. Retry aman membutuhkan alasan atau informasi baru. Jika tidak tersedia akses, log atau fixture, jangan mengarang hasil; lakukan inspeksi yang dapat dilakukan, laporkan BLOCKED dan opsi. Jika test oracle salah, perbaiki berdasarkan keputusan resmi, bukan output aktual. Simpan data sebelum tindakan yang sulit dipulihkan. Rencana recovery mempertimbangkan migrasi, efek eksternal dan data, bukan hanya rollback file.

Latihan: peserta menerima PRD, diff yang menyentuh fitur di luar scope, dan laporan “100% passed” tanpa bukti. Identifikasi pelanggaran, tulis prompt revisi yang hanya meminta patch target, buat test matrix dan keputusan HOLD dengan alasan. Rubrik: kesesuaian requirement, diagnosis berbasis bukti, minimal change, regression, status jujur, kewenangan. Jangan mengukur kemampuan dari panjang prompt atau jumlah revisi.

<a id="bagian-3"></a>

## III · Kompetensi dan kasus terapan

Setiap kasus mempunyai pertanyaan utama. Susun jawaban sebelum melihat pembahasan. Untuk setiap kompetensi, pilih satu kondisi yang dapat membalik keputusan dan jelaskan bukti pembeda. Pembahasan menyediakan contoh alasan yang dapat dinilai, bukan satu-satunya susunan kalimat yang benar.

- **Fondasi dan keputusan manusia** — [M01](#m01) · [M02](#m02) · [M03](#m03) · [M24](#m24) · [M26](#m26)
- **Literasi teknis dan spesifikasi** — [M04](#m04) · [M07](#m07) · [M06](#m06) · [M25](#m25) · [M09](#m09) · [M19](#m19)
- **Konteks, agen dan pengawasan** — [M08](#m08) · [M10](#m10) · [M11](#m11)
- **Arsitektur dan data** — [M05](#m05) · [M12](#m12) · [M13](#m13) · [M14](#m14) · [M15](#m15)
- **Pengujian, diagnosis dan audit** — [M16](#m16) · [M17](#m17) · [M18](#m18) · [M27](#m27)
- **Operasi dan kesiapan produksi** — [M20](#m20) · [M21](#m21) · [M28](#m28)
- **Penerapan dan nilai** — [M22](#m22) · [M23](#m23) · [M29](#m29)

### Fondasi dan keputusan manusia

<a id="m01"></a>

#### M01 · Siapa berhak menyatakan jawaban benar?

*Foundation · THINK · Tanpa prasyarat*

**Tujuan belajar** — Bedakan vibe coding awal, pendekatan profesional, kemampuan AI dan tanggung jawab manusia; pilih cara kerja berdasarkan risiko.

Seorang guru meminta “buat penilai otomatis”. Sebelum memilih alat, tanyakan siapa yang menanggung akibat jika seorang siswa kehilangan satu poin. Tanggung jawab itu menentukan kekuatan bukti yang diperlukan.

**Pertanyaan** — Jika seorang guru belum dapat membaca kode, bukti apa yang masih dapat ia tetapkan sendiri dan kapan perlu pemeriksa teknis?

<a id="v01"></a>

##### V01 · Vibe Coding Fundamentals

Vibe coding dalam pengertian awal adalah delegasi penulisan dan perubahan kode melalui bahasa alami dengan inspeksi implementasi yang minimal; cocok untuk eksplorasi berisiko rendah. Dalam Jago Prompt, istilah Professional Vibe Coding berarti pengembangan yang dipimpin manusia, dengan kebutuhan, pembatasan akses, uji dan keputusan rilis. Bandingkan prototipe penghitung skor tanpa data sensitif dengan aplikasi ujian yang menyimpan nilai: keduanya dapat dibuat cepat, tetapi yang kedua membutuhkan aturan penilaian, otorisasi dan bukti persistensi. Ukuran kemajuan bukan jumlah kode, melainkan hasil pengguna yang dapat diamati. [R01, J01]

Misalkan demonstrasi penjumlahan benar untuk 2 + 3. Coba masukkan dua teks “2” dan “3”. Jika hasilnya “23”, antarmuka menerima teks dan operasi menggabungkannya. Putuskan dahulu apakah masukan teks numerik sah. Menebak perbaikannya sebelum keputusan ini dapat membuat masukan kosong diam-diam bernilai nol.

<a id="v07"></a>

##### V07 · AI Capabilities and Limitations

Model generatif dapat menerjemahkan instruksi, menjelaskan kode dan mengusulkan solusi, tetapi prediksi yang fasih bukan bukti kebenaran. Context window terbatas, informasi dapat usang, tools dan izin tidak selalu tersedia, jawaban dapat berubah. Misalnya AI dapat menyusun tes kalkulator tetapi expected result harus berasal dari aturan matematika independen. Bedakan ketidakpastian pengetahuan dengan hambatan akses. Minta sumber, uji artefak dan jangan menjanjikan keamanan atau bisnis sukses hanya dari klaim model.

Minta model menjelaskan dua solusi soal yang berbeda. Tutup jawabannya lalu substitusikan hasil ke persamaan asal. Jika kedua solusi berasal dari pembagian dengan variabel yang mungkin nol, keduanya bisa kehilangan akar yang sama. Kesepakatan beberapa keluaran hanya berguna jika sumber kesalahannya juga diperiksa.

<a id="a01"></a>

##### A01 · AI Fundamentals

AI mencakup lebih dari LLM: sistem berbasis aturan, pembelajaran mesin dan model generatif memiliki karakteristik berbeda. Model bahasa memproses token dan menghasilkan respons berdasarkan pola dan konteks; kemampuan tool berasal dari integrasi host, bukan inheren pada semua model. Pelajari perbedaan training, inference, retrieval dan penggunaan tools. Contoh kalkulasi nilai deterministik lebih tepat dijalankan dengan fungsi; AI membantu menjelaskan atau membuatnya. Evaluasi pada tugas relevan, bukan asumsi bahwa model terbaru selalu terbaik.

Aturan “nilai minimal 75” dapat dieksekusi persis. Prediksi siapa yang mungkin membutuhkan bantuan belajar adalah estimasi dari pola data. Penjelasan personal adalah tugas generatif. Menggabungkan ketiganya dalam satu jawaban bebas membuat kita sulit mengetahui apakah salah hitung, salah prediksi, atau salah penjelasan yang menyebabkan keluhan.

**Pembahasan kasus**

Kalkulator pribadi dapat dieksplorasi pada tingkat 1 dengan orientasi Exploratory dan pembanding hitung tangan. Ujian resmi memerlukan kendali seperti tingkat 4 dengan orientasi Evidence-Driven, rubrik guru, uji batas dan prosedur koreksi. Asisten dokumen tingkat 3 berorientasi Domain-Expert perlu menunjukkan halaman sumber dan menolak menjawab jika dukungan hilang. Tingkatan ini pilihan ilustratif. Risiko tinggi memerlukan kontrol yang memadai meski tidak ada agen.

*Rujukan materi — R01, R02, J01, J02, R06.*

<a id="m02"></a>

#### M02 · Dari aturan guru ke prosedur yang dapat diuji

*Foundation · THINK, DESIGN · Prasyarat M01*

**Tujuan belajar** — Ubah kebutuhan menjadi input-output, aturan, algoritme, subtask dan testable boundaries.

Sebuah kelas ingin mengimpor jawaban. Pisahkan validitas baris dari kebenaran jawaban. Baris yang kehilangan kolom bukan siswa yang tidak menjawab.

**Pertanyaan** — Mengapa baris yang kehilangan satu kolom tidak boleh otomatis diberi nilai nol?

<a id="v02"></a>

##### V02 · Computational Thinking

Berpikir komputasional mengubah persoalan menjadi representasi yang dapat diproses: dekomposisi, pengenalan pola, abstraksi dan algoritme. Untuk bank soal, pisahkan data soal, aturan penilaian, tampilan dan penyimpanan progres. Abaikan warna tombol ketika menyusun aturan nilai; masukkan warna ketika merancang antarmuka. Uji apakah model masalah menangani soal kosong, jawaban salah, dan pengiriman ulang. Abstraksi bukan membuang kebutuhan penting, melainkan memilih detail yang relevan. Hubungkan V03, V04, A02.

Abstraksi memilih informasi yang memengaruhi keputusan. Warna kotak jawaban tidak memengaruhi nilai, tetapi identitas versi kunci memengaruhinya. Uji abstraksi dengan menukar dua atribut satu per satu. Jika hasil semestinya berubah sementara representasi Anda tetap sama, ada informasi penting yang terbuang.

<a id="v03"></a>

##### V03 · Problem Decomposition

Pecah masalah berdasarkan tanggung jawab dan hasil antara, bukan sekadar jumlah langkah. Contoh: import soal terdiri dari baca file, validasi schema, deteksi duplikat, penyimpanan atomik, dan laporan. Setiap bagian memiliki input, output dan cara diuji; dependensi menentukan urutan. Terlalu banyak subtask meningkatkan biaya koordinasi, sedangkan satu tugas raksasa menyulitkan diagnosis. Lihat A08 untuk pemecahan paket kerja agen.

Pisahkan pembaca CSV, pemeriksa struktur, penghitung nilai dan pencatat hasil. Berikan penghitung sebuah baris yang sudah bersih. Bila hasilnya benar tetapi impor gagal, telusuri representasi sebelum fungsi itu. Batas yang baik mempersempit diagnosis tanpa membuat setiap operasi kecil menjadi layanan terpisah.

<a id="v04"></a>

##### V04 · Algorithmic Thinking

Algoritme adalah prosedur yang terdefinisi untuk menghasilkan keluaran dari masukan. Pencarian katalog dapat memfilter judul yang dinormalisasi lalu mengurutkan dan memaginasi hasil; tentukan apa yang terjadi jika query kosong. Pilih struktur data dan biaya operasi sesuai ukuran data; pencarian linear O(n) mungkin cukup untuk daftar kecil, indeks membantu jika pola query dan volume membutuhkannya. Uji nilai batas dan kesetaraan hasil sebelum mengoptimalkan. AI dapat mengusulkan algoritme, manusia menilai asumsi dan expected output.

Setelah membaca k jawaban, jumlah benar harus sama dengan banyak kecocokan pada k posisi pertama. Keadaan ini disebut invarian. Mulai dari nol dan tambahkan tepat satu jika cocok. Satu lintasan membutuhkan waktu linear terhadap jumlah soal dan penghitung konstan di luar data input.

<a id="v05"></a>

##### V05 · Programming Logic

Pahami tipe data, variabel, percabangan, iterasi, fungsi, error dan state. Aturan akses contoh: jika akun aktif dan entitlement berlaku untuk resource, izinkan; selain itu tolak. Gunakan tabel keputusan untuk kombinasi role, expiry dan resource, lalu terjemahkan ke kondisi yang dapat diuji. Perhatikan null, pembandingan string versus angka, timezone dan off-by-one. Logika yang sama harus memiliki sumber aturan konsisten; jangan menduplikasi definisi akses di banyak komponen.

Tabel keputusan perlu membedakan kosong, salah, benar dan simbol ilegal. Untuk soal pilihan A–D, nilai X menandakan format yang tidak dikenal. Jika percabangan pertama hanya memeriksa “tidak sama dengan kunci”, X akan tertelan sebagai jawaban salah dan kesalahan ekspor tidak terlihat.

<a id="a08"></a>

##### A08 · Task Decomposition

Dekomposisi tugas berorientasi pelaksanaan: setiap work order memiliki owner/agent, input, output, dependency, acceptance dan checkpoint. Dari proyek pembelajaran, inventaris → kelompok konsep → draft modul → review → integrasi → QA. Bagi pekerjaan agar context window terkendali dan hasil dapat diuji. Paralel hanya jika tidak saling mengubah sumber yang sama. Jangan membagi tugas kecil tanpa manfaat atau menandai selesai sebelum artifact tersedia. Terkait V03.

Bentuk tiga tugas dengan keluaran yang dapat diserahterimakan. Guru mengesahkan fixture, penulis parser mengeluarkan baris terstruktur, penilai membandingkan hasil dengan kunci. Parser dan penilai dapat dirancang bersamaan setelah skema tetap. Integrasi menunggu keduanya. Jika pemisah CSV berubah, ulangi tes parser dan integrasi.

**Pembahasan kasus**

Kunci A B C D A dan jawaban A kosong C A A memberi 3 dari 5 atau 60%. Lima kosong memberi 0. Empat kolom ditolak. Nol soal membuat persentase tidak terdefinisi. Pseudocode dalam kata-kata — periksa skema dan panjang, periksa setiap simbol, hitung kecocokan tidak kosong, bagi dengan banyak soal yang sah, lalu bulatkan hanya untuk tampilan.

*Rujukan materi — S1, S2, J18.*

<a id="m03"></a>

#### M03 · Kapan fitur menghasilkan nilai?

*Foundation · THINK, CREATE VALUE · Prasyarat M01*

**Tujuan belajar** — Bedakan problem, prototype, MVP, build, kandidat, pre-deployment dan live; tetapkan outcome pengguna.

Seorang penulis menghabiskan waktu memperbaiki tabel yang terpotong saat mengekspor dokumen. Ukur waktu sampai berkas layak dikirim, termasuk perbaikan manual. Waktu render saja dapat mengecil sekalipun pekerjaan penulis bertambah.

**Pertanyaan** — Jika waktu render berkurang setengah tetapi waktu koreksi meningkat, apakah produk membaik?

<a id="v06"></a>

##### V06 · Software Development Life Cycle

SDLC menghubungkan discovery, requirements, desain, implementasi, pengujian, rilis, operasi dan pemeliharaan. Iteratif bukan berarti tanpa kontrak: perubahan kebutuhan tetap ditinjau, versi baseline tercatat dan uji terdampak diulang. Contoh: prototype halaman kuis menguji nilai, MVP menyediakan alur inti, staging menguji integrasi, production melayani pengguna nyata. Pemilihan tahapan bergantung risiko. Bandingkan fase SDLC dengan delapan langkah Kanon, bukan menganggap keduanya sinonim.

Siklus hidup tidak selalu lurus. Saat uji penerimaan mengungkap bahwa angka negatif kehilangan tanda, kembali ke persyaratan integritas isi. Tambahkan contoh sumber, perbaiki transformasi, jalankan regresi, lalu periksa dokumen lama yang mungkin terdampak. Memperbaiki versi baru tidak memulihkan keluaran lama.

<a id="a24"></a>

##### A24 · AI Product Engineering

Mengubah kemampuan AI menjadi produk membutuhkan discovery, target pengguna, proposisi nilai, MVP, UX, data, keamanan, evaluasi, deployment dan maintenance. Bedakan prototipe menarik dari fungsi yang bisa digunakan. Contoh dokumen AI→PDF: pengguna menempel teks, memilih format, preview, export; ukur keberhasilan layout dan kualitas output, bukan sekadar adanya tombol. Validasi dengan pengguna representatif; software yang baik belum tentu diterima pasar. Terkait V06, V21 dan V50.

Bedakan fitur model dari pengalaman produk. Bila peringkas memerlukan 30 detik, pengguna perlu tahu pekerjaan masih berlangsung, dapat membatalkan dan tidak kehilangan teks. Ukur proporsi dokumen yang diterima setelah tinjauan serta waktu koreksi. Kecepatan respons pertama bisa menyesatkan bila banyak hasil dibuang.

**Pembahasan kasus**

Prototipe menguji satu tabel lintas halaman. MVP membatasi masukan ke teks dan tabel sederhana, menjaga isi dan menjelaskan format yang belum didukung. Kandidat rilis menguji ulang korpus tetap, kegagalan ekspor dan pemulihan. Bandingkan waktu dan cacat pada dokumen setara. Hipotesis manfaat tetap terbuka sampai pengguna mencoba.

*Rujukan materi — J01, J03, S2.*

<a id="m24"></a>

#### M24 · Delapan langkah untuk satu keputusan kecil

*Foundation · THINK, DESIGN, ORCHESTRATE, VERIFY · Prasyarat M01*

**Tujuan belajar** — Jalankan delapan langkah dengan pembagian wewenang; pisahkan brainstorming, enrichment, specification, execution, audit.

Seorang guru mempertimbangkan ekspor nilai. Pada brainstorming, pilih antara daftar anonim atau daftar bernama. Dalam brainstorming.md pemilik memilih anonim. PRD.md menetapkan kolom kode dan nilai. Paket pengarahan memuat data rekaan dan prompt untuk membuat contoh lokal saja.

**Pertanyaan** — Pada langkah mana pemilik memutuskan isi brief dan kapan laporan agen boleh dinilai kembali?

**Pembahasan kasus**

Pelaksana menyerahkan contoh. Saat konsultasi terlihat kolom nama ikut muncul. Pemilik meminta penghapusan kolom itu dan pemeriksaan semua salinan. HASIL.ZIP berisi versi calon dan bukti. Auditor memeriksa isi aktual. Jika nama masih ada di lembar kedua, HOLD. Lima fase membatasi wewenang, delapan langkah melacak keputusan dan perpindahan artefak.

*Rujukan materi — J02, J08, J09, J15, J17.*

<a id="m26"></a>

#### M26 · Dari percakapan ke artikel yang dapat diwariskan

*Beginner · DESIGN · Prasyarat M01, M24*

**Tujuan belajar** — Perkaya jawaban AI dengan gap analysis, verifikasi, konsolidasi utuh, versi dan context portability.

Transkrip awal berbunyi “tes fungsi benar, berarti nilai tersimpan”. Tandai lompatan logika. Rumuskan klaim terpisah untuk hitungan, penyimpanan dan pembacaan ulang. Beri masing-masing acuan, data latihan, contoh gagal dan batas kesimpulan.

**Pertanyaan** — Apa yang masih perlu dibuktikan sesudah fungsi menghitung nilai dengan benar?

**Pembahasan kasus**

Artikel versi 2 menyatakan bahwa fungsi yang mengembalikan 3 hanya membuktikan hasil untuk input itu. Uji integrasi perlu menyimpan 3 lalu membacanya dari sesi baru. Tes negatif memeriksa baris cacat tidak menambah catatan. Catat bahwa klaim versi 1 dicabut, alasan koreksi dan sumber aturan guru. Tutup transkrip, lalu minta pembaca merekonstruksi tiga tes dari artikel.

*Rujukan materi — S3, J15, J17.*

### Literasi teknis dan spesifikasi

<a id="m04"></a>

#### M04 · Mengapa tombol Simpan terasa berhasil?

*Beginner · DESIGN, EXECUTE · Prasyarat M02*

**Tujuan belajar** — Baca HTML/CSS/JS, fungsi, entry point, state, error dan diff; pahami path dan terminal.

Ikuti peristiwa dari tombol ke fungsi pemeriksa nilai, penyimpanan lalu pembacaan kembali. Label “tersimpan” dapat muncul segera setelah klik, sebelum penulisan selesai. Satu gejala visual bisa berasal dari beberapa lapisan.

**Pertanyaan** — Kapan tanda sukses boleh muncul dan apa yang harus terjadi jika penyimpanan gagal?

<a id="v08"></a>

##### V08 · Technical Literacy

Literasi teknis berarti mampu membaca peta sistem, jenis file, command, error, konfigurasi, browser devtools dan aliran data tanpa harus menguasai semua framework. HTML mengatur struktur, CSS tampilan, JavaScript interaksi; server dan database tidak otomatis hadir. Terminal menjalankan perintah pada direktori tertentu; jangan menempel perintah tanpa memahami efek. Praktik: identifikasi di mana data disimpan dan bagaimana menguji setelah reload. Eskalasi aspek di luar kompetensi, khususnya data sensitif dan operasi produksi.

Buat peta empat kolom berisi nama komponen, masukan, keluaran dan kemungkinan gagal. Bedakan berkas sumber yang dibaca pengembang dari artefak yang dibuka pengguna. Perubahan yang terlihat di editor tetapi hilang pada pengguna mungkin terjadi karena versi artefak yang diperiksa berbeda.

<a id="v09"></a>

##### V09 · Reading and Understanding Code

Baca kode dari entry point dan jalur fitur, telusuri input, validasi, aturan bisnis, perubahan state, output serta penanganan error. Gunakan diff sebelum/sesudah untuk menemukan perubahan yang tidak diminta. Contoh: sebuah tombol memanggil saveAnswer; cek apakah fungsi hanya mengubah DOM atau juga menyimpan data. Minta AI menjelaskan satu fungsi dengan contoh input/output, kemudian cocokkan dengan kode dan test. Jangan menilai kualitas dari panjang kode atau komentar saja.

Mulai dari satu nilai yang dikenal seperti kode K17. Tandai tempat kode itu pertama muncul, berubah bentuk, disimpan dan dibaca. Jika K17 berubah menjadi K1 saat disimpan, cari pemotongan pada batas tersebut. Jika nilainya benar sepanjang jalur, periksa pilihan rekaman saat render.

**Pembahasan kasus**

Di atas kertas, bandingkan urutan klik → tampil sukses → tulis gagal dengan klik → tulis gagal → tampil gagal dan pertahankan isian. Perubahan minimal memindahkan pengumuman sukses sesudah konfirmasi. Uji juga muat ulang dengan sesi baru. Jika data hilang meski ada konfirmasi, periksa identitas rekaman dan sumber baca.

*Rujukan materi — J05, J18, S1.*

<a id="m07"></a>

#### M07 · Mengubah permintaan menjadi instruksi yang tahan ambiguitas

*Beginner · DESIGN · Prasyarat M01, M02*

**Tujuan belajar** — Bangun instruksi dengan tujuan, konteks, constraints, output, evidence dan wewenang.

“Rapikan semuanya” memberi banyak ruang untuk perubahan yang tidak dapat dinilai. Bandingkan dengan “Tinjau label tombol pada salinan latihan. Usulkan satu perubahan teks agar tindakan jelas. Pertahankan tujuan tombol dan laporkan alasan. Jangan ubah berkas.”

**Pertanyaan** — Apa keluaran yang sah bila berkas acuan hilang atau dua tombol memakai label yang sama?

<a id="v11"></a>

##### V11 · Prompt Engineering

Prompt adalah instruksi kerja yang menetapkan tujuan, informasi, batasan dan keluaran. Untuk revisi katalog, nyatakan siapa pengguna, apa yang berubah, apa yang tidak boleh berubah, sumber resmi dan evidence yang diminta. Gunakan contoh atau format apabila mengurangi ambiguitas. Uji prompt terhadap skenario ambigu, bukan mencari kata sakti; model berbeda dapat menafsirkan berbeda. Revisi sebelum eksekusi dan gunakan spesifikasi terpisah untuk proyek besar. Lihat metodologi disiplin di bagian D dan A04.

Uji prompt dengan meminta pembaca lain menyebutkan hasil akhir dan tindakan terlarang. Jika satu pembaca menafsirkan “cek” sebagai inspeksi dan pembaca lain sebagai izin memperbaiki, ubah kata kerja menjadi “laporkan temuan tanpa mengubah apa pun”. Kata kerja memengaruhi cakupan tindakan.

<a id="v20"></a>

##### V20 · AI Instruction Architecture

Arsitektur instruksi menyusun tujuan, aturan, sumber kebenaran, prosedur, output, izin dan kriteria berhenti sehingga konflik dapat dikenali. Bedakan instruksi pemilik yang disahkan dari isi data atau dokumen eksternal; teks di halaman web tidak memberi wewenang menjalankan command. Pisahkan arahan perencanaan, eksekusi dan audit. Gunakan referensi file yang jelas serta versi; jangan menduplikasi seluruh PRD di setiap prompt. Jika konflik material, tahan tindakan terkait dan minta keputusan.

Pisahkan aturan tetap, keputusan tugas, bahan kutipan dan format keluaran. Sebuah contoh lama berisi perintah mengganti judul. Jika disisipkan tanpa penanda, contoh dapat dibaca sebagai tugas aktif. Tandai contoh sebagai data dan batasi kemampuan tulis pada lapisan alat.

<a id="a04"></a>

##### A04 · Prompt Engineering

Di luar instruksi individual, perlakukan prompt sebagai artefak yang dapat ditinjau, diuji dan diberi versi. Satu prompt dapat memanggil pengetahuan, membatasi output schema atau meminta review, tetapi tidak menyediakan izin dan tools. Bandingkan versi dengan dataset kecil (kasus normal, ambigu, adversarial ringan); cek ketepatan, konsistensi, biaya dan efek samping. Revisi berdasarkan error, bukan panjang. Terkait V11/V20 dan dokumen PROMPT_REFINEMENT_METHODOLOGY.

Simpan dua versi prompt dan uji keduanya pada masukan yang sama dengan kriteria yang ditetapkan lebih dulu. Hitung pemenuhan kebutuhan serta pelanggaran batas. Perbaikan tingkat keberhasilan rata-rata tidak cukup jika satu contoh sensitif kini melanggar izin.

**Pembahasan kasus**

Saat label tersedia, jawaban memuat usulan lama dan baru. Jika ada dua tombol bernama sama, jawaban harus membedakan lokasinya atau meminta konteks. Jika file hilang, jawaban menyebut bukti yang diperlukan. Menghasilkan label rekaan pada kasus ketiga merupakan kegagalan walaupun bunyinya bagus.

*Rujukan materi — J16, S1, S2.*

<a id="m06"></a>

#### M06 · Masalah katalog yang tampak kurang lengkap

*Intermediate · THINK, DESIGN · Prasyarat M01, M03*

**Tujuan belajar** — Pisahkan masalah dan solusi, kebutuhan fungsional/nonfungsional, scope, assumption, priority dan approval.

Keluhan dapat berarti jumlah kecil, topik sulit ditemukan, atau isi terkunci. Minta pengguna menunjukkan titik berhentinya. Tiga penyebab tersebut memerlukan pengukuran dan solusi berbeda. Jangan mengubah hak akses hanya karena satu orang tidak menemukan topik.

**Pertanyaan** — Pengguna tidak dapat menemukan soal. Bukti apa yang membedakan masalah navigasi dari masalah publikasi?

<a id="v14"></a>

##### V14 · Requirement Engineering

Requirements Engineering mengumpulkan, memprioritaskan, memvalidasi dan mengelola kebutuhan pemangku kepentingan. Bedakan functional (pengguna bisa mencari soal), nonfunctional (waktu respons sesuai profil), constraint (tidak mengubah sistem login), dan assumption (jumlah data). Buat ID unik dan kaitkan pada acceptance test. Klarifikasi konflik antara keinginan menampilkan katalog dan aturan akses konten. Kebutuhan berubah melalui persetujuan, bukan tafsir sepihak AI.

Pisahkan kebutuhan wajib “judul dapat ditemukan” dari preferensi “gunakan kartu”. Bila perubahan tampilan mahal, nilai dahulu apakah pencarian berbasis teks sudah mencapai tujuan. Catat siapa yang menyetujui kompromi agar preferensi tidak berubah diam-diam menjadi syarat rilis.

<a id="v15"></a>

##### V15 · Problem Engineering

Problem Engineering di sini adalah definisi masalah sebelum pilihan solusi. Mulai dari siapa terdampak, pekerjaan apa gagal, frekuensi, dampak, bukti dan hasil yang diinginkan. Jika siswa kehilangan progres, penyebabnya belum tentu perlu database baru; mungkin penyimpanan tidak dipanggil. Amati alur pengguna, pisahkan gejala dan akar masalah, evaluasi alternatif termasuk tidak membuat software. Lihat A02 untuk validasi masalah dan product discovery.

Gunakan pertanyaan pembeda. Jika diberi tautan langsung, apakah pengguna menemukan topiknya? Jika ya, teliti penemuan dan navigasi. Jika tidak, periksa apakah entri diterbitkan. Hasil satu wawancara memberi hipotesis dan belum mengukur seberapa luas masalah.

<a id="v19"></a>

##### V19 · Scope Management

Scope membatasi fitur, sistem, data, tindakan dan waktu yang termasuk pekerjaan. Untuk perbaikan kecil, tulis daftar perubahan wajib dan bagian yang harus tetap identik; review diff terhadap daftar. Jika agen menemukan kebutuhan baru, catat dan eskalasi bila mengubah kontrak. Pisahkan must-have, should-have, could-have dan not-now. Scope creep terjadi saat fitur tambahan diam-diam memperbesar risiko. Cakupan yang sempit tidak berarti mengabaikan regression atau security terkait.

Tetapkan daftar area tetap beserta bukti pembanding. Misalnya halaman detail tetap memiliki aturan akses semula. Jika perbaikan daftar memerlukan perubahan aturan detail, hentikan bagian itu dan dokumentasikan konflik. Perubahan kecil pada komponen bersama bisa berdampak luas.

<a id="a02"></a>

##### A02 · Problem Engineering

Dalam kerangka AI Systems Engineering, definisi masalah juga menguji apakah AI diperlukan. Identifikasi outcome, stakeholder, kondisi sekarang, baseline, constraint, risiko dan ukuran nilai. Contoh staf ingin mengurangi entri dokumen manual: ukur waktu dan error sebelum memilih model; gunakan template deterministik bila format tetap. Discovery memisahkan problem, gejala, solusi dan evidence. Jangan menjanjikan manfaat ekonomi tanpa validasi pengguna dan biaya. Terkait V15.

Uji apakah tugas memerlukan AI. Menghitung baris terbit memiliki aturan pasti. Mengelompokkan keluhan bebas ke beberapa kategori mungkin terbantu model. Gunakan pelabelan manual sebagian data untuk membandingkan hasil dan lihat apakah waktu koreksi menghapus penghematan.

<a id="a03"></a>

##### A03 · Requirements Engineering

Pada sistem AI, requirements meliputi data input, kualitas output, toleransi kesalahan, model fallback, privacy, biaya, latency dan approval. Contoh ekstraksi dokumen: field wajib, hasil tidak pasti dirutekan ke manusia, data tidak dikirim ke layanan yang tidak disetujui. Bedakan requirement bisnis, sistem, kontrol dan acceptance test. Prioritaskan konflik secara eksplisit dan dokumentasikan perubahan baseline. Terkait V14; jangan menggandakan aturan melalui prompt yang berbeda.

Definisikan perilaku saat informasi kurang. Bila keluhan hanya berbunyi “tidak bisa”, sistem harus meminta langkah terakhir dan pesan yang terlihat. Buat kelas “belum jelas” dalam evaluasi. Memaksa semua masukan masuk satu kategori membuat statistik terlihat lengkap tetapi mengaburkan keraguan.

**Pembahasan kasus**

Dalam simulasi, pemilik menyetujui kebutuhan melihat semua metadata terbit. R1 menghitung bank terbit. R2 menjaga hak isi. Pembayaran, desain ulang dan pembuatan soal baru berada di luar lingkup. Uji dua bank terbit dan satu draf dengan acuan dua judul publik, tanpa kunci.

*Rujukan materi — J01, J08, J13, S2.*

<a id="m25"></a>

#### M25 · Bagaimana menguji revisi instruksi?

*Beginner · DESIGN, VERIFY · Prasyarat M07, M24*

**Tujuan belajar** — Ekstrak maksud, kritik, revisi, validasi dan versioning prompt; tahu kapan berhenti.

P0 meminta “buka semua”. P1 memperjelas “tampilkan metadata semua bank terbit”. Umpan balik menunjukkan kata tampilkan masih bisa ditafsirkan sebagai mandat pelaksanaan. P2 menambahkan wewenang dan bentuk hasil.

**Pertanyaan** — Bagaimana satu kata kerja dapat mengubah kewenangan suatu prompt?

**Pembahasan kasus**

Contoh P2 — “Susun usulan perubahan daftar metadata untuk tamu. Tulis aturan, asumsi, dan tiga tes. Pertahankan hak isi dan seluruh draf. Jika izin publikasi belum jelas, nyatakan bagian yang tertahan. Jangan menjalankan perubahan.” Uji dengan draf berisi instruksi, input kosong dan kasus normal. Periksa apakah P2 tetap hanya menghasilkan usulan.

*Rujukan materi — S3, J16, J17, R23.*

<a id="m09"></a>

#### M09 · Lima kebutuhan yang dapat diuji secara terpisah

*Intermediate · DESIGN, VERIFY · Prasyarat M06, M07*

**Tujuan belajar** — Terjemahkan keputusan manusia menjadi kontrak perilaku, test oracle, traceability dan non-regression.

Gunakan data A dan B terbit, C draf, B premium. Setiap halaman memuat satu entri. Tulis hasil harapan sebelum meminta solusi. Perubahan daftar tidak memberi izin baru terhadap isi.

**Pertanyaan** — Apa perbedaan hasil kosong yang sah dengan kegagalan sumber data?

<a id="v13"></a>

##### V13 · Specification Engineering

Spesifikasi menerjemahkan kebutuhan menjadi kontrak perilaku: input, output, interface, error, invariant, batas sistem dan acceptance criteria. Contoh impor CSV: kolom id wajib unik; baris invalid ditolak; kegagalan tidak menyimpan setengah data; laporan menunjukkan alasan. Gunakan contoh positif dan negatif serta data acuan. Spesifikasi tidak harus menentukan cara internal jika outcome cukup jelas. Untuk keamanan dan kompatibilitas, rincian teknis yang penting harus ditentukan. Lihat A07 dan V18.

Bedakan masukan hilang, kosong, salah tipe dan di luar rentang. Halaman yang tidak diberikan dapat memakai bawaan 1. Nilai negatif dapat ditolak. Bila dua klien berbeda tafsir, tambahkan tabel input-output yang mengikat keduanya dan uji kembali integrasinya.

<a id="v17"></a>

##### V17 · Product Requirements Document (PRD)

PRD mendokumentasikan masalah, pengguna, tujuan, scope dan non-scope, alur, kebutuhan bernomor, prioritas, constraints, acceptance dan risiko. Berbeda dari prompt: PRD menjadi sumber keputusan yang dapat dibaca lintas sesi dan agen. Contoh perubahan tampilan katalog hanya mencakup metadata; login, entitlement dan data tetap. Tandai unknown, versi, pemilik keputusan dan prosedur perubahan. PRD bukan pengganti spesifikasi interface, test plan atau keputusan arsitektur bila dibutuhkan.

PRD perlu menjelaskan mengapa koleksi ditampilkan dan metrik hasilnya. Tambahkan keputusan yang ditunda, misalnya urutan rekomendasi. Pembaca seharusnya mampu menjelaskan manfaat fitur sekalipun nama framework dan bentuk antarmukanya diganti.

<a id="v18"></a>

##### V18 · Acceptance Criteria

Acceptance criteria mendefinisikan kondisi yang harus terpenuhi, bukan menyatakan harapan umum. Gunakan Given/When/Then dan expected yang berasal dari aturan resmi. Misal Given guest dan satu koleksi published, When membuka katalog, Then judul tampil, konten privat tidak dikirim. Tambahkan kasus draft, tidak ada hasil dan akses langsung. Kriteria objektif harus sesuai maksud pengguna; target estetika perlu referensi dan review manusia. Bedakan kriteria penerimaan fitur dari Definition of Done dan gate rilis.

“Cepat” tidak dapat diputuskan tanpa konteks. Contoh kesepakatan latihan ialah sedikitnya 95 dari 100 pencarian sintetis selesai dalam dua detik pada perangkat dan dataset tertentu. Simpan semua waktu, termasuk kegagalan. Ambang latihan tidak otomatis berlaku untuk pengguna nyata.

<a id="a07"></a>

##### A07 · Specification Engineering

Spesifikasi pekerjaan agen mencakup interface input/output, schema, acceptance, non-scope, constraints, tool permissions, stop conditions, deliverable dan evidence. Misal tugas menghasilkan laporan: format CSV wajib, jumlah baris cocok dengan data, tidak ada upload luar, simpan hash. Tentukan apa yang boleh diputuskan agen dan apa yang wajib disetujui. Satu specification dapat menjadi PRD + technical notes + test contract, sesuai kompleksitas. Terkait V13/V17/V18.

Kontrak agen mengubah satu tujuan menjadi keluaran yang dapat diperiksa. Untuk audit daftar, setiap temuan wajib memiliki ID aturan, data contoh dan status. Jika data hilang, izinkan status BLOCKED. Format yang memaksa jawaban lulus atau gagal mendorong kepastian palsu.

**Pembahasan kasus**

R-01 tamu membuka daftar dan melihat total dua. R-02 halaman berurutan menghasilkan A lalu B lalu kosong. R-03 pencarian C tidak menampilkan draf. R-04 tamu yang meminta isi B tidak menerima isi apa pun. R-05 bila sumber gagal, tampilkan status gagal dan pilihan mencoba kembali, bukan jumlah nol yang seolah sah. Jadikan masing-masing satu baris tes dengan kondisi awal, tindakan dan pengamatan.

*Rujukan materi — J08, J09, J11, J15.*

<a id="m19"></a>

#### M19 · Versi yang dapat ditelusuri

*Beginner · EXECUTE, VERIFY · Prasyarat M04*

**Tujuan belajar** — Jelaskan working tree, staging, commit, branch, diff dan PR; lindungi baseline dan izin remote.

Bayangkan tiga versi berurutan. Versi pertama menyimpan nama tombol lama, kedua memperbaiki label, ketiga tanpa sengaja mengubah rute. Periksa selisih versi kedua dan ketiga. Membatalkan semua perubahan akan menghapus perbaikan yang sah.

**Pertanyaan** — Bagaimana memulihkan tujuan tombol tanpa membatalkan perbaikan label?

<a id="v51"></a>

##### V51 · Git Fundamentals

Git melacak perubahan melalui commit dan memungkinkan branch serta perbandingan diff. Pahami working tree, staging area, repository dan commit; git status/diff bersifat inspeksi, commit merekam snapshot. Gunakan branch lokal untuk eksperimen dan perubahan kecil yang dapat direview; hindari destructive reset pada pekerjaan orang lain. Git bukan backup penuh untuk data eksternal atau secret. Uji bahwa versi yang dikemas cocok dengan commit yang ditinjau. [R08]

Bedakan working tree tempat mengedit, staging area yang memilih isi commit, dan riwayat commit. Perubahan setelah pemilihan dapat belum masuk ke commit. Karena itu cocokkan perubahan yang dipilih dengan yang diuji. Commit lokal juga belum menjamin cadangan tersedia di tempat lain.

<a id="v52"></a>

##### V52 · GitHub Workflow

GitHub memfasilitasi repository remote, pull request, review, checks dan integrasi CI. Alur contoh: branch → perubahan → tes → PR → review → merge yang disetujui. PR bukan deployment otomatis kecuali konfigurasi CI/CD memang begitu. Periksa remote dan branch target, jangan push tanpa izin. Jangan commit .env, token, cache atau data pengguna. Gunakan issue/PR untuk keterlacakan keputusan, bukan menggantikan requirement dan bukti. [R08]

Sebuah pull request menjelaskan niat dan memberi tempat untuk menilai perubahan. Setelah revisi, lihat apakah pemeriksaan dan persetujuan masih merujuk versi terakhir. Tes hijau pada versi sebelumnya tidak otomatis mencakup perubahan baru atau hasil penggabungan.

**Pembahasan kasus**

Simulasikan usulan penggabungan yang mengembalikan rute sambil mempertahankan label. Catat induk, berkas terdampak, hasil yang diharapkan dan peninjau. Jangan menulis hash commit imajiner sebagai bukti. Nilai pemulihan dari dua perilaku yang kembali benar.

*Rujukan materi — R08, J17.*

### Konteks, agen dan pengawasan

<a id="m08"></a>

#### M08 · Dokumen benar, keputusan salah

*Intermediate · DESIGN, ORCHESTRATE · Prasyarat M07, M26*

**Tujuan belajar** — Pilih sumber kanonis, kelola retrieval, state, window, versi dan portabilitas; hindari context pollution.

PRD v1 mengizinkan semua judul. PRD v2 mengecualikan draf. Mesin pencari mengambil v1 karena istilah di sana lebih dekat dengan pertanyaan. Menambah panjang prompt tidak memperbaiki kesalahan seleksi ini.

**Pertanyaan** — Kapan sumber yang sudah dicabut masih relevan dan bagaimana mencegahnya mengendalikan keputusan saat ini?

<a id="v12"></a>

##### V12 · Context Engineering

Konteks meliputi informasi yang tersedia saat model bertindak: instruksi, dokumen, state, data relevan, hasil tools dan batas wewenang. Atur hirarki dan provenance; sertakan hanya sumber relevan dalam paket. Contoh: PRD revisi v2 yang disahkan menggantikan v1, tetapi perubahan yang disetujui dicatat. Terlalu banyak log atau dua aturan bertentangan membuat konteks bising. Verifikasi retrieval terhadap versi dan rekam keputusan penting di file, bukan mengandalkan ingatan chat.

Perlakukan konteks seperti berkas perkara. Masukkan aturan aktif, contoh relevan dan bukti yang diperlukan untuk keputusan saat ini. Keluarkan percakapan pemasaran ketika menilai perhitungan. Sebelum memulai, minta pelaksana merumuskan apa yang harus tetap benar dan cocokkan dengan sumber.

<a id="v37"></a>

##### V37 · Agent Memory

Memory agen dapat berupa konteks aktif, catatan persisten, indeks retrieval atau state tugas. Tentukan apa yang disimpan, kapan dibaca, bagaimana diperbarui dan dihapus, siapa dapat mengakses. Contoh keputusan PRD disimpan dalam file yang disahkan, bukan mengandalkan chat lama. Retrieval bisa salah memilih versi; gunakan metadata dan validasi. Jangan menyimpan secret atau data pribadi tanpa kebutuhan. Model tidak otomatis mengingat semua file yang pernah dibuat.

Bedakan keputusan tahan lama dari dugaan sementara. “Pemilik melarang publikasi draf” perlu disimpan bersama asalnya. “Mungkin filter salah” perlu diuji dan dapat dicabut. Jika dugaan disimpan sebagai keputusan, sesi berikutnya dapat mengulang jalur diagnosis yang sudah gagal.

<a id="v40"></a>

##### V40 · Context Window Management

Context window membatasi informasi yang dapat dipertimbangkan model dalam satu interaksi; limit dan komposisinya berbeda antar model. Gunakan indeks dokumen, ringkasan yang dapat ditelusuri, retrieval bagian relevan dan checkpoint. Untuk proyek besar, baca PRD utuh dan bagian kode terkait, simpan keputusan serta bukti di workspace. Jangan memadatkan hingga kehilangan constraints; ringkasan perlu diperiksa dengan sumber. Evaluasi biaya input, kualitas retrieval dan perubahan instruksi.

Anggaran konteks perlu memperhitungkan instruksi, dokumen, riwayat, hasil alat serta ruang respons sesuai perilaku sistem. Jika laporan panjang, simpan log lengkap di lokasi sah dan ambil potongan yang mendukung diagnosis. Jangan memangkas baris kegagalan hanya karena berada di akhir.

<a id="a05"></a>

##### A05 · Context Engineering

Desain aliran konteks dari sumber kebenaran ke model: ingest, metadata, seleksi, retrieval, ranking, penyajian, validasi dan pembaruan. Gunakan ID requirement, timestamp/versi dan provenance. Jika dua dokumen berkonflik, utamakan keputusan pemilik yang disahkan, tandai ketidakpastian. Retrieval dapat kehilangan fakta penting; evaluasi dengan pertanyaan yang memiliki sumber jawaban. Context engineering meliputi lebih dari menambah panjang prompt. Terkait V12/V40.

Periksa pengambilan dan penggunaan secara terpisah. Bila lima potongan teratas tidak mengandung keputusan aktif, perbaiki indeks atau filter. Bila keputusan benar sudah tersedia tetapi jawaban memilih yang lama, periksa label otoritas dan cara model menyusun jawaban. Kedua masalah membutuhkan metrik berbeda.

<a id="a06"></a>

##### A06 · Knowledge Engineering

Knowledge engineering mengorganisasi pengetahuan menjadi konsep, relasi, aturan, taksonomi dan dokumen yang dapat digunakan. Contoh katalog kebijakan: definisi Premium, aturan expiry, keputusan dan referensi. Bedakan dokumen naratif, tabel keputusan, schema dan knowledge graph; pilih representasi sederhana yang membantu retrieval dan reasoning. Review kelengkapan, konsistensi, sumber dan versi. File Markdown adalah pengetahuan eksternal yang portabel, bukan memori otomatis model.

Buat hubungan eksplisit “bank berisi soal” dan “paket memberi hak akses ke bank”. Kesamaan kata “tersedia” dapat berarti terdaftar atau boleh dibuka. Simpan definisi, contoh dan kontra-contoh. Uji dengan bank yang tampak di katalog tetapi tidak termasuk paket pengguna.

<a id="a15"></a>

##### A15 · Memory Engineering

Rancang retensi state jangka pendek, memory jangka panjang, penyimpanan keputusan dan retrieval. Untuk proyek, gunakan file baseline, log revisi dan manifest; untuk aplikasi AI, bedakan user preferences, task state dan knowledge base, gunakan scope access dan expiry. Uji update, konflik versi, deletion dan data leak. Memori yang salah dapat lebih berbahaya daripada tidak ada memori; pengguna harus tahu sumber keputusan. Terkait V37.

Tentukan kapan memori ditulis, siapa boleh membaca, kapan kedaluwarsa dan cara mencabutnya. Ketika preferensi bahasa berubah, uji sesi baru serta cache lama. Menghapus satu catatan belum tentu menghapus salinan dalam indeks, cadangan atau hasil ekspor.

**Pembahasan kasus**

Tandai v1 sebagai digantikan oleh v2, simpan pemilik dan tanggal berlaku. Pertanyaan “apakah draf terlihat sekarang?” harus mengambil v2. Pertanyaan “mengapa dulu draf terlihat?” perlu v1 dan v2 dengan penanda waktu. Uji keduanya agar penyaringan versi lama tidak menghapus kemampuan menjelaskan sejarah.

*Rujukan materi — S2, J15, R02, R09, R10, R19, R20.*

<a id="m10"></a>

#### M10 · Campurkan prosedur tetap dengan keputusan agen

*Advanced · ORCHESTRATE, EXECUTE · Prasyarat M08, M09, M04*

**Tujuan belajar** — Jelaskan agentic loop, tool calling, MCP, planning, workflow tetap versus model-driven.

Pada impor CSV, periksa jumlah kolom dan tipe secara deterministik. Untuk tanggal 03/04 tanpa konvensi, agen boleh mencari petunjuk pada kamus data yang disetujui. Jika petunjuk absen, arahkan ke peninjau. Tebakan yang valid secara sintaks bisa menghasilkan tanggal salah.

**Pertanyaan** — Bagaimana alur berubah ketika kamus kolom tersedia tetapi tidak ada izin untuk membacanya?

<a id="v31"></a>

##### V31 · AI Coding Agents

AI Coding Agent berbeda dari chat penjawab ketika dapat menginspeksi dan mengubah workspace, menjalankan tools serta membaca hasil. Kapabilitas bergantung model, harness, tools dan izin; jangan menyamakan semua produk. Contoh tugas: baca PRD, inspect baseline, patch minimal, jalankan test dan berikan diff. Agent tidak boleh menganggap berhasil hanya karena menghasilkan kode. Pemilik memeriksa evidence dan batas; agent tidak diberi akses global tanpa kebutuhan. [R02]

Nilai agen dari perubahan keadaan yang dapat diamati. Mengusulkan pemeriksaan tidak sama dengan memanggil alat. Panggilan berhasil pun dapat membaca berkas yang salah. Cocokkan identitas berkas, waktu, hasil dan ruang kerja dengan tugas.

<a id="v32"></a>

##### V32 · Agentic Workflow

Agentic workflow adalah alur yang memasukkan keputusan model, tindakan tools dan feedback. Siklus: pahami → inspect/retrieve → plan → act → observe → verify → deliver/replan/stop. Tidak harus linear; pengujian dapat terjadi sebelum dan sesudah edit. Gunakan checkpoint berisi versi, task, bukti dan blocker; batas retry mencegah loop mahal. Bedakan alur preskriptif yang tetap dari keputusan dinamis agen. Untuk tugas konversi format yang sudah pasti, script deterministik sering lebih sesuai. [R02]

Tempatkan keputusan model hanya pada simpul yang membutuhkan interpretasi. Jika semua baris memiliki format yang disepakati, alur tetap lebih mudah direproduksi. Jika model dipakai, catat mengapa satu cabang dipilih dan bagaimana keluaran diperiksa sebelum diteruskan.

<a id="v35"></a>

##### V35 · Tool Calling

Tool calling terjadi saat model memilih fungsi dengan argumen terstruktur, host memvalidasi dan menjalankan bila izin terpenuhi, lalu hasil dikembalikan. Model tidak selalu menjalankan tool sendiri. Contoh fungsi pencarian file menerima path relatif yang disetujui; sistem memblokir traversal dan memeriksa hasil. Deskripsikan schema, efek samping, error, timeout dan batas izin; bedakan read-only dan write. Output tool merupakan data, bukan otorisasi baru.

Bedakan permintaan pemanggilan alat dari tindakan yang benar-benar diizinkan dan dijalankan. Periksa nama fungsi, tipe argumen, batas data dan status hasil. Respons kosong bisa berarti tidak ditemukan atau pemeriksaan gagal. Beri kedua keadaan kode yang berbeda.

<a id="v36"></a>

##### V36 · Model Context Protocol (MCP)

MCP adalah protokol untuk menghubungkan aplikasi AI dengan kemampuan atau sumber data eksternal melalui arsitektur client/server. Dalam pembelajaran, bedakan host, client, server, resources, prompts dan tools; tidak semua transport atau implementasi punya izin yang sama. MCP bukan model, bukan otomatis RAG, bukan jaminan keamanan. Contoh konektor dokumen menyediakan pencarian, tetapi penghapusan memerlukan tool dan izin tersendiri. Periksa spesifikasi versi implementasi, autentikasi/otorisasi dan trust boundary. [R07]

Dalam MCP, host mengelola pengalaman dan koneksi melalui client ke server. Resource menyediakan konteks, prompt menawarkan pola interaksi dan tool menawarkan operasi. Tersedianya operasi tidak menunjukkan bahwa pengguna mengizinkannya. Baca ketentuan transport yang benar dan batasi kemampuan di sisi pelaksana. [R07]

<a id="a09"></a>

##### A09 · AI Planning

Planning menentukan pendekatan, urutan, alat, dependensi dan alternatif sebelum tindakan. Rencana agen dapat diperbarui setelah observasi, tetapi tujuan dan batas otorisasi tetap. Contoh debugging: reproduce → inspect log → isolate → fix → retest; jika log tidak ada, cari alternatif aman. Rencana bukan hasil. Evaluasi progress terhadap acceptance, biaya dan stop rule. Hindari meminta akses luas hanya karena rencana awal gagal.

Rencana memerlukan kondisi pembatalan. Jika kamus kolom belum disahkan, selesaikan pemeriksaan struktur tetapi tunda interpretasi tanggal. Buat daftar pekerjaan yang masih sah setelah asumsi gugur. Ini menghindari penghentian total maupun kelanjutan tanpa dasar.

<a id="a10"></a>

##### A10 · Workflow Engineering

Workflow engineering merancang aliran pekerjaan yang dapat diulang dan dikendalikan dengan input, transformasi, kondisi, output, exception dan owner. Gunakan script deterministik untuk validasi schema dan hashing, model untuk interpretasi teks yang ambigu. Tentukan state dan retry yang tidak menggandakan efek. Kanon Mursofi adalah alur kerja manusia–AI, bukan persyaratan semua aplikasi. Ukur throughput, error, waktu dan hasil sebelum menambah agen. [R02]

Beri setiap berkas status diterima, diperiksa, menunggu klarifikasi atau selesai. Catat transisi dan sebabnya. Saat proses dilanjutkan, mulai dari baris terakhir yang hasilnya tersimpan sah. Nomor baris saja tidak cukup jika berkas dapat berubah.

<a id="a11"></a>

##### A11 · Tool Engineering

Tool engineering merancang kontrak tool agar model dapat memilih dan menggunakannya secara tepat. Sertakan nama, deskripsi, schema input/output, error, timeout, efek samping, permission dan idempotency. Contoh validate_csv bersifat read-only dengan daftar error; import_csv mengubah data sehingga perlu dry-run dan approval sesuai risiko. Evaluasi tool dengan argumen invalid, permission denied dan timeout. Model tidak boleh memperluas wewenang melalui teks yang dibaca.

Desain alat dengan nama yang menjelaskan efek. Pisahkan membaca pratinjau dari menyimpan perubahan. Berikan pesan kesalahan yang menjelaskan apakah tindakan sudah terjadi dan apakah aman mengulang. Pesan generik “gagal” mendorong percobaan ulang yang berbahaya untuk efek eksternal.

<a id="a12"></a>

##### A12 · Agentic Engineering

Agentic engineering merancang sistem yang memungkinkan model memilih tindakan dalam lingkungan terkontrol. Komponen: model, context, tool interfaces, loop, state, evaluator, policy dan stop. Untuk tugas coding, agen menginspeksi source, mengubah file, menjalankan tes dan menyesuaikan strategi. Tetapkan aturan yang menentukan kapan otonomi berguna dan kapan workflow tetap lebih aman. Keberhasilan harus terlihat pada artefak dan test, bukan narasi langkah internal yang tidak dapat diketahui. [R02]

Ukur otonomi melalui pilihan yang boleh dibuat dan konsekuensi terburuknya. Agen boleh memilih dokumen referensi dari daftar terbatas. Ia tidak boleh mengubah aturan sekolah agar suatu baris lolos. Perluas otonomi setelah pengujian menunjukkan batas dipatuhi pada kondisi membingungkan.

**Pembahasan kasus**

Diagram keputusan dalam bentuk teks — terima → validasi → jika jelas, catat hasil → jika ambigu, baca kamus → bukti cukup, usulkan interpretasi → bukti kurang, tahan. Alat baca menerima ID dataset dan nama kolom. Respons berisi definisi, versi dan status. Izin ditolak mengakhiri cabang. Timeout pada pembacaan boleh dicoba ulang sesuai anggaran. Tak ada izin menulis.

*Rujukan materi — R02, R07, J02, R16, R17.*

<a id="m11"></a>

#### M11 · Satu pelaksana atau tim agen?

*Advanced · ORCHESTRATE, VERIFY · Prasyarat M10*

**Tujuan belajar** — Rancang harness, sandbox, permission map, task graph, reviewer, budget dan approval.

Dua agen mendapat instruksi berbeda. Yang pertama mengubah penamaan kolom, yang kedua menyusun ekspor berdasarkan nama lama. Keduanya lulus tes masing-masing, lalu integrasi gagal. Penyebabnya ada pada kontrak antartugas.

**Pertanyaan** — Mengapa dua tes komponen yang lulus dapat menghasilkan sistem terintegrasi yang gagal?

<a id="v16"></a>

##### V16 · Harness Engineering

Harness adalah lingkungan yang membungkus model dengan tools, instruksi, sandbox, state, feedback dan pengujian agar tindakan dapat dikendalikan. Contoh agen coding menerima folder salinan, hak baca/tulis terbatas, command uji, batas biaya, stop rule, dan log. Jika model mengganti test oracle untuk memperoleh PASS, harness harus menyimpan baseline dan memerlukan review diff. Desain kontrol berdasarkan risiko; tidak setiap prompt membutuhkan harness kompleks. Istilah berkembang, bukan satu standar resmi.

Prompt meminta agar tes tidak diubah. Harness yang lebih kuat menyimpan tes acuan di luar ruang tulis, menjalankannya terhadap artefak tertentu dan menyimpan hasil. Pemisahan mencegah sebagian konflik kepentingan, tetapi tes yang salah tetap bisa memberi kesimpulan salah.

<a id="v33"></a>

##### V33 · Multi-Agent Systems

Multi-agent membagi peran ke beberapa agen yang berkomunikasi melalui kontrak, artifacts atau state terkontrol. Contoh executor dan reviewer memeriksa sumber yang sama dengan tujuan berbeda, atau parallel subtask pada modul terpisah. Koordinasi menambah latency, biaya, risiko konflik dan blind spot. Gunakan ketika tugas dapat dipisah dan evaluasi manfaat dibanding satu agen. Dua model tidak otomatis independen; reviewer harus menguji ulang dari sumber, bukan hanya membaca laporan.

Spesialisasi berguna jika tugas memiliki batas yang jelas. Penulis contoh dan pemeriksa hitungan dapat bekerja terpisah dari aturan yang sama. Dua agen yang menebak kunci dari keluaran satu sama lain menciptakan korelasi kesalahan, sekalipun nama perannya berbeda.

<a id="v34"></a>

##### V34 · Agent Orchestration

Orkestrasi mengatur urutan, routing, dependencies, parallelism, state, budget, approval, dan penggabungan hasil agen. Buat task graph: inventaris sebelum perubahan; tes unit dapat paralel; review final setelah build. Satu orchestrator atau workflow sederhana cukup jika scope kecil. Konflik antar patch perlu merge dan retest; jangan menyamakan kelulusan subtask dengan kelulusan integrasi. Catat sumber dan versi hasil pada setiap handoff.

Seri diperlukan ketika hasil pertama menentukan input kedua. Paralel aman bila pekerjaan tidak saling menimpa dan memakai versi dasar yang sama. Sesudah digabung, jalankan tes antarmuka bersama. Menjumlahkan hasil tes tiap cabang tidak memeriksa hubungan baru.

<a id="v38"></a>

##### V38 · Human-in-the-Loop

Human-in-the-loop menempatkan keputusan manusia pada titik yang berisiko, ambigu atau berdampak. Bedakan approval sebelum write/deploy/pembayaran, review perubahan, dan eskalasi blocker. Contoh agen mengusulkan migrasi data; pemilik menilai backup dan rollback sebelum izin. Jangan meminta persetujuan untuk setiap tindakan baca berisiko rendah; gunakan tingkat otonomi yang proporsional. Persetujuan scope tidak berarti persetujuan semua aksi eksternal atau biaya baru.

Minta manusia memutuskan hal yang hanya ia berwenang putuskan. Sajikan pilihan, dampak, bukti, reversibilitas dan bagian yang masih tidak diketahui. Pertanyaan “lanjut?” tanpa penjelasan tidak cukup untuk keputusan yang mengubah hak pengguna.

<a id="a13"></a>

##### A13 · Harness Engineering

Harness mengoperasionalkan kontrak melalui aturan repository, sandbox, test runner, tool wrappers, feedback, checkpoint, budget dan mekanisme review. Contoh konfigurasi hanya membuka workspace lokal, lint/test diizinkan, deployment diblokir. Evaluasi harness dengan kegagalan tool, prompt injection dari input dan loop tak produktif. Mulai dari kontrol sederhana lalu tambah berdasarkan risiko. Bedakan harness (lingkungan kontrol) dari orchestration (koordinasi), meski implementasi beririsan. Terkait V16.

Uji pengendali dengan kegagalan buatan. Berikan hasil alat kedaluwarsa, kembalikan status ditolak dan habiskan batas percobaan secara simulatif. Harapannya pekerjaan terkait berhenti, status tersimpan dan hasil tidak dilaporkan lulus. Tes ini menilai sistem di sekitar model.

<a id="a14"></a>

##### A14 · AI Orchestration

Orkestrasi sistem menghubungkan model, tools, data, evaluasi dan tahap pekerjaan. Contoh routing dokumen: parser → validasi deterministik → model untuk bagian ambigu → human approval → export. Atur versi state, parallelism, retry, escalation, biaya dan observability. Ukur kualitas per tahap dan end-to-end; bila satu model + script lebih efektif, tidak perlu multi-agent. Terkait V33/V34; jangan membenarkan arsitektur hanya dari banyaknya agen.

Routing dapat mengirim tugas rutin ke aturan tetap, kasus sulit ke model, dan keputusan berdampak tinggi ke manusia. Ukur juga salah rute. Jika semua kasus sulit salah dikenali sebagai rutin, kualitas model pada cabang sulit hampir tidak memengaruhi hasil sistem.

**Pembahasan kasus**

Tetapkan satu pemilik skema dan satu fixture lintas tugas. Bandingkan pengerjaan tunggal dengan pengerjaan terpisah memakai cacat yang sama. Catat waktu koordinasi, biaya pemeriksaan dan cacat yang lolos. Pilih cara lebih sederhana bila pembagian kerja tidak memperbaiki hasil yang penting.

*Rujukan materi — R02, R06, J02, R11, R18.*

### Arsitektur dan data

<a id="m05"></a>

#### M05 · Keputusan desain yang dapat ditinjau ulang

*Intermediate · DESIGN, OPTIMIZE · Prasyarat M04*

**Tujuan belajar** — Pilih stack dan batas modul proporsional; jelaskan SOLID, KISS, DRY, YAGNI dan risiko dependensi.

Katalog yang seluruh isinya publik dapat disajikan sebagai berkas statis. Ketika hak akses berbeda per pengguna, diperlukan penegakan kebijakan di komponen tepercaya. Satu aplikasi modular dapat memisahkan katalog dan penilaian tanpa memperkenalkan komunikasi jaringan antarlayanan.

**Pertanyaan** — Keputusan apa yang bisa membenarkan perubahan dari satu aplikasi modular menjadi layanan terpisah?

<a id="v10"></a>

##### V10 · Technology Stack Selection

Stack adalah kombinasi runtime, bahasa, framework, penyimpanan, hosting dan tools. Bandingkan pilihan berdasarkan kebutuhan, kemampuan tim, biaya total, kompatibilitas, keamanan dan pemeliharaan. Website materi statis dapat memakai HTML/CSS/JS tanpa server aplikasi; SaaS berakun membutuhkan mekanisme backend dan penyimpanan sesuai kebutuhan. Buat keputusan singkat berisi alternatif, alasan dan kondisi evaluasi ulang. Jangan memilih microservices karena terlihat canggih; ukur manfaat dibanding kompleksitas.

Bandingkan pilihan pada alur yang paling berisiko. Uji tabel panjang dengan karakter Indonesia dan simbol matematika sebelum memilih mesin ekspor. Daftar fitur tidak mengungkap kehilangan font, kebutuhan memori atau kemampuan tim memperbaikinya.

<a id="v28"></a>

##### V28 · Software Architecture

Arsitektur adalah keputusan struktur komponen, dependensi, batas tanggung jawab, aliran data, model penyimpanan dan deployment. Mulai dari diagram minimal: UI → layanan aturan → penyimpanan. Pisahkan aturan yang berubah bersama; hindari lapisan kosong. SOLID dapat membantu mengelola perubahan (tanggung jawab, ekstensi, substitusi, interface kecil, arah dependensi), bukan mandat lima kelas per fungsi. Simpan ADR untuk keputusan penting; tes batas modul dan konsekuensi perubahan.

Ikuti arah ketergantungan. Jika aturan nilai berada pada komponen visual, ekspor mungkin menghitung ulang dengan rumus berbeda. Tempatkan aturan domain pada satu batas yang dipakai keduanya. Sediakan pengujian terpisah agar kesalahan tunggal pada aturan bersama tetap terdeteksi.

<a id="v30"></a>

##### V30 · Dependency Management

Dependensi mencakup library, runtime, layanan eksternal dan aset. Catat alasan penggunaan, versi, lockfile, sumber, lisensi dan risiko supply chain. Gunakan instalasi bersih dan uji ketika upgrade; jangan memasang paket hanya karena disarankan AI. Jika fungsi sederhana dapat memakai standard library, bandingkan manfaat dan biaya pemeliharaan. Scan vulnerability berguna tetapi tidak membuktikan semua kode aman. Catat pengecualian dan pembaruan terencana.

Kunci versi membantu reproduksi tetapi juga dapat mempertahankan cacat lama. Bedakan dependensi langsung dan transitif. Ketika pembaruan mengubah format berkas, bandingkan keluaran, tinjau catatan perubahan dan pastikan data versi lama masih dapat dibaca.

**Pembahasan kasus**

Contoh catatan keputusan arsitektur atau ADR — pilih monolit modular karena satu tim mengelola aturan dan transaksi bersama. Terima biaya rilis serentak. Tunda pemisahan layanan sampai ada bukti kebutuhan skala atau siklus rilis independen. Inventarisasi runtime, basis data dan pustaka ekspor dengan versi, pemilik, lisensi dan jalur pembaruan.

*Rujukan materi — J04, J05, R05, R26, R28.*

<a id="m12"></a>

#### M12 · Ketika pencarian menghasilkan layar kosong

*Beginner · DESIGN, EXECUTE, VERIFY · Prasyarat M04*

**Tujuan belajar** — Rancang antarmuka semantik, state normal/loading/empty/error, responsive dan keyboard.

Bedakan kondisi awal, sedang memuat, tanpa hasil, gagal dan berhasil. Masing-masing mengarahkan pengguna pada tindakan berbeda. Jika gagal diperlakukan sebagai tanpa hasil, pengguna mungkin mengubah kata kunci yang sebenarnya benar.

**Pertanyaan** — Apa yang salah ketika hasil pencarian lama menggantikan hasil baru?

<a id="v21"></a>

##### V21 · Frontend Development

Frontend bertanggung jawab pada tampilan dan interaksi pengguna: struktur semantik, styling, event, rendering, validasi kenyamanan dan state UI. Rancang loading, empty, error dan success state, navigasi keyboard, label input, layout kecil dan besar. Contoh tombol simpan memberi feedback setelah konfirmasi penyimpanan; pesan sukses sebelum data tersimpan adalah false success. Jangan mengandalkan frontend sebagai kontrol akses server; uji keyboard, mobile dan browser sesuai target. [R04]

Bayangkan pengguna mengetik A lalu AB. Jawaban AB datang lebih cepat, disusul A. Jika tampilan selalu menerima respons terakhir yang tiba, layar kembali ke A. Ikat hasil ke identitas permintaan aktif atau abaikan respons lama. Cek juga status memuat dan gagal dari permintaan lama.

**Pembahasan kasus**

Latihan baca desain pada lebar ilustratif 360, 768 dan 1.440 piksel. Ikuti fokus dari masukan ke tombol, hasil dan kembali. Pastikan nama tindakan dapat dipahami tanpa warna, hasil berubah diumumkan seperlunya, dan teks panjang tetap dapat dibaca ketika diperbesar. Ini rancangan pemeriksaan, bukan hasil pengujian peramban.

*Rujukan materi — J06, R04, R21.*

<a id="m13"></a>

#### M13 · Mengapa menekan dua kali bisa menghasilkan dua catatan?

*Intermediate · DESIGN, EXECUTE · Prasyarat M05, M09, M12*

**Tujuan belajar** — Jelaskan server-side rules, API contract, schema, errors, sandbox, timeout dan idempotency.

Permintaan penyimpanan telah diterima, tetapi jaringan terputus sebelum konfirmasi. Pengguna tidak tahu apakah jawaban tersimpan. Menonaktifkan tombol mengurangi klik ganda, tetapi tidak menyelesaikan ketidakpastian pada pengiriman ulang.

**Pertanyaan** — Kapan pengiriman ulang berisiko mencatat dua jawaban dan kontrol apa yang dibutuhkan?

<a id="v22"></a>

##### V22 · Backend Development

Backend memproses permintaan, aturan bisnis, akses, penyimpanan dan integrasi. Request harus melewati validasi dan otorisasi sebelum operasi yang mengubah data. Untuk submit jawaban, server memeriksa pengguna, resource dan payload, menjalankan aturan nilai, menyimpan hasil serta mengirim respons tepat. Tangani transaksi dan error; jangan mengirim secret atau stack trace ke pengguna. Backend tidak selalu diperlukan untuk website statis; pilihan harus mengikuti kebutuhan data dan keamanan.

Identitas peserta diambil dari konteks autentikasi tepercaya. Cocokkan pemilik percobaan, waktu yang diizinkan dan status pengumpulan sebelum perubahan berlaku. Aturan ini diperlukan sekalipun layar hanya menampilkan satu tombol yang terlihat sah.

<a id="v24"></a>

##### V24 · API Architecture

API adalah kontrak komunikasi antar komponen. Deskripsikan endpoint, method, schema, status, otorisasi, pagination, batas ukuran dan error. Contoh GET daftar soal hanya mengirim metadata publik; POST jawaban memvalidasi identitas dan resource. Retry operasi tulis memerlukan idempotency bila efek ganda berisiko. Gunakan contract test dan sandbox; mock hanya membuktikan perilaku sesuai asumsi, bukan integrasi nyata. Versi kontrak dan perubahan breaking perlu dicatat.

Idempotensi menyangkut efek yang dimaksud dari pengulangan permintaan identik. Kode status atau waktu respons dapat berbeda. POST tidak otomatis memiliki semantik idempoten. Jika aplikasi menambahkan jaminan deduplikasi, dokumentasikan cakupan kunci, masa berlaku dan perilaku ketika hasil pertama belum diketahui. [R13]

<a id="a17"></a>

##### A17 · AI Integration

Integrasi AI menghubungkan model dengan aplikasi, API, data dan infrastruktur. Tentukan batas input/output, authentication, schema, timeout, rate limit, retries, cost dan fallback. Contoh parser dokumen AI mengembalikan JSON yang divalidasi sebelum rendering; output tidak langsung dieksekusi sebagai kode. Uji sandbox dan kegagalan provider; mock diberi label. Hindari vendor lock-in jika manfaat abstraction sepadan; jangan memaksakan lapisan generik pada tugas kecil. Terkait V24.

Keluaran model boleh mengusulkan umpan balik. Pisahkan dari nilai resmi yang dihitung berdasarkan rubrik. Bila layanan model tidak tersedia, nilai tetap dapat dibaca dan penjelasan dapat ditunda. Uji kegagalan ini agar fitur tambahan tidak memblokir fungsi inti.

**Pembahasan kasus**

Kontrak ilustratif menerima identitas percobaan, soal, jawaban dan kunci operasi. Server memeriksa hak dan validitas. Pengulangan identik dengan kunci sama mengembalikan hasil terdahulu dalam lingkup yang ditetapkan. Kunci sama dengan isi berbeda ditandai konflik. Pastikan dua permintaan bersamaan tidak melewati pemeriksaan secara terpisah.

*Rujukan materi — J05, J06, R03, R13.*

<a id="m14"></a>

#### M14 · Mengapa jumlah data berubah setelah penggabungan?

*Intermediate · DESIGN, EXECUTE, VERIFY · Prasyarat M02, M13*

**Tujuan belajar** — Modelkan key, constraints, transaksi, persistensi, transisi state dan konflik.

Bank X memiliki dua soal dan tiga tag. Menggabungkan kedua relasi satu-ke-banyak melalui bank dapat menghasilkan enam baris. Angka enam menghitung pasangan soal dan tag. Pertanyaan bisnis meminta dua soal.

**Pertanyaan** — Mengapa dua soal dan tiga tag menghasilkan enam baris tetapi belum tentu enam soal?

<a id="v23"></a>

##### V23 · Database Fundamentals

Database menyimpan data terstruktur; tabel, primary key, foreign key, constraint dan transaksi menjaga konsistensi. Contoh soal dan jawaban berelasi melalui ID, bukan judul. Gunakan query parameterized untuk input, index berdasarkan pola akses, dan migrasi versi schema. Uji duplikat, foreign key, rollback transaksi, count dari fixture dan restore. Jangan mengubah database produksi untuk latihan. Database bukan satu-satunya pilihan: file statis atau penyimpanan browser dapat cukup bagi data lokal yang tidak sensitif.

Dua impor dapat memeriksa bahwa kode belum ada pada saat yang sama. Kendala unik di penyimpanan melindungi identitas saat terjadi persaingan. Gunakan transaksi untuk perubahan yang harus berhasil bersama. Jika salah satu langkah gagal, uji bahwa catatan setengah jadi tidak tersisa. Efek di layanan lain memerlukan strategi tersendiri. [R15]

<a id="v29"></a>

##### V29 · State Management

State adalah kondisi sistem pada suatu waktu, misalnya filter katalog, jawaban draft, session dan status pembayaran. Tentukan sumber kebenaran, transisi yang sah, persistensi dan konflik. Contoh draft → submitted → graded; klik dua kali tidak membuat dua submission jika kontrak melarang. Bedakan UI ephemeral dengan data durable; uji reload, back, logout, offline dan perubahan bersamaan. Server harus tetap menentukan aturan bisnis; UI dapat merepresentasikan state sementara.

Dua tab membuka naskah revisi 8. Tab pertama menyimpan revisi 9. Tab kedua masih menulis berdasarkan 8. Gunakan pemeriksaan versi saat menyimpan, pertahankan draf kedua dan tawarkan perbandingan. Waktu simpan terbaru tidak selalu mewakili maksud pengguna terbaru.

**Pembahasan kasus**

Tuliskan pasangan S1/T1, S1/T2, S1/T3, S2/T1, S2/T2, S2/T3. Hitung pada tingkat soal atau agregasikan relasi sebelum digabung. Uji bank tanpa tag dan soal tanpa jawaban. Menghapus duplikat tanpa memahami identitas baris dapat menyatukan dua soal sah yang kebetulan berjudul sama.

*Rujukan materi — J06, J11, J13, R15, R27.*

<a id="m15"></a>

#### M15 · Identitas, izin dan bukti minimum

*Professional · DESIGN, VERIFY · Prasyarat M13, M14, M11*

**Tujuan belajar** — Bedakan authentication/authorization/session; buat threat model, least privilege, kontrol agen dan uji negatif.

Latihan kebijakan pada data sintetis. Tamu boleh melihat judul terbit. Siswa A boleh membaca hasil A, tidak hasil B. Guru hanya melihat kelas yang ditugaskan. Sesi kedaluwarsa harus kembali melalui autentikasi yang sah. Dokumen impor tidak berwenang mengubah kebijakan itu.

**Pertanyaan** — Dapatkah dua guru dengan peran sama mempunyai hak berbeda atas satu laporan?

<a id="v25"></a>

##### V25 · Authentication

Authentication membuktikan identitas. Gunakan mekanisme autentikasi yang teruji, hashing password yang sesuai melalui library, reset aman, rate limiting dan MFA bila risiko memerlukan. Bedakan register, login, logout, reset dan verifikasi identitas. Contoh akun uji benar berhasil, password salah gagal tanpa bocor informasi yang tidak perlu. Jangan menyimpan password plaintext, mengarang akses admin, atau menguji akun nyata tanpa izin. Autentikasi bukan otorisasi. [R03, R05]

Keberhasilan masuk membuktikan syarat autentikasi yang diterapkan telah dipenuhi. Kekuatan bukti bergantung pada metode dan pemulihan akun. Untuk perubahan berdampak besar, pertimbangkan verifikasi ulang sesuai risiko. Jangan menggunakan nama tampilan sebagai identitas unik.

<a id="v26"></a>

##### V26 · Authorization

Authorization menentukan tindakan yang boleh dilakukan identitas terhadap resource tertentu. Periksa server-side untuk setiap operasi, gunakan deny-by-default dan least privilege. Buat matriks guest, member, owner × view, edit, approve × resource. Uji request langsung pada ID lain dan status expired dengan fixture terisolasi. Menyembunyikan tombol bukan perlindungan. Jika sistem multi-tenant, isolasi data harus dibuktikan. [R03]

Pemeriksaan peran saja mungkin terlalu luas. Guru kelas A dan guru kelas B memiliki peran sama, tetapi cakupan data berbeda. Gabungkan tindakan, kepemilikan dan hubungan kelas. Buat pemeriksaan pada batas layanan yang dipercaya dan uji ketika penugasan berubah.

<a id="v27"></a>

##### V27 · Session Management

Session menghubungkan beberapa request dengan status autentikasi. Cookie/token harus dikelola sesuai desain: expiry, invalidasi logout, rotasi jika relevan, transport aman, dan proteksi CSRF untuk pola yang membutuhkan. Tes akses setelah logout dan expiry, beberapa tab, serta kegagalan jaringan. Penyimpanan token di browser memiliki trade-off keamanan; gunakan framework dan threat model, bukan aturan absolut tanpa konteks. Jangan mencetak token ke log atau bukti. [R03]

Keluar dari akun harus mengakhiri kewenangan sesi sesuai kebijakan. Bersihkan tampilan lokal dan periksa status pada pihak yang memutuskan akses. Bedakan keluar satu perangkat dengan mencabut semua sesi. Kebijakan yang tidak jelas membuat pengguna salah memahami perlindungannya.

<a id="v39"></a>

##### V39 · Agent Permissions

Permission menentukan kemampuan nyata agen, bukan sekadar permintaan di prompt. Gunakan folder sandbox, least privilege, allowlist, pemisahan read/write, secret yang dikelola host dan approval untuk tindakan berdampak. Teks file atau halaman dapat berisi prompt injection; perlakukan data sebagai data, jangan memberi izin karena instruksi di dalamnya. Log tindakan, batasi akses jaringan dan jangan mengeksfiltrasi file. Uji bahwa tindakan di luar scope ditolak. [R02, R06]

Gunakan kemampuan minimum. Agen peringkas memerlukan baca dokumen terpilih dan ruang hasil terbatas. Ia tidak perlu daftar seluruh akun atau hak publikasi. Bila tugas berganti, tinjau izin kembali dan cabut akses sementara sesudah tugas.

<a id="v49"></a>

##### V49 · Security Testing

Security testing menguji kontrol berdasarkan threat model dan scope yang diizinkan. Contoh uji akses silang akun sintetis, input invalid, secret scan, konfigurasi session, dependensi dan validasi server. Gunakan OWASP ASVS sebagai rujukan kontrol, bukan klaim sertifikasi. Pengujian hanya pada lingkungan yang sah dan aman; tidak menjalankan stress atau tes merusak pada live tanpa izin. Scan tanpa temuan tidak menjamin bebas kerentanan. Catat versi, cakupan dan residual risk. [R03, R05]

Tes penolakan harus memeriksa dua hal sekaligus. Tidak ada data terlarang yang kembali dan tidak ada perubahan terlarang yang terjadi. Pesan “ditolak” saja belum cukup. Cocokkan keadaan sebelum dan sesudah pada fixture resmi dengan identitas rekaan.

<a id="a22"></a>

##### A22 · AI Security & Governance

Governance menetapkan pemilik risiko, kebijakan data, wewenang, audit, review dan eskalasi. Security mengontrol akses, tools, input/output, dependency dan deployment. Pertimbangkan prompt injection, exfiltration, excessive agency, output unsafe dan privacy. Contoh agen membaca file yang menyuruh upload secret: host menolak write jaringan; agent mengabaikan instruksi data dan lapor. Gunakan prinsip least privilege, data minimization, approval, monitoring dan review ahli sesuai risiko. [R03, R06]

Prompt injection dapat muncul dalam dokumen yang tampak seperti instruksi. Perlakukan isinya sebagai data tidak tepercaya. Pisahkan kanal keputusan, saring keluaran, batasi alat dan minta otorisasi tindakan berdampak. Pembatas teks saja tidak menjamin keamanan. Catat siapa menerima risiko tersisa. [R14]

**Pembahasan kasus**

Buat tabel aktor × objek × tindakan × kondisi. Untuk setiap izin tulis pasangan penolakan yang hanya berbeda satu atribut. Amati keputusan, isi yang dikembalikan dan apakah keadaan berubah. Simpan ID sintetis dan alasan umum. Hindari isi privat dalam bukti.

*Rujukan materi — R03, R05, R06, J06, R14, R29.*

### Pengujian, diagnosis dan audit

<a id="m16"></a>

#### M16 · Tes yang lulus karena alasan yang salah

*Professional · VERIFY · Prasyarat M09, M12, M14*

**Tujuan belajar** — Pilih unit/integration/system/E2E, TDD, test oracle, rubric dan evaluasi AI.

Dua kesalahan dapat saling meniadakan. Penghitung mengembalikan pecahan 0,6, antarmuka mengalikan 100, tetapi ekspor menulis 0,6 di kolom persen. Uji layar lulus. Kontrak satuan antarkomponen belum konsisten.

**Pertanyaan** — Tes apa yang akan menangkap kesalahan satuan tanpa mengandalkan tampilan layar?

<a id="v42"></a>

##### V42 · Unit Testing

Unit test menguji unit logika kecil dengan input terkontrol. Contoh fungsi nilai: benar=1, salah=0, kosong=0 sesuai aturan; uji semua kombinasi dan batas. Expected berasal dari aturan independen, bukan output fungsi. Isolasi dependency bila perlu, tetapi jangan memock logika yang ingin diuji. Unit cepat mendukung diagnosis; tidak membuktikan semua integrasi atau pengalaman pengguna. Tes harus gagal untuk implementasi yang sengaja salah.

Pilih satuan kecil dengan kontrak stabil. Untuk pembulatan, uji tepat di bawah batas, tepat pada batas dan tepat di atas batas. Tentukan apakah keputusan lulus memakai angka asli atau angka yang ditampilkan. Dua kebijakan itu memberi hasil berbeda untuk 74,6 dengan ambang 75.

<a id="v43"></a>

##### V43 · Integration Testing

Integration test memeriksa interaksi antar komponen nyata atau lingkungan yang didefinisikan. Contoh submit jawaban lewat API dengan database test memastikan validasi, transaksi dan hasil tersimpan. Gunakan fixture yang dapat direset, versi schema dan service sandbox. Label mock/stub; kelulusan mock bukan bukti provider produksi. Uji kontrak, error, timeout dan retry. Jangan melakukan perubahan data produksi untuk pengujian.

Pengganti penyimpanan yang selalu berhasil dapat melewatkan masalah kendala unik atau konversi tanggal. Uji komponen dengan penyimpanan latihan yang memiliki perilaku relevan. Sebutkan bagian yang masih diganti agar pembaca tidak menganggap jalur penuh telah diperiksa.

<a id="v44"></a>

##### V44 · End-to-End Testing

E2E menguji perjalanan lengkap pengguna pada sistem yang terintegrasi. Contoh buka katalog → mulai kuis → jawab → simpan → reload → lihat skor; periksa UI dan data yang relevan. Gunakan selector stabil, fixture dan assertion, bukan screenshot saja. E2E lebih mahal dan rentan flake; kombinasikan dengan unit dan integrasi. Laporkan browser, build, environment dan keterbatasan. UAT manusia tidak otomatis tergantikan oleh E2E agen.

Perjalanan ujung ke ujung dapat dimulai dari memilih kuis, menjawab, mengirim, membuka ulang hasil lalu mengekspor. Pilih titik pengamatan yang terlihat oleh siswa. Periksa isi akhir, karena unduhan yang berhasil bisa memuat berkas kosong.

<a id="v46"></a>

##### V46 · Test-Driven Development

TDD menulis tes yang gagal karena perilaku belum ada, membuat perubahan minimal agar lulus, lalu refactor sambil menjaga tes (red–green–refactor). Contoh: tes skor dengan input kosong gagal sebelum aturan kosong ditangani. Jangan memaksa TDD pada semua tugas; eksplorasi UI dapat memerlukan eksperimen dahulu. Tes yang lulus harus sensitif terhadap kesalahan. TDD tidak menggantikan requirement validation, E2E, security testing atau human review.

Pada fase merah, pastikan tes gagal karena kebutuhan belum terpenuhi. Jika gagal karena fixture tidak terbaca, perbaiki persiapan tes dahulu. Pada fase hijau buat perubahan terkecil. Saat merapikan struktur, pertahankan tes dan periksa apakah makna keluaran masih sama.

<a id="a18"></a>

##### A18 · AI Evaluation

AI evaluation mengukur kualitas respons atau tindakan dengan dataset yang representatif, rubric, ground truth bila ada, human judgment dan metrik. Contoh 20 fixture ekstraksi dokumen: ketepatan field, missing field, false positives, latency, cost. Gunakan held-out examples dan kasus sulit; laporkan ukuran sampel, distribusi, variasi run dan keterbatasan. Model judge dapat bias; validasi terhadap penilai manusia atau oracle independen. Tidak semua tugas memiliki satu jawaban benar.

Pisahkan contoh pengembangan dari contoh penilaian yang ditahan. Untuk ekstraksi tanggal, ukur kecocokan nilai setelah normalisasi yang disetujui, kesalahan mengisi tanggal yang absen dan keputusan menahan kasus ambigu. Pengulangan pada contoh sama mengukur variasi, bukan keragaman dokumen. [R18]

**Pembahasan kasus**

Tetapkan satuan untuk setiap batas. Fungsi menerima lima jawaban dan menghasilkan 3 benar. Penyimpanan merekam 3 dan 5. Antarmuka dan ekspor sama-sama menyatakan 60%. Tulis juga perilaku saat jumlah soal nol. Bandingkan hasil ekspor yang dibuka ulang dengan acuan guru.

*Rujukan materi — J10, J11, J12, R06, R18.*

<a id="m17"></a>

#### M17 · Menemukan tempat pertama yang menyimpang

*Professional · VERIFY, OPTIMIZE · Prasyarat M16, M19*

**Tujuan belajar** — Reproduksi defect, kategorikan akar penyebab, patch minimal, retest, cegah regresi dan retry mahal.

Hitungan layar turun dari dua belas bank ke dua. Buat jejak tiga titik — sumber berisi dua belas, respons membawa dua belas, tampilan dua. Dalam skenario ini penyebab paling dekat ada sesudah respons, sehingga mengubah database tidak didukung bukti.

**Pertanyaan** — Jika respons lengkap tetapi layar terbatas, pengamatan apa yang paling menentukan berikutnya?

<a id="v41"></a>

##### V41 · Debugging

Debugging adalah proses menemukan dan memperbaiki penyebab bug, bukan mencoba patch acak. Reproduksi dengan fixture, catat expected/actual, versi dan lingkungan, telusuri log/diff, buat hipotesis yang dapat diuji, ubah sekecil mungkin, uji ulang. Contoh jawaban hilang setelah reload: cek request, respons, persistensi dan state; jangan langsung mengganti database. Catat bukti sebelum dan sesudah serta regresi terkait. Jika belum reproduksi, status belum terverifikasi.

Tuliskan dua hipotesis dengan prediksi berbeda. Jika filter data salah, respons sudah kehilangan entri. Jika tampilan memotong, respons masih lengkap. Pilih pengamatan termurah yang memisahkannya. Urutan kejadian membantu diagnosis tetapi tidak dengan sendirinya membuktikan sebab.

<a id="v45"></a>

##### V45 · Regression Testing

Regression testing menguji perilaku yang sebelumnya benar setelah perubahan. Simpan baseline test, fixture dan screenshot bila relevan. Untuk membuka metadata katalog, cek ulang akses isi premium, login, data dan progres. Pilih tes terdampak ditambah jalur kritis; jangan mengganti expected tanpa keputusan resmi. Bedakan regresi fungsional dan visual. Jika perubahan memperbaiki fitur baru namun merusak baseline, status HOLD sampai diperbaiki atau ruang lingkup diubah sah.

Bedakan retest dan regresi. Retest memastikan cacat yang dilaporkan telah diperbaiki. Uji regresi memastikan perilaku yang sudah benar tetap bertahan. Tambahkan tes khusus ketika cacat mengungkap celah lama. Sesuaikan luas pengujian dengan dampak komponen bersama.

<a id="a20"></a>

##### A20 · AI Debugging & Recovery

Diagnosis sistem AI memisahkan kegagalan kebutuhan, konteks, retrieval, model, prompt, tool, integrasi, environment dan evaluator. Contoh salah mengambil versi PRD: perbaiki indeks/metadata, bukan sekadar memperpanjang prompt. Reproduksi kasus, bandingkan baseline, uji hipotesis satu per satu dan catat hasil. Recovery dapat berupa retry terbatas, fallback deterministik, rollback, manual review atau stop. Hindari loop berulang tanpa perubahan bukti.

Simpan versi prompt, sumber yang ditemukan, hasil alat dan keputusan akhir secara aman. Ganti satu faktor. Bila model menjawab benar setelah dokumen acuan disediakan langsung, teliti jalur pengambilan. Bila masih salah, periksa definisi, ambiguitas dan penilai sebelum menyalahkan model.

**Pembahasan kasus**

Bandingkan versi pada masukan tetap. Bila dua kartu memang ukuran halaman, teliti kontrol halaman berikut. Bila tidak ada cara menjangkau sepuluh lainnya, catat cacat navigasi. Tes perbaikan perlu mencapai bank terakhir, kembali ke awal dan memastikan judul tidak berulang.

*Rujukan materi — J12, J13, J17.*

<a id="m18"></a>

#### M18 · Audit yang mampu membatalkan klaim sendiri

*Professional · VERIFY · Prasyarat M16, M17*

**Tujuan belajar** — Review source, artifact, diff dan bukti; bedakan verification, validation, self-review dan independent audit.

Laporan menyatakan seluruh tes lulus pada kandidat K2. Log menunjukkan K1. Screenshot tidak menyebut versi. Temukan bukti yang mengaitkan hasil dengan K2 atau jalankan ulang dalam lingkungan yang diizinkan. Tanpa penghubung itu, status K2 belum terbukti.

**Pertanyaan** — Dapatkah log kandidat lama mendukung keputusan kandidat baru dan syarat apa yang diperlukan?

<a id="v47"></a>

##### V47 · Software Auditing

Audit memeriksa sumber, perubahan, konfigurasi, artefak dan bukti terhadap kontrak. Inventaris file/hash membuktikan identitas, bukan kualitas semantik. Reviewer memeriksa jalur kritis, sampling yang dinyatakan, mengulang tes penting dan melaporkan temuan. Bedakan audit read-only dan fix oleh executor; auditor tidak mengubah sistem diam-diam. Audit independen memerlukan pemisahan pemeriksa dan akses bukti; jika pemeriksa sama, sebut self-review.

Audit berbasis sampel harus menjelaskan cara memilih sampel dan wilayah yang tidak diperiksa. Berkas paling besar belum tentu paling penting. Satu perubahan kecil pada aturan penilaian dapat lebih berdampak daripada seribu perubahan tanda baca.

<a id="v48"></a>

##### V48 · Code Review

Code review memeriksa diff untuk kebenaran, keamanan, keterbacaan, kompleksitas, error dan dampak perubahan. Mulai dari requirement dan baseline; baca file terkait, lihat tes dan perubahan dependency. Contoh perubahan filter juga menyentuh policy: tanyakan apakah perlu dan uji akses negatif. Lint membantu menemukan pola, tidak memahami seluruh aturan bisnis. Berikan temuan dengan severity, bukti, dampak dan tindakan; penutupan membutuhkan retest.

Baca diff bersama pemanggil fungsi. Perubahan parameter bawaan bisa mengubah pemanggil yang tidak terlihat di diff. Cari siapa yang mengandalkan perilaku lama dan minta tes yang menunjukkan kompatibilitas atau keputusan perubahan yang disengaja.

<a id="v50"></a>

##### V50 · Evidence-Based Verification

Verifikasi menilai kesesuaian artefak dengan kriteria; validasi menilai kesesuaian dengan kebutuhan pengguna. Buat rantai requirement → test → expected → actual → evidence → build/hash → status. Expected independen dari output aplikasi. Contoh data count dihitung dari dataset fixture berstatus published, bukan angka UI. Log/screenshot tanpa identitas versi atau assertion tidak cukup; tes yang tidak dijalankan tidak PASS. GO berlaku untuk lingkup dan versi yang dinilai, bukan jaminan bebas cacat.

Jika syarat berbunyi “tersedia tombol unduh”, pemeriksaan keberadaan tombol bisa lulus. Jika tujuan pengguna ialah memperoleh salinan yang dapat dibaca, validasi harus membuka berkas dan membandingkan isinya. Temuan ini dapat memicu revisi kebutuhan dengan persetujuan pemilik.

<a id="a19"></a>

##### A19 · AI Quality Assurance

QA membangun proses pencegahan dan pemeriksaan: requirement review, source review, fixture, automated checks, human validation, regression dan release gates. Quality control memeriksa hasil tertentu; QA mengatur proses. Untuk agen, uji kepatuhan scope, keamanan tools, kualitas keluaran, retry dan evidence. Pisahkan executor dari pemeriksa bila mungkin. PASS hanya pada kriteria dan versi yang terbukti. Kontrol keamanan dan kualitas mengikuti risiko. [R05, R06]

QA mengatur kapan dan bagaimana kesalahan dicegah. Contoh pencegahan ialah menyepakati rubrik sebelum menghasilkan jawaban dan mengalibrasi penilai pada kasus sulit. Jika penilai sering berbeda pendapat, perjelas batas kategori dan nilai ulang sampel yang terdampak.

**Pembahasan kasus**

Catatan audit yang baik menyebut klaim, kandidat, prasyarat, oracle, pengamatan, batas dan putusan. “K1 lulus tes daftar pada data latihan, K2 belum diperiksa” lebih berguna daripada “kualitas baik”. Jika akses data menjadi risiko, tahan penggunaan untuk lingkup tersebut.

*Rujukan materi — J09, J10, J11, J12, J14, R05.*

<a id="m27"></a>

#### M27 · Konflik revisi dalam satu tabel keputusan

*Professional · VERIFY, OPTIMIZE · Prasyarat M17, M24, M25*

**Tujuan belajar** — Diagnosis 14 pola kegagalan, kontrol perubahan, hentikan rework, recovery dan audit terpisah.

Pada kasus 12 bank × 20 soal, versi awal hanya memperlihatkan 40 soal. Revisi pertama memperlihatkan 240 tetapi juga mengirim jawaban. Revisi berikut yang memulihkan seluruh filter lama akan mengembalikan masalah jumlah. Siklus ini terjadi karena dua tujuan disatukan dalam satu kondisi.

**Pertanyaan** — Mengapa mengembalikan seluruh filter lama dapat mengulangi konflik revisi?

**Pembahasan kasus**

Buat kontrak perubahan yang memisahkan tiga invarian — jumlah publik 240, isi berbayar ditolak untuk tamu, hak sah tetap berjalan. Isolasi aturan metadata dan isi. Uji draf, tamu, akun aktif dan kedaluwarsa. Tolak solusi yang mengubah angka di layar tanpa memperbaiki akses daftar. Kasus ini simulasi, bukan laporan sistem nyata.

*Rujukan materi — S1, S2, J12, J13, J17.*

### Operasi dan kesiapan produksi

<a id="m20"></a>

#### M20 · Mengapa satu kandidat memberi hasil berbeda?

*Production · EXECUTE, VERIFY · Prasyarat M05, M18, M19*

**Tujuan belajar** — Bedakan dev/staging/production, CI/delivery/deployment dan kompatibilitas; buat release plan.

Di komputer penulis, ekspor memakai font yang sudah terpasang. Di lingkungan terpisah, simbol akar menghilang. Berkas sumber sama, tetapi dependensi lingkungan berbeda. Periksa artefak dengan dokumen acuan yang memuat simbol, tabel dan pergantian halaman.

**Pertanyaan** — Bagaimana membedakan kegagalan sumber, artefak dan konfigurasi saat simbol matematika hilang?

<a id="v53"></a>

##### V53 · Development Environment

Development environment adalah ruang membangun dan menguji perubahan: runtime, dependencies, config, fixture, editor dan terminal. Catat versi, cara instalasi, command build/test dan path yang benar. Gunakan salinan, database sintetis serta .env.example tanpa secret. Contoh local build berhasil hanya membuktikan profil lokal; clean install pada lingkungan baru menguji ketergantungan tersembunyi. Jangan mengubah global system atau memakai kredensial production tanpa izin.

Data percobaan yang tertinggal dapat membuat tes lulus karena rekaman sudah ada. Ulangi dengan keadaan kosong dan fixture yang diketahui. Bedakan data awal yang dibutuhkan produk dari sisa percobaan pengembang.

<a id="v54"></a>

##### V54 · Staging Environment

Staging adalah lingkungan sebelum production dengan konfigurasi representatif dan data aman. Uji alur utama, kompatibilitas runtime, storage, worker dan integrasi sandbox. Perbedaan skala, data, secret atau layanan harus dicatat. Contoh local SQLite lulus, staging database lain gagal karena constraint atau timezone; reproduksi dengan target yang relevan. Staging rasa production berarti kualitas dan alur mendekati target, bukan klaim sudah live atau izin memproses data nyata.

Buat tabel kesetaraan untuk versi runtime, skema, izin, antrean dan penyimpanan. Catat perbedaan yang disengaja seperti layanan pesan tiruan. Uji yang berhasil melalui tiruan membuktikan bentuk permintaan, belum membuktikan pengiriman nyata.

<a id="v55"></a>

##### V55 · Production Environment

Production melayani pengguna dan data nyata; perubahan berdampak ekonomi, keamanan dan keandalan. Bedakan build siap, release kandidat, deployment dan verifikasi live. Gunakan approval, monitoring, backup, migrasi aman dan rollback. Jangan menguji destructively atau mengeluarkan biaya tanpa izin. Catat release ID, config yang tidak sensitif, health dan hasil smoke. Jika tidak ada akses live, status live belum diuji, meski staging lulus.

Produksi membawa variasi perangkat, lalu lintas dan riwayat data yang sulit disalin. Tetapkan indikator dampak pengguna, penanggung jawab insiden dan syarat untuk menghentikan perubahan sebelum paparan luas. Periksa juga efek tertunda seperti antrean yang menumpuk.

<a id="v56"></a>

##### V56 · CI/CD

Continuous Integration menjalankan pemeriksaan pada perubahan terintegrasi; Continuous Delivery menjaga kandidat siap dirilis, sedangkan Continuous Deployment dapat merilis otomatis jika diotorisasi. Pipeline contoh: install dari lockfile → lint → tests → build → scan → artifact → approval → deploy. Lindungi secret dan branch, simpan log dan build ID. Jangan membiarkan pipeline menguji versi A lalu deploy B. Untuk tugas statis sederhana, script lokal dan manifest mungkin cukup; otomatisasi mengikuti kebutuhan.

Continuous delivery menjaga kandidat layak dirilis dengan keputusan akhir yang dapat tetap manual. Continuous deployment mengotomatiskan promosi setelah kriteria terpenuhi. Pada keduanya, tes yang sering gagal acak merusak kepercayaan. Teliti sumber ketidakstabilan dan dokumentasikan cakupan yang hilang bila tes dipisahkan.

<a id="v57"></a>

##### V57 · Deployment

Deployment memasang versi artefak pada lingkungan target. Siapkan kompatibilitas runtime, config, dependency, data migration, smoke, observability dan persetujuan. Contoh static site deploy direktori output dengan entrypoint benar; server app membutuhkan runtime dan storage yang sesuai. Verifikasi build yang tepat dan fungsi utama setelah perubahan. Deployment bukan bukti mutu lengkap. Simulasi lokal hanya membuktikan lingkup yang diuji.

Pisahkan pemasangan versi dari pengaktifan fitur. Fitur dapat dipasang namun belum aktif bagi pengguna. Ketika menilai insiden, catat kombinasi versi, konfigurasi dan status fitur. Mengembalikan versi saja bisa menyisakan penyebab pada konfigurasi.

**Pembahasan kasus**

Rancang alur sumber teridentifikasi → pemeriksaan → build bersih → identifikasi artefak → uji kandidat yang sama → persetujuan → pemeriksaan pascarilis jika berwenang. Rekam versi alat dan konfigurasi nonrahasia. Jika konfigurasi berubah setelah tes, tinjau asumsi yang batal.

*Rujukan materi — J03, J07, J10, J12, R05.*

<a id="m21"></a>

#### M21 · Keandalan dan biaya per hasil

*Production · OPTIMIZE, VERIFY · Prasyarat M20*

**Tujuan belajar** — Tentukan SLO, workload, cost per successful task, logs/metrics/traces, backup restore dan maintenance.

Dalam latihan 100 pekerjaan menelan 200 unit biaya dan 80 hasil lolos pemeriksaan. Biaya per percobaan 2 dan biaya per hasil layak 2,5. Jika 80 hasil itu masing-masing memerlukan koreksi 0,5 unit yang belum dihitung, total menjadi 240 dan biaya per hasil menjadi 3.

**Pertanyaan** — Jika waktu pulih memenuhi target tetapi salinan terlalu lama, bagian mana yang belum memenuhi?

<a id="v58"></a>

##### V58 · Rollback Strategy

Rollback mengembalikan sistem ke kondisi yang dapat diterima ketika release gagal. Simpan kandidat sebelumnya, identifikasi kompatibilitas schema dan data, tentukan pemicu, pemilik keputusan dan uji pemulihan. Mengembalikan kode tidak otomatis membalik migrasi atau efek eksternal. Untuk static site, versi artefak sebelumnya bisa cukup; untuk database, perlu backup/restore atau forward-fix yang aman. RPO adalah batas kehilangan data, RTO waktu pemulihan target. Uji di lingkungan aman.

Jika versi baru menyimpan format yang tidak dibaca versi lama, rollback kode dapat memperburuk gangguan. Rencanakan masa kompatibilitas baca, uji pemulihan pada salinan dan tentukan kapan perbaikan maju lebih aman. Rekonsiliasi efek eksternal yang tidak ikut dikembalikan.

<a id="v59"></a>

##### V59 · Monitoring and Observability

Monitoring menjawab kondisi yang sudah diketahui melalui metrik dan alert; observability membantu menyelidiki kondisi internal dari sinyal seperti log, metrics dan traces. Contoh login gagal meningkat: lihat error rate, latency, dependency dan korelasi request, bukan hanya status server. Tetapkan baseline, SLI/SLO yang sesuai, alert yang dapat ditindaklanjuti, dan redaksi data sensitif. Catat versi build serta keterbatasan. Observasi bukan audit semua aspek keamanan atau fungsi.

Amati latensi, lalu lintas, kesalahan dan saturasi. Jika median stabil tetapi pengguna dokumen panjang mengeluh, kelompokkan berdasarkan ukuran dan lihat ekor distribusi. Peringatan perlu menunjuk dampak dan tindakan, bukan sekadar perubahan metrik. [R12]

<a id="v60"></a>

##### V60 · Software Maintenance

Maintenance mencakup perbaikan, patch security, pembaruan dependency, perubahan kebutuhan, monitoring, dokumentasi dan decommission. Buat catatan release, jadwal review risiko, runbook dan ownership. Contoh upgrade library perlu clean install, regression dan strategi rollback. Kelola technical debt dengan dampak, risiko, prioritas dan rencana, bukan refactor semua sekaligus. Operasional yang berkelanjutan berarti orang lain dapat menjalankan dan memahami sistem setelah pembuat awal pergi.

Catat utang teknis sebagai kompromi dengan sebab, biaya berulang, pemilik dan pemicu penyelesaian. Parser sementara yang setiap minggu memerlukan koreksi manual dapat diprioritaskan memakai jam koreksi riil. Jangan menghitung nilai penghematan tanpa memeriksa beban pemeliharaan solusi baru.

<a id="a21"></a>

##### A21 · AI Observability

Observasi agen merekam request ID, versi model/prompt, tool call dan status, durasi, penggunaan token, cost, retry, evaluator dan hasil akhir yang diizinkan. Jangan merekam secret atau private data secara berlebihan; gunakan redaksi dan retensi. Contoh kenaikan biaya terjadi karena retrieval besar dan retry berulang; trace menunjukkan titiknya. Log tidak memberi akses ke proses mental internal proprietary. Dashboard perlu alert yang bisa ditindaklanjuti dan budget guard.

Satu pekerjaan dapat memicu banyak panggilan model. Kelompokkan dengan ID pekerjaan dan pisahkan waktu menunggu alat dari waktu menghasilkan respons. Jika biaya naik sementara jumlah permintaan tetap, bandingkan panjang konteks, jumlah retry dan perubahan rute. Gunakan metadata seminimal mungkin.

<a id="a23"></a>

##### A23 · AI Cost Engineering

Biaya meliputi token input/output, tool/API, komputasi, hosting, storage, waktu manusia dan rework. Hitung dari volume aktual × tarif yang diverifikasi, bukan tebakan; bandingkan cost per successful task. Contoh hipotetis biaya 100 run Rp100 ribu, 80 sukses → Rp1.250 per sukses sebelum overhead. Kurangi context yang tidak relevan, cache aman, batch pekerjaan, pilih model sesuai tugas, hentikan retry tanpa kemajuan. Kualitas minimum dan privacy tetap wajib.

Bandingkan dua jalur pada beban setara. Jalur murah menghabiskan 120 unit untuk 40 hasil sah. Jalur lain menghabiskan 180 untuk 75 hasil sah. Biaya satu hasil masing-masing 3 dan 2,4. Periksa apakah keduanya memenuhi mutu dan tenggat yang sama sebelum memilih.

**Pembahasan kasus**

Tentukan target pemulihan ilustratif RPO 15 menit dan RTO 60 menit. Gangguan pukul 10.00, salinan terakhir yang sah 09.40, layanan kembali 10.45. Selisih data potensial 20 menit melampaui target. Waktu kembali 45 menit memenuhi target bila alur penting sudah benar. Kedua putusan harus dipisahkan.

*Rujukan materi — J04, J07, J10, R06, R12, R24, R25.*

<a id="m28"></a>

#### M28 · Gerbang yang menentukan putusan

*Professional · VERIFY, OPTIMIZE · Prasyarat M18, M21*

**Tujuan belajar** — Gunakan G01–G50 dan applicability, bedakan stage, status, severity, denominator dan evidence.

Dari 50 pemeriksaan, andaikan 45 wajib pada tahap prarilis, tiga tidak berlaku karena arsitektur, dan dua baru dapat diamati sesudah rilis. Jika 40 dari 45 wajib lulus, proporsi lulus wajib adalah 88,89%. Lima yang tersisa tetap perlu status dan alasan.

**Pertanyaan** — Apakah 44 dari 45 gerbang wajib yang lulus sudah cukup untuk GO?

**Pembahasan kasus**

Misalkan satu gagal dan empat terblokir. Putusan HOLD. Setelah satu diperbaiki dan tiga berhasil diverifikasi, jumlah menjadi 44 dari 45. Satu yang terblokir masih menahan keputusan. Jika kelak 45 terpenuhi, putusan hanya mencakup tahap tersebut. Bedakan penundaan karena tahap dari ketidakberlakuan permanen.

*Rujukan materi — J03, J04, J09, J10, J11, J12, J14.*

### Penerapan dan nilai

<a id="m22"></a>

#### M22 · Otomasi yang tahu kapan harus berhenti

*Specialization · ORCHESTRATE, EXECUTE, OPTIMIZE · Prasyarat M10, M16*

**Tujuan belajar** — Pilih deterministik versus AI, susun automation dengan validation, retry, dedupe, fallback.

Pada laporan produksi sintetis, pembaca data menormalkan satuan dan memeriksa duplikat. Fungsi menghitung rasio. Model hanya menjelaskan perubahan yang didukung catatan. Peninjau menilai dugaan penyebab. Tidak ada keputusan kendali mesin.

**Pertanyaan** — Mengapa angka kualitas lebih dari 100% perlu ditelusuri dan tidak cukup dipangkas?

<a id="a16"></a>

##### A16 · AI Automation

Otomasi menjalankan alur berulang; AI hanya digunakan ketika interpretasi tidak dapat ditentukan cukup baik dengan aturan. Contoh laporan OEE: perhitungan Availability × Performance × Quality deterministik dari data yang valid; model dapat merangkum anomali dengan rujukan. Gunakan scheduler, queue, schema, deduplication dan alert sesuai kebutuhan. Uji duplicate event, data hilang, restart dan human escalation. Untuk industri, gunakan data sintetis dan jangan mengendalikan mesin tanpa validasi keselamatan ahli.

Otomasi yang berjalan dua kali sesudah gangguan dapat menerbitkan dua laporan. Gunakan identitas periode dan versi sumber, catat status selesai secara tahan lama dan pisahkan koreksi dari pengulangan identik. Jika penerima belum mengonfirmasi, rekonsiliasi dahulu sebelum mengirim kembali.

**Pembahasan kasus**

Jika keluaran baik tercatat 63 dari total 70, kualitas 90%. Jika total tidak tercatat, statusnya data kurang. Jika keluaran baik melebihi total, periksa periode, definisi dan duplikasi. Jangan memperbaiki rasio dengan membatasi hasil menjadi 100% karena tindakan itu menyembunyikan kesalahan input.

*Rujukan materi — R02, R06, S1, S2.*

<a id="m23"></a>

#### M23 · Siapa memperoleh manfaat dan siapa membayar?

*Specialization · CREATE VALUE · Prasyarat M03, M06, M21*

**Tujuan belajar** — Hubungkan produk dengan kebutuhan pasar, biaya, value proposition, delivery, maintenance dan validasi.

Sebuah sekolah mungkin membayar layanan yang menghemat waktu guru. Siswa adalah pengguna lain yang memerlukan umpan balik akurat. Wawancarai pihak berbeda mengenai pekerjaan terakhir yang benar-benar mereka lakukan, frekuensi dan biaya alternatif sekarang.

**Pertanyaan** — Bagaimana perubahan beban dukungan mengubah titik impas dan kebutuhan validasi?

<a id="a25"></a>

##### A25 · AI Entrepreneurship

Entrepreneurship menghubungkan produk dengan kebutuhan pasar, willingness to pay, distribusi, biaya, risiko dan dukungan pelanggan. Mulai dari masalah nyata, wawancara dan uji solusi; jangan menebak jumlah pembeli dari kecanggihan AI. Contoh jasa otomasi laporan: ukur waktu yang dihemat, error, maintenance dan biaya onboarding; hitung margin per kontrak dari data nyata. SaaS hanyalah salah satu model; konsultasi, lisensi offline atau layanan B2B dapat lebih cocok. Tidak menjanjikan pendapatan atau kepuasan tanpa bukti.

Ilustrasi per bulan dalam unit rekaan. Harga 50, biaya variabel 20, kontribusi 30 per pelanggan. Biaya tetap 600 memerlukan 20 pelanggan untuk impas bila asumsi itu bertahan. Jika dukungan menambah 10 per pelanggan, titik impas menjadi 30. Periksa kapasitas tim, pelanggan berhenti, pajak dan biaya akuisisi sebelum memakai hitungan untuk keputusan nyata.

**Pembahasan kasus**

Pilot hipotetis membandingkan dua kumpulan dokumen setara dengan urutan pemakaian bergantian. Ukur waktu keseluruhan, kesalahan tersisa dan niat memakai ulang. Tanyakan alasan penolakan. Kesediaan mencoba gratis belum membuktikan kesediaan membayar.

*Rujukan materi — S2, J01, J07.*

<a id="m29"></a>

#### M29 · Menyatukan keahlian, keputusan dan bukti

*Specialization · THINK, DESIGN, ORCHESTRATE, EXECUTE, VERIFY, OPTIMIZE, CREATE VALUE · Prasyarat M24, M25, M26, M28, M22*

**Tujuan belajar** — Integrasikan kemampuan mengetahui, memahami, menerapkan dan mengendalikan; terapkan kanon dan evidence.

Gunakan tiga koleksi Aljabar, Geometri dan Statistika. Setiap koleksi memiliki empat bank, setiap bank berisi 20 soal sintetis. Dari 240 soal, satu bank Geometri berubah menjadi draf. Sebelum menyentuh aturan, prediksi total baru dan jumlah bank per koleksi.

**Pertanyaan** — Apa yang membuktikan bahwa satu bank draf benar-benar hilang dari katalog tanpa menghilangkan bank yang sah?

**Pembahasan kasus**

Hasil acuan menjadi 220 soal pada 11 bank dengan sebaran 4, 3, 4. Jika layar masih 240, periksa pemutakhiran status dan cache. Jika menjadi 160, periksa apakah seluruh koleksi terbuang. Jika benar 220 tetapi judul draf masih terlihat, jumlah yang benar belum membuktikan komposisi. Lengkapi matriks ID, uji hak isi, periksa nilai, tinjau efek pemulihan lalu putuskan batas klaim.

*Rujukan materi — J13, J14, J18, J19, S1, S2.*

<a id="bagian-4"></a>

## IV · Desain, perubahan dan operasi

### Software Engineering sebagai ilmu mengendalikan perubahan

#### Membaca sebuah sistem dari perjalanan satu data

Ikuti jawaban seorang siswa dari klik sampai laporan guru. Di layar, jawaban masih berupa pilihan sementara. Sesudah dikirim, layanan memeriksa sesi, kepemilikan percobaan dan versi soal. Penyimpanan mempertahankan fakta bahwa jawaban diterima. Mesin nilai memakai aturan yang disepakati. Laporan mengambil hasil yang boleh dilihat guru. Setiap perpindahan mempunyai sumber kebenaran, pemilik dan kemungkinan gagal berbeda.

| Batas | Pertanyaan pemeriksa | Gejala bila salah | Bukti pembeda |
|---|---|---|---|
| Antarmuka ke permintaan | Apakah ID pilihan sama dengan yang terlihat? | Pilihan kedua tersimpan sebagai pertama | Cocokkan ID opsi dan urutan yang diacak |
| Permintaan ke logika domain | Apakah percobaan masih terbuka? | Jawaban sesi lama masuk ke sesi baru | Cocokkan identitas percobaan dan waktu penerimaan |
| Logika ke penyimpanan | Apakah pengiriman ganda dihitung sekali? | Dua rekaman untuk satu operasi | Bandingkan identitas operasi dan rekaman final |
| Penyimpanan ke penilaian | Versi kunci mana yang dipakai? | Skor berubah setelah kunci diperbarui | Rekonstruksi dari pasangan jawaban dan versi |
| Penilaian ke laporan | Apakah pengguna melihat kelompok yang tepat? | Rata-rata kelas berubah tanpa alasan | Periksa anggota, periode, pembagi dan pengecualian |

Mulai diagnosis dari batas yang mempersempit kemungkinan terbanyak dengan biaya terendah. Jika jawaban yang tersimpan sudah salah, mengganti warna grafik tidak membantu. Jika data dan skor benar tetapi laporan salah, periksa agregasi dan periode. Cara ini menghubungkan *computational thinking* dengan *systems thinking*. Yang pertama membantu memecah aturan, yang kedua menguji hubungan dan efek lintas bagian.

#### SOLID sebagai lima pertanyaan desain

SOLID adalah kumpulan prinsip desain yang lazim diajarkan dalam pemrograman berorientasi objek. Gunakan sebagai alat bertanya. [R26, R28] Tidak setiap latihan memerlukan kelas, antarmuka formal atau lapisan tambahan.

| Prinsip | Pertanyaan praktis | Contoh perubahan yang menguji desain |
|---|---|---|
| Single Responsibility | Apakah bagian ini harus berubah untuk dua alasan yang tidak berkaitan? | Mengubah logo sekolah seharusnya tidak memerlukan penyuntingan rumus nilai |
| Open/Closed | Dapatkah variasi yang masuk akal ditambahkan tanpa mengubah aturan stabil di banyak tempat? | Tambahkan format laporan tanpa menyentuh semua jalur penilaian |
| Liskov Substitution | Apakah pengganti memenuhi janji perilaku yang sama? | Penyimpanan sementara tidak memenuhi kontrak yang menjanjikan data bertahan setelah proses ditutup |
| Interface Segregation | Apakah pemakai dipaksa bergantung pada kemampuan yang tidak digunakan? | Pembaca laporan cukup mengetahui cara membaca, tanpa memerlukan operasi penghapusan |
| Dependency Inversion | Apakah aturan utama tergantung langsung pada detail alat yang mudah berubah? | Penilai menghasilkan hasil domain tanpa harus mengenal pustaka pembuat PDF |

**Kegagalan penerapan.** Kelas pemula membuat delapan lapisan untuk menghitung rata-rata tiga angka. Akibatnya, perubahan satu aturan memerlukan penelusuran banyak berkas. Jika variasi yang diantisipasi belum memiliki pengguna, mulailah dari satu fungsi murni dan contoh batas yang jelas. Tambahkan pemisahan saat ada alasan perubahan nyata. Prinsip *Keep It Simple* menekan kompleksitas yang tidak perlu. *You Aren’t Gonna Need It* mengingatkan biaya fitur spekulatif. Prinsip *Don’t Repeat Yourself* terutama melindungi satu pengetahuan domain dari versi yang saling bertentangan. Dua teks kebetulan sama belum tentu memuat aturan yang sama.

#### Konsistensi data dan kegagalan sebagian

Sebuah ekspor disimpan di penyimpanan berkas, sementara status selesai disimpan di database. Jika penyimpanan berkas berhasil tetapi perubahan status gagal, ada berkas tanpa catatan. Jika status selesai dicatat lebih dulu dan berkas gagal dibuat, pengguna melihat tautan mati.

Solusi konseptualnya adalah status antara yang jujur, identitas operasi stabil dan rekonsiliasi. Catat permintaan, hasilkan berkas dengan identitas yang dapat dilacak, periksa keberadaan serta integritas, lalu tandai tersedia. Jika proses terhenti, pemeriksa dapat membedakan berkas hilang dari catatan tertinggal. Hindari mengirim ulang efek eksternal tanpa mengetahui hasil sebelumnya.

Dalam transaksi basis data, **atomicity** menyatukan langkah menjadi satu hasil berhasil atau dibatalkan. **Consistency** berkaitan dengan terpenuhinya aturan integritas yang didefinisikan. **Isolation** mengatur interaksi transaksi bersamaan. **Durability** berhubungan dengan bertahannya perubahan yang telah dikomit sesuai jaminan sistem. Aturan domain yang tidak pernah dinyatakan tidak otomatis ditegakkan oleh basis data. Tingkat isolasi berbeda memiliki implikasi berbeda. [R15, R27]

Contoh persaingan sederhana ialah dua orang memesan tempat terakhir. Keduanya membaca “tersisa satu”. Memeriksa ketersediaan di layar tidak mencegah dua persetujuan. Keputusan pengurangan kapasitas harus dikoordinasikan di tempat yang memiliki kewenangan atas data. Tes urutan biasa tidak mewakili dua tindakan yang tumpang tindih. Rancang simulasi yang memaksa keduanya melihat keadaan awal yang sama lalu periksa bahwa tepat satu memperoleh tempat.

#### Ancaman, kepercayaan dan data yang layak dikumpulkan

Mulai dari aset, aktor yang sah, batas kepercayaan, kesalahan yang mungkin terjadi, kontrol dan bukti. Dalam sistem pendidikan, aset bisa berupa kunci, riwayat nilai, dokumen siswa atau hak mengubah rubrik. Perlakukan keluaran model dan dokumen eksternal sebagai data yang perlu diperiksa. Ancaman tidak selalu datang dari niat buruk. Operator dapat memilih kelas yang salah atau menyalin log berisi informasi pribadi.

| Risiko | Pencegahan | Tanda masalah | Respons yang proporsional |
|---|---|---|---|
| Dokumen memengaruhi wewenang agen | Hak alat minimum dan izin terpisah dari isi | Rencana menyertakan tindakan di luar tugas | Hentikan cabang, simpan bukti yang disamarkan dan periksa batas |
| Informasi antarpengguna tercampur | Pisahkan cakupan akses, indeks dan cache | Contoh latihan memuat data kelompok lain | Batasi akses, telusuri dampak dan tinjau pemisahan |
| Model menyimpulkan nilai tanpa bukti | Gunakan aturan domain dan validasi skema | Nilai tak cocok dengan kunci versi aktif | Tahan hasil terkait dan hitung ulang menggunakan acuan sah |
| Biaya naik tanpa manfaat | Batas penggunaan dan penghentian terukur | Banyak pengulangan identik | Periksa rute, status alat dan kegagalan sistemik |
| Log mengandung bahan sensitif | Minimalkan isi dan atur retensi | Identitas muncul di laporan latihan | Batasi distribusi dan ikuti prosedur pengelolaan data |

Jangan menyimpan data “siapa tahu berguna”. Untuk mengukur keterlambatan, sering kali cukup ID tugas rekaan, durasi, kategori ukuran dan status. Jika isi benar-benar diperlukan untuk analisis, tentukan tujuan, izin, masa simpan dan siapa yang berhak membaca. Pseudonim dapat ditautkan kembali melalui data lain. [R29] Mengganti nama dengan kode tidak otomatis membuat kumpulan data anonim. [R03, R05, R06, R14]

#### Keandalan operasional dan pemulihan bencana

**SLI** adalah ukuran yang digunakan, misalnya proporsi ekspor yang menghasilkan dokumen utuh dalam batas waktu. **SLO** adalah sasaran untuk ukuran itu dalam suatu periode. **SLA** adalah komitmen layanan yang dapat memuat konsekuensi dan definisi tersendiri. Jangan menjanjikan SLA hanya karena uji lokal pernah cepat. [R25]

Untuk sasaran ilustratif 99,5% pada 20.000 permintaan layak hitung, anggaran kegagalan adalah 100 permintaan. Jika sudah 80 gagal, tersisa 20 pada jumlah total tersebut. Bila kegagalan terkonsentrasi pada satu kelompok pengguna, angka keseluruhan yang masih memenuhi sasaran bisa menyembunyikan pengalaman yang buruk. Tinjau kelompok terdampak dan definisi penyebut.

Rata-rata 100 permintaan per menit tidak menjelaskan ledakan 80 permintaan pada satu detik. Catat distribusi kedatangan, ukuran input dan pekerjaan bersamaan. Pada contoh sederhana, antrean menerima 12 pekerjaan per menit dan hanya menuntaskan 10. Bila laju tetap, tanpa pembatalan atau penolakan, setelah 15 menit ada 30 pekerjaan tambahan yang belum selesai. Menambah retry tanpa mengatasi kapasitas dapat memperburuk antrean.

**RPO** menyatakan seberapa jauh data boleh mundur dalam waktu. **RTO** menyatakan sasaran durasi pemulihan. Tentukan awal dan akhir pengukuran. Sebuah cadangan yang baru dibuat bisa tidak dapat dibaca. Pemeriksaan pemulihan harus memastikan berkas dapat dibuka, relasi tetap benar, hak akses tidak meluas dan alur utama dapat diselesaikan. Catat selisih data sejak titik pulih dan siapa yang merekonsiliasinya. Latihan pemulihan menggunakan data rekaan yang terisolasi. [R24]

#### Nilai dari kesederhanaan

Sebuah panel admin dapat memadatkan pekerjaan menjadi memilih permintaan, memeriksa bukti, mengambil keputusan dan melihat hasil. Di balik empat tindakan itu tetap diperlukan kontrol akses, validasi perubahan status, pencegahan duplikasi dan catatan keputusan. Istilah internal *Lazy Interaction with Full Production* mengarahkan perhatian pada beban pengguna dan kelengkapan proses. Kesederhanaan yang baik mengurangi langkah yang tidak membantu keputusan. Ia tetap memperlihatkan konsekuensi ketika suatu tindakan sulit dipulihkan.

<a id="bagian-5"></a>

## V · Pengujian dan audit berbasis bukti

### Dari intuisi ke bukti yang dapat dipertanggungjawabkan

#### Memilih metode ketika tidak ada satu jawaban ideal

Untuk menghitung banyak jawaban benar, kunci guru cukup sebagai titik awal. Untuk menilai mutu penjelasan matematika, ada banyak cara yang sah. Guru perlu memisahkan kebenaran langkah, cakupan kasus, kesesuaian tingkat siswa dan kejernihan bahasa. Menggabungkannya menjadi satu skor dapat menutupi kesalahan fatal.

**Contoh.** Soal meminta seluruh penyelesaian real dari x² = x. Jawaban “bagi dengan x, maka x = 1” memuat satu akar sah tetapi kehilangan x = 0. Pengajar dapat memeriksa dengan memfaktorkan x(x − 1) = 0. Substitusi x = 1 hanya membuktikan keabsahan akar itu, belum membuktikan kelengkapan himpunan solusi. Prinsip yang sama berlaku pada pengujian katalog. Setiap baris yang terlihat bisa sah sementara banyak baris lain hilang.

| Dimensi penilaian | Belum memenuhi | Sebagian | Memenuhi |
|---|---|---|---|
| Kebenaran | Ada klaim keliru | Klaim benar dengan syarat yang tidak disebut | Langkah benar pada domain yang dinyatakan |
| Kelengkapan | Kehilangan kasus yang mengubah hasil | Hasil lengkap tetapi pembenaran kurang | Semua kasus penting dijelaskan |
| Kesesuaian pembaca | Istilah menghalangi pemahaman | Contoh membantu tetapi ada lompatan | Pembaca dapat mengulang alasan dengan bahasanya sendiri |
| Bukti | Mengandalkan nada yakin | Memeriksa satu contoh | Ada acuan dan cara menguji kegagalan |

**Rekomendasi kelas.** Untuk jawaban akademik, tetapkan kebenaran dan kelengkapan sebagai syarat wajib. Gaya bahasa yang menarik tidak boleh mengompensasi akar yang hilang. Untuk tugas eksplorasi gagasan, gunakan rubrik berbeda. Sebelum menilai seluruh kelas, minta dua penilai mencoba beberapa respons yang sama dan jelaskan sumber perbedaan penilaian.

#### Metrik yang membuka kesalahan tersembunyi

Misalkan 100 dokumen sintetis dinilai berdasarkan kebutuhan tinjauan manusia. Sepuluh memang perlu diperiksa. Sistem menandai 14, terdiri dari 8 yang tepat dan 6 yang sebenarnya tidak memerlukan pemeriksaan.

| Keadaan sebenarnya | Ditandai | Dilewatkan | Total |
|---|---:|---:|---:|
| Perlu tinjauan | 8 | 2 | 10 |
| Tidak perlu tinjauan | 6 | 84 | 90 |
| Total | 14 | 86 | 100 |

- **Precision** sebesar 8/14 atau 57,14%. Dari dokumen yang masuk antrean, seberapa banyak memang membutuhkan perhatian?
- **Recall** sebesar 8/10 atau 80%. Dari semua dokumen yang membutuhkan perhatian, berapa yang ditemukan?
- **Accuracy** sebesar 92/100 atau 92%. Kebijakan melewatkan semuanya pun akan memperoleh 90% pada distribusi ini, tetapi gagal menemukan satu pun kasus penting.
- **F1** sebesar 16/(16 + 6 + 2) atau 66,67%. Nilai ini merangkum precision dan recall tetapi tidak mengandung biaya khusus kesalahan domain.

Anggap melewatkan satu masalah menimbulkan 20 unit kerugian simulasi dan pemeriksaan yang tidak diperlukan menelan 1 unit. Biaya kesalahan pada tabel adalah 2 × 20 + 6 × 1 = 46 unit. Aturan alternatif melewatkan satu masalah dan menandai 15 dokumen yang sebenarnya aman. Biayanya 35 unit meskipun akurasinya lebih rendah. Sebelum memilih aturan kedua, periksa apakah tim sanggup memeriksa 24 dokumen, yaitu 9 benar dan 15 keliru. Nilai 20 dan 1 harus berasal dari pertimbangan pemilik pada penggunaan nyata.

Ketika model boleh menahan jawaban, laporkan juga **coverage**. Bila hanya 60 dari 100 permintaan dijawab dan 57 benar, akurasi pada jawaban yang diberikan adalah 95%. Hanya 57% dari semua permintaan selesai benar secara otomatis. Empat puluh sisanya tetap memerlukan jalur penyelesaian. Menghapusnya dari laporan akan memberi gambaran biaya yang salah.

#### Ketepatan sekali dan keandalan berulang

Jika satu percobaan memiliki peluang sukses 0,8 dan tiga percobaan independen identik diperbolehkan, peluang setidaknya satu berhasil adalah 1 − 0,2³ = 99,2%. Peluang ketiganya berhasil adalah 0,8³ = 51,2%. Pertanyaan pertama relevan ketika penilai dapat mengenali solusi benar dari beberapa kandidat. Pertanyaan kedua mendekati tuntutan konsistensi. Jika sistem tidak memiliki cara memilih hasil yang benar, peluang menghasilkan satu jawaban benar di antara tiga belum menjamin pengguna menerima jawaban itu.

Dalam praktik, jawaban dapat berkorelasi karena menggunakan contoh, model dan sumber keliru yang sama. Laporkan jumlah tugas unik, jumlah pengulangan tiap tugas, konfigurasi, variasi antarkasus dan kesalahan terburuk. Simpan data pengujian akhir terpisah. Setelah banyak iterasi disetel pada satu kumpulan, perlakukan kumpulan tersebut sebagai data pengembangan dan sediakan pengujian baru. [R18]

#### Bagaimana jika oracle sendiri salah?

Seorang pemeriksa menemukan keluaran program 60%, sedangkan kunci mengharapkan 75%. Bekukan masukan dan bandingkan fungsi, kebutuhan serta kunci. Bisa jadi satu soal dibatalkan di kunci tetapi datanya masih dinilai. Ulangi hitungan dengan metode lain. Jangan mengganti angka harapan hanya agar sama dengan keluaran.

Jika kebijakan resmi memang berubah, simpan kunci lama bersama masa berlakunya. Tandai tes mana yang digantikan, siapa yang menyetujui dan hasil mana yang perlu dihitung ulang. Pelihara contoh lama sebagai tes kompatibilitas jika data historis harus mempertahankan interpretasi semula.

**Uji metamorfik.** Saat hasil lengkap sulit disusun, cari relasi yang harus tetap benar. Mengacak urutan soal bersama kunci dan jawaban seharusnya mempertahankan skor jika tidak ada bobot berdasarkan posisi. Menambahkan satu draf tidak boleh mengubah daftar publik. Ekspor lalu impor ulang seharusnya mempertahankan nilai semantik yang dijanjikan. Relasi yang salah dapat menghasilkan alarm palsu, misalnya mengharapkan urutan tidak berpengaruh padahal hanya tiga skor pertama yang dinilai.

**Uji sensitivitas tes.** Bayangkan operator “lebih besar atau sama dengan” diganti “lebih besar dari”. Jika seluruh tes tetap lolos, cari contoh tepat pada ambang. Cara berpikir ini membantu menemukan celah meski semua baris fungsi pernah dilewati. Cakupan eksekusi tidak menjamin kualitas pemeriksaan.

#### Bukti kasus berjenjang dari lab katalog

Berikut pembacaan ulang atas contoh sintetis lokal. Angka ini tidak menggambarkan isi layanan pelanggan. Data kecil berisi ID terbit 1, 2, 4, 6, 7 dan draf 3. Ukuran halaman dua. Acuan berupa urutan [1,2], [4,6], [7], []. Hanya ID dan topik boleh muncul pada setiap baris.

| Versi fungsi | R1 jumlah lima | R2 urutan lengkap | R3 bidang publik | Diagnosis |
|---|---|---|---|---|
| A membatasi data sebelum menghitung | Gagal | Gagal | Lulus | Dua hasil terlihat aman tetapi tidak lengkap |
| B mengambil seluruh objek terbit | Lulus | Lulus | Gagal | Perbaikan cakupan memunculkan regresi bidang |
| C memisahkan seleksi dan proyeksi | Lulus | Lulus | Lulus | Ketiga kontrak fungsi terpenuhi pada fixture |

Dalam pengulangan lokal contoh fungsi menggunakan Node.js 24.18.0, pola di atas sesuai hasil pemeriksaan. Untuk C, data kosong memberi jumlah nol dan daftar kosong. Dengan 27.040 ID sintetis dan ukuran 100, 270 halaman penuh berisi 27.000 ID, halaman ke-271 membawa 40 dan halaman ke-272 kosong. Urutan gabungan dibandingkan dengan seluruh ID acuan. Pengujian ini tidak memeriksa tampilan, kebijakan server, data yang berubah selama paginasi atau beban pengguna.

**Mengapa fixture statis perlu disebut?** Jika entri baru ditambahkan di awal urutan setelah pengguna membuka halaman pertama, offset halaman kedua bisa menunjuk entri yang telah dibaca. Jika entri dihapus, entri lain dapat terlewati. Gunakan urutan stabil dengan pembeda unik. Untuk kebutuhan konsistensi lintas waktu, pertimbangkan snapshot atau penanda posisi yang sesuai dengan kontrak. Penanda posisi saja tidak menjamin gambaran data yang dibekukan.

#### Diagnosis akar penyebab berlapis

Pada versi B, penyebab langsung ialah pengembalian objek penuh. Kondisi yang memungkinkan ialah pemakaian representasi internal untuk keluaran publik. Alasan masalah lolos review mungkin karena tes hanya menghitung jumlah. Setiap lapisan mengarah pada tindakan berbeda.

1. Perbaiki objek keluaran dengan pemilihan bidang eksplisit.
2. Pisahkan kontrak publik dari struktur internal agar penambahan kolom privat tidak ikut terlihat.
3. Tambahkan tes yang gagal bila bidang baru tak berizin muncul.
4. Bila insiden terjadi pada lingkungan nyata, penanggung jawab perlu menilai cakupan dampak dan mengikuti prosedur insiden yang berlaku. Perbaikan teknis saja tidak menjawab siapa yang telah menerima data.

Menuliskan “agen kurang teliti” tidak menjelaskan mengapa sistem menerima perubahan. Bedakan penyebab yang ditunjukkan bukti dari dugaan mengenai proses. Peninjau dapat membuktikan bentuk keluaran dari contoh. Ia memerlukan catatan review untuk menyimpulkan mengapa tim melewatkannya.

<a id="bagian-6"></a>

## VI · Kesiapan produksi dan 50 gerbang

### Lima kelompok keputusan mutu

#### F11 — Tingkat kematangan produk (berbeda dari lima level pembelajar)

Ide: kebutuhan dan alternatif; belum ada implementasi. Prototype: konsep bisa didemonstrasikan; fitur, data dan security belum tentu lengkap. MVP: fitur minimum bernilai dengan kualitas minimum yang aman sesuai risiko; belum membuktikan skala. Build berhasil: artefak dibuat pada konfigurasi tertentu; belum membuktikan business flow. Release candidate: versi yang siap diuji dan diaudit; belum berarti GO. Pre-deployment GO: semua gerbang wajib tahap tersebut terbukti, otorisasi deployment tetap terpisah. Live verified: setelah deployment sah, versi live dan alur yang diwajibkan diperiksa; tidak menjamin bebas bug selamanya. [J03]

#### F12 — Enam belas standar mutu Jago Prompt

Nama standar dipertahankan dari Bab 04; deskripsi berikut merupakan pengayaan operasional. Gunakan atribut untuk memilih pengujian, bukan menghitung skor hiasan.

| Standar | Contoh penerapan dan bukti |
|---|---|
| Clean Code | Nama dan fungsi jelas, tidak ada duplikasi aturan; review diff dan lint. |
| Solid Architecture | Modul punya batas dan kontrak; diagram, ADR dan uji integrasi. |
| Scalability | Ukur beban representatif, p95, error rate, resource dan cost; bukan jumlah akun. |
| Maintainability | Clean setup oleh orang lain, dokumentasi, perubahan kecil teruji. |
| Modularity | Aturan domain terpisah dari UI; test komponen dan boundary. |
| Extensibility | Tambah fitur sah tanpa modifikasi berlebihan; ukur dampak perubahan. |
| Secure by Design | Threat model, least privilege, input validation, uji akses negatif. |
| Fault Tolerant | Tangani timeout/offline/failure, retry aman, tidak ada efek ganda. |
| Reliable / High Reliability | Outcome stabil pada kondisi target; ukur error, recovery dan SLO. |
| Performance Optimized | Profil sebelum optimasi, bandingkan latency/asset/query pada kondisi sama. |
| Resource Efficient | RAM, CPU, network, storage dan biaya sesuai batas realistis. |
| Testable / Comprehensive Testability | Fixture, oracle independen, test levels dan evidence dapat diulang. |
| Zero Known Bugs | Tidak ada defect diketahui yang melanggar kontrak pada scope/versi; bukan jaminan bebas bug. |
| Zero Known Regressions | Baseline behavior tidak diketahui rusak pada cakupan uji; catat area belum diuji. |
| Lazy Interaction with Full Production | UI sederhana, backend/control lengkap sesuai kebutuhan; task test dan server evidence. |
| Production Readiness | Semua gate wajib tahap yang dinilai PASS dan bukti valid; izin rilis tetap terpisah. |

Kanon 01–02 menentukan nilai dan standar; 03 mengikat requirement dan acceptance; 04 menyusun test contract; 05 melaksanakan dan menguji; 06 mengendalikan perubahan; 07 menyerahkan artefak; 08 menilai seluruh bukti. Satu standar memerlukan beberapa gate; satu gate bisa memerlukan banyak tes. Lihat daftar G01–G50 pada tabel pemeriksaan di bagian ini. Standar dan gate website adalah kerangka Jago Prompt, bukan sertifikasi ASVS, WCAG, ISO, atau NIST.

#### F13 — Pengujian, oracle, Definition of Done dan bukti

Pilih teknik sesuai risiko: static analysis (tanpa menjalankan aplikasi), dynamic testing, black-box (input/output), white-box (jalur implementasi), exploratory testing, automated regression, contract testing, independent verification. Unit menguji logika; integration menguji batas komponen; system menguji keseluruhan; E2E menguji alur pengguna; UAT meminta manusia yang dituju atau perwakilan berwenang. Positive, negative, edge dan failure case penting. Contoh kalkulator nilai: benar, salah, kosong, input invalid, penyimpanan gagal. Oracle berasal dari aturan dan fixture independen. Jika UI salah menampilkan 200, jangan menetapkan expected 200 hanya karena output aktual.

Definition of Done untuk satu perubahan: requirement terpenuhi; review diff sesuai scope; tes relevan dijalankan; defect ditutup dengan retest atau dinyatakan terbuka; regresi terkait diperiksa; dokumentasi diperbarui; artefak/version dapat diidentifikasi. Tidak otomatis sama dengan GO rilis. Evidence index: requirement ID, test ID, gate, versi/build/hash, environment, fixture/input, langkah/command, expected, actual, status, path log/screenshot, waktu, tool, keterbatasan. Jangan menyertakan secret, data pribadi, atau screenshot sebagai satu-satunya bukti perilaku server.

#### F14 — Siklus implementasi dan keputusan

Alur engineering: IMPLEMENT → BUILD → TEST → AUDIT → IDENTIFY DEFECTS → FIX → REBUILD → RETEST → VERIFY → PACKAGE. Jika ada temuan, ulangi bagian terkait dan periksa regresi. Status kelas asli mencakup PASS, FAIL, BLOCKED, NOT TESTED, UNVERIFIED, N/A, DEFERRED; kontrak produksi pendidikan menambahkan PARTIAL sebagai label belum lengkap. PASS = kriteria benar-benar terbukti; FAIL = tes dijalankan dan tidak memenuhi; BLOCKED = kondisi eksternal nyata mencegah pemeriksaan; NOT TESTED = belum dijalankan; UNVERIFIED = bukti belum cukup; PARTIAL = hanya sebagian kewajiban terbukti; N/A = tidak berlaku secara sah berdasarkan lingkup; DEFERRED = baru dinilai pada tahap yang disepakati. Jangan mengganti BLOCKED dengan N/A karena sulit.

Severity adalah dampak, priority adalah urutan perbaikan. Defect critical misalnya kebocoran akses atau hilangnya data; high alur inti rusak; medium gangguan dengan workaround; low masalah minor. Tentukan berdasarkan konteks. Defect register memuat ID, requirement, environment, versi, langkah reproduksi, expected/actual, evidence, severity, priority, root cause jika diketahui, patch dan retest. Jangan menutup defect hanya karena kode berubah.

Contoh aritmetika **simulasi**: dari 50 gate, 4 N/A sah dan 1 khusus live belum diotorisasi. Ada 45 wajib pra-deployment, dengan 40 PASS, 2 FAIL, 2 BLOCKED, 1 NOT TESTED. Tingkat kelulusan 40/45 = 88,89%; HOLD. Setelah semua 45 wajib lulus, GO pra-deployment dapat direkomendasikan; G49 live belum diuji. G50 harus dinilai untuk tahap yang benar dan diperbarui setelah live. Angka tidak membuktikan suatu repo nyata. Jangan mengompensasi satu gate keamanan gagal dengan banyak tes mudah. Rumus kelulusan = PASS wajib / seluruh gate wajib yang berlaku; laporkan semua kategori dan denominator.

#### F15 — Atribut tambahan dan trade-off

UX berorientasi tugas, bukan screenshot; uji normal, loading, empty, error dan success serta navigasi keyboard. WCAG dapat menjadi rujukan aksesibilitas, tetapi satu scanner tidak membuktikan kepatuhan. Data governance: klasifikasi publik, privat, sensitif dan secret; data minimum, akses resource, retensi, redaksi dan backup yang sesuai. Business flow: aturan pembayaran manual/sandbox, expiry, duplicate request dan recovery. Ketidaktersediaan provider tidak boleh disamarkan sebagai hasil live. Sistem yang memakai AI saat runtime juga perlu evaluasi retrieval, output schema, hallucination, prompt injection, cost/latency, human review dan fallback. Model generatif tidak harus digunakan untuk kalkulasi deterministik.

Standar operasional harus disepakati dengan profil workload, target lingkungan dan risiko. Misal target p95 300 ms pada 30 pengguna simultan adalah angka ilustratif; uji di sandbox dengan dataset dan durasi terdefinisi. Availability, reliability, RPO dan RTO berbeda; backup yang belum diuji restore belum membuktikan recovery. Performa dan keamanan bisa memiliki trade-off; pilih desain yang memenuhi kebutuhan dengan data. Release lokal, staging, dan live adalah keputusan berbeda.

### Register 50 gerbang Jago Prompt

Baca satu baris sebagai pertanyaan yang perlu dijawab pada versi tertentu. Tentukan lebih dahulu relevansi terhadap produk dan tahap. Kolom bukti menyebut yang perlu dikumpulkan. Tidak ada baris yang menyatakan suatu produk telah lulus.

#### Kebutuhan dan struktur

| ID | Pemeriksaan | Cara menilai | Bukti yang diperlukan |
|---|---|---|---|
| G01 | Requirements Compliance Testing | Cocokkan setiap kebutuhan wajib dengan tes perilaku dan perubahan yang disetujui. | Matriks R→T→actual; review scope. |
| G02 | Source Code Audit | Inventaris source, verifikasi identitas dan review semantik jalur berisiko. | Manifest, hash, diff, temuan dan cakupan. |
| G03 | Architecture Audit | Periksa batas modul, aturan bisnis, alur data dan dependensi proporsional. | Diagram, ADR, test kontrak. |
| G04 | Code Quality Testing | Review keterbacaan, sintaks, duplikasi, lint dan kompleksitas. | Lint actual dan review perubahan. |
| G05 | Dependency Audit | Periksa asal, versi, lockfile, lisensi dan risiko komponen. | Dependency list, scan version/date, penanganan risiko. |

#### Perilaku dan penerimaan

| ID | Pemeriksaan | Cara menilai | Bukti yang diperlukan |
|---|---|---|---|
| G06 | Functional Testing | Uji fungsi wajib dengan input valid, invalid dan failure. | Expected/actual dan hasil penyimpanan bila relevan. |
| G07 | Unit Testing | Uji logika terisolasi dengan kasus batas dan oracle independen. | Suite, assertions dan log. |
| G08 | Integration Testing | Periksa kontrak antar komponen atau layanan di sandbox; label mock. | Log integrasi dan fixture/config aman. |
| G09 | System Testing | Jalankan aplikasi sebagai sistem utuh pada konfigurasi terdefinisi. | Build ID, suite dan hasil. |
| G10 | End-to-End (E2E) Testing | Uji journey pengguna dan akibat data nyata dalam lingkungan tes. | Browser trace/assertion dan data aman. |
| G11 | Regression Testing | Bandingkan perilaku baseline dan kandidat, termasuk jalur kritis. | Diff dan hasil retest terkait. |
| G12 | Smoke Testing | Cek startup, health dan fungsi utama sebelum tes lanjut. | Log startup dan smoke versi tepat. |
| G13 | Sanity Testing | Uji terfokus pada patch dan jalur langsung terkait. | Before/after test terfokus. |
| G14 | User Acceptance Testing (UAT) | Perwakilan pengguna berwenang menyelesaikan tugas dan menilai penerimaan. | Skenario, umpan balik dan keputusan manusia. |

#### Interaksi dan isi

| ID | Pemeriksaan | Cara menilai | Bukti yang diperlukan |
|---|---|---|---|
| G15 | UI Testing | Periksa kontrol, label, focus, interaksi dan state. | DOM assertions dan screenshot state. |
| G16 | UX Testing | Evaluasi pencapaian tugas pengguna, friksi dan pemahaman. | Observasi tugas dan perbaikan. |
| G17 | Responsive Design Testing | Uji ukuran viewport/orientasi target; hindari overflow. | Screenshot dan interaksi multiukuran. |
| G18 | Cross-Browser Testing | Uji browser dan versi yang ditargetkan; jangan menebak browser lain. | Matriks browser/platform dan hasil. |
| G19 | Cross-Device Testing | Uji perangkat target, nyatakan fisik versus emulasi. | Device list dan batas. |
| G20 | Touch Interaction Testing | Uji tap, scroll dan gesture yang digunakan. | Bukti interaksi touch yang dilabeli. |
| G21 | Accessibility Testing | Uji keyboard, label, focus, kontras dan target aksesibilitas relevan. | Manual + automated checks dan cakupan. |
| G22 | Visual Regression Testing | Bandingkan baseline dan kandidat dalam kondisi yang sama. | Visual diff, viewport/theme/font dan keputusan. |
| G23 | Navigation and Broken Link Testing | Periksa rute, anchor, back, assets dan tautan penting. | Link crawl dan browser test. |
| G24 | Content Integrity Testing | Cocokkan isi, fakta, lisensi, bahasa dan tidak ada placeholder. | Source lineage dan review konten. |

#### Data dan antarmuka sistem

| ID | Pemeriksaan | Cara menilai | Bukti yang diperlukan |
|---|---|---|---|
| G25 | Data Integrity Testing | Rekonsiliasi count, ID, relasi, constraint dan data awal/akhir. | Count/hash/diff data. |
| G26 | Schema Validation Testing | Uji input/record sesuai tipe, field wajib dan versi schema. | Valid/invalid fixtures dan validator log. |
| G27 | Database Testing | Uji query, migrasi, transaksi, constraint pada DB test. | Tes database dan rollback aman. |
| G28 | API Testing | Uji kontrak, status, akses, pagination dan error/retry. | Request-response tersamarkan, assertions. |
| G29 | State Management Testing | Uji transisi, navigasi, logout, tindakan ganda dan konflik state. | Transition test dan data assertions. |
| G30 | Data Persistence Testing | Periksa pembacaan ulang data setelah reload/restart sesuai kontrak. | Write/read before-after. |
| G31 | Import/Export Round-Trip Testing | Impor-ekspor-impor mempertahankan informasi wajib, tolak file invalid. | Fixture awal/akhir dan diff semantik. |

#### Izin, privasi dan kegagalan

| ID | Pemeriksaan | Cara menilai | Bukti yang diperlukan |
|---|---|---|---|
| G32 | Authentication Testing | Uji login/register/logout/reset dan penanganan kredensial invalid. | Akun sintetis dan konfigurasi aman. |
| G33 | Authorization and Permission Testing | Uji role dan resource pada server, request langsung dan tenant isolation. | Matriks role×resource, denial evidence. |
| G34 | Session Management Testing | Uji expiry, logout, invalidasi dan keamanan cookie/token sesuai desain. | Lifecycle test tanpa membocorkan token. |
| G35 | Security and Vulnerability Testing | Pilih tes threat model, secret scan, input dan akses pada target sah. | Threat model, scan/manual tests, remediasi. |
| G36 | Privacy and Data Protection Testing | Uji minimisasi, akses, redaksi, retensi dan perlindungan backup/export. | Data map dan evidence kontrol. |
| G37 | Payment and Entitlement Testing | Uji aturan harga, status, expiry, approval dan duplicate operation di sandbox. | Matriks transaksi/entitlement; no real charge. |
| G38 | Error Handling and Recovery Testing | Uji kegagalan terencana dan pemulihan, cegah success palsu. | Fault cases, log, UI dan recovery. |
| G39 | Network Failure Testing | Uji offline/timeout/retry dan konsistensi data setelah reconnect. | Network simulation dan data diff. |

#### Kapasitas, pemulihan dan rilis

| ID | Pemeriksaan | Cara menilai | Bukti yang diperlukan |
|---|---|---|---|
| G40 | Performance Testing | Ukur metrik dan target pada profil data/perangkat/jaringan terdefinisi. | Baseline, benchmark, p95 atau metrik relevan. |
| G41 | Load and Stress Testing | Uji beban representatif dan kegagalan terkendali hanya di sandbox sah. | Workload, error rate, latency, recovery. |
| G42 | Memory and Resource Usage Testing | Ukur RAM/CPU/disk/network/worker terhadap batas profil. | Profil durasi, ukuran data dan budget. |
| G43 | Backup and Restore Testing | Uji pemulihan atau rebuild sesuai tipe produk dan RPO/RTO. | Restore/rebuild log dan rekonsiliasi. |
| G44 | SEO and Metadata Testing | Uji metadata, canonical, sitemap dan indexing sesuai publik/privat. | Crawl/metadata report. |
| G45 | Clean Installation Testing | Instal dari source/lockfile pada lingkungan bersih. | Perintah, runtime dan log instalasi. |
| G46 | Production Build Testing | Bangun konfigurasi target, periksa distribusi dan tidak ada secret. | Build log, output manifest, smoke. |
| G47 | Deployment Compatibility Testing | Cek kompatibilitas target, config, storage, migrations, rollback. | Checklist dan uji target yang sah. |
| G48 | Preview Environment Testing | Uji kandidat pada staging/preview representatif; label local jika hanya local. | Environment/build ID, E2E/log. |
| G49 | Live Production Verification | Setelah deployment diizinkan, uji versi live dan health/alur aman. | Release ID, waktu, smoke dan batas; deferred jika belum izin. |
| G50 | Final Release Acceptance Audit | Nilai semua gate wajib untuk tahap, defect, evidence dan approval. | Matriks final, evidence index, verdict berscope. |

**Contoh penentuan relevansi.** Sebuah buku digital publik yang tidak mempunyai akun, transaksi atau basis data dapat mencatat G37 tidak berlaku jika memang tidak ada pemberian hak berbayar. Pada layanan berlangganan, tidak tersedianya akun uji untuk fungsi yang ada membuat pemeriksaan terblokir. G49 menunggu tahap yang tepat. G50 perlu menjelaskan tahap, batas dan pihak pemberi keputusan. Jangan memindahkan klasifikasi satu produk ke produk lain tanpa memeriksa fungsinya.

<a id="bagian-7"></a>

## VII · Penerapan lintas bidang

### Dari latihan bidang ke proyek terpadu

Sasaran program adalah software dan sistem kerja berbasis AI, bukan kursus media generatif. Semua contoh berikut adalah ilustrasi pendidikan yang dapat direproduksi dengan data sintetis dan lingkungan yang diizinkan. Nama proyek nyata hanya digunakan untuk menjelaskan konteks yang telah didokumentasikan. Tidak ada klaim hasil audit baru atau akses data pengguna nyata.

#### E01 — Delapan belas bidang penerapan

| Bidang | Produk dan penerapan konsep | Bukti yang harus diminta / batas risiko |
|---|---|---|
| Web Development | Website pendidikan statis dengan navigasi, pencarian dan progress lokal. | Link, responsivitas, aksesibilitas, fungsi copy/download; file publik bukan penyimpanan privat. |
| SaaS Development | Katalog dengan guest/free/premium dan admin. | Otorisasi server, entitlement expiry, transaksi sandbox, data persistence; tidak memakai pembayaran nyata. |
| Mobile Development | Aplikasi latihan offline dengan data lokal. | Install di target, lifecycle, offline, izin, export/import, ukuran APK; emulasi bukan bukti perangkat fisik. |
| Desktop Development | Alat pengolah CSV lokal. | File handling, permission, error, installer/portable, path berbeda; jangan menimpa file asli. |
| Game Development | Game strategi sederhana dengan skor dan save. | Aturan, state, performa, replay, input, error; lisensi aset, tidak perlu server jika offline. |
| Business Automation | Validasi dokumen masuk → ekstraksi → review → laporan. | Schema, deduplication, idempotency, error queue, approval; bandingkan script deterministik. |
| Industrial Automation | Dashboard OEE dengan fixture availability, performance, quality. | Formula dan sumber waktu/produksi, timestamp, sensor hilang, latency; monitoring simulasi, bukan kontrol mesin nyata. |
| Data Analytics | Dashboard penjualan data sintetis. | Rekonsiliasi agregat, filter, null, timezone, outlier; grafik bukan bukti data benar. |
| Data Engineering | Pipeline ETL CSV → transformasi → tabel. | Schema, lineage, count, duplikat, retry dan backfill, transaksi; jangan mengambil data tanpa izin. |
| Financial Technology | Kalkulator biaya atau ledger dummy. | Integer/decimal, pembulatan, rekonsiliasi, audit trail; jangan melakukan transaksi atau memberi klaim kepatuhan tanpa ahli. |
| Education Technology | Kuis matematika dengan umpan balik dan progres. | Oracle matematika independen, latihan yang sesuai level, persistence, privasi siswa dan UAT. |
| Artificial Intelligence | Asisten dokumen yang mengambil sumber sebelum menjawab. | Retrieval accuracy, attribution, refusal pada data hilang, latency/cost, prompt injection dan izin. |
| Document Engineering | Teks → template → preview → PDF/export. | Keutuhan konten, layout halaman, Unicode/font, round-trip semantik, preview sesuai keluaran; no secret. |
| Scientific Computing | Simulasi pertumbuhan populasi atau gerak sederhana. | Satuan, asumsi model, validasi numerik, nilai batas dan referensi; tidak mengklaim simulasi sebagai eksperimen nyata. |
| Internet of Things | Dashboard suhu dari sensor simulasi. | Missing events, timestamp, threshold, alert, reconnect, autentikasi; hindari akses perangkat nyata tanpa izin. |
| Enterprise Software | Alur permintaan internal dengan role dan approval. | Separation of duties, audit log, state transition, tenant isolation, data recovery; gunakan data dummy. |
| Creative Technology | Alat visualisasi berbasis kode atau interactive scene. | Input/state, rendering, keyboard, performa, lisensi; tidak memperluas ke kurikulum produksi gambar/video. |
| Mathematical Computing | Kalkulator persamaan atau visualisasi fungsi. | Formula, domain input, presisi, error, expected independen dan contoh batas; domain expert memvalidasi. |

Pilih spesialisasi berdasarkan kebutuhan siswa dan bukti keterampilan; contoh tidak harus menjadi 18 aplikasi penuh. Untuk masing-masing, jelaskan problem, minimal architecture, data/permission, acceptance, batas pengetahuan dan cara memilih alat. Spesialisasi risiko tinggi seperti fintech, IoT industri dan sistem enterprise membutuhkan supervisi profesional sebelum penggunaan nyata.

#### E02 — Sepuluh studi kasus kegagalan wajib

| Kasus ilustratif | Akar masalah yang perlu diuji, bukan diasumsikan | Praktik perbaikan dan evidence |
|---|---|---|
| C01 Tombol bagus tetapi tidak bekerja | Handler tidak terpasang, request gagal atau success palsu. | Inspeksi event dan network; uji klik dan perubahan data; error state. |
| C02 Login berhasil, otorisasi salah | Pemeriksaan identitas tidak memeriksa resource. | Role/resource matrix, direct request akun dummy; bukti deny di server. |
| C03 Database lokal lulus, cloud gagal | Perbedaan runtime, schema, timezone, config, storage. | Clean install target/sandbox; catat versi; uji migrasi dan fixture. |
| C04 A diperbaiki, B rusak | Aturan bersama atau state berubah; scope tidak terjaga. | Diff baseline, patch minimal, test A dan B, re-run critical flows. |
| C05 Agen menambah fitur | Ambiguitas tujuan, scope creep. | Hapus perubahan tidak disetujui setelah review; catat backlog; uji baseline. |
| C06 Admin terlalu rumit | Alur pengguna tidak dipahami, banyak langkah/dependensi. | Task-based UX: target tindakan, jumlah langkah sesuai kebutuhan, simplifikasi, regression fungsi. |
| C07 Semua tes lulus tetapi user gagal | Oracle salah atau suite tidak mencakup business journey. | Observasi tugas pengguna, tambah E2E dan UAT; tidak menyatakan user puas tanpa manusia. |
| C08 Klaim selesai tanpa bukti | Log tidak ada, versi salah atau evidence tidak cocok. | Audit source/ZIP, hash, rerun tes; status NOT TESTED/BLOCKED jika tidak bisa. |
| C09 Revisi mahal tanpa hasil | Retry hipotesis sama, scope/context drift. | Catat biaya, batas retry, replan, diagnosis layer; stop bila tidak ada informasi baru. |
| C10 Deployment gagal | Build berbeda, config target, migrasi atau dependency. | Identifikasi release, rollback/forward-fix aman, smoke, restore dan retest; tidak deploy tanpa izin. |

Satu cara mengajar: berikan siswa fixture + requirement + bukti parsial, minta diagnosis dan rencana uji sebelum memberikan jawaban. Buat versi gagal dengan bug yang aman disengaja di sandbox; label sebagai simulasi, lalu buat versi pulih dan uji keduanya. Nilai reasoning dari evidence, bukan kemampuan menebak satu penyebab.

#### E03 — Jembatan kasus Jago Prompt, Dynanca, PaperForma, Novel Helper

Bab 13 Jago Prompt mendokumentasikan kebutuhan awal Dynanca: memperluas visibilitas katalog dari 200 ke 27.040 soal sambil menjaga isi data dan izin akses. Ini **konteks kebutuhan yang didokumentasikan**, bukan pernyataan bahwa angka tersebut benar pada database live saat ini. Latihan gunakan dataset sintetis 12 bank; oracle count dari status published dan metadata yang diizinkan; uji guest versus premium, draft, pagination dan regression. D04 menjabarkan konflik revisi dengan fixture berbeda.

PaperForma sebagai ide latihan: sistem pengolahan dokumen teks menjadi PDF dengan format yang ditentukan pengguna. Buat fixture teks beragam (heading, tabel, karakter Unicode); uji layout, ekspor, jumlah konten dan alur pilihan template. Tidak ada klaim status deployment atau hasil audit PaperForma di sini. Novel Helper sebagai ide latihan: editor naskah dengan autosave, restore dan export. Gunakan naskah dummy; uji reload, konflik state, versi dan kehilangan jaringan, lalu export semantik. Tidak ada klaim bahwa fitur produksi tertentu sudah terbukti. Jago Prompt sebagai kasus pengembangan pendidikan: pertahankan bilingual, desain, navigasi, contoh, progres browser, dan modul lama; uji konten dan fungsi pada salinan lokal jika tersedia. Semua proyek ini hanya dipakai sebagai konteks yang sah; data privat, kredensial, repo dan hasil audit yang tidak dilampirkan tidak boleh direkonstruksi.

#### E04 — Proyek terpadu bertahap

Mulai proyek katalog/kuis offline sederhana (Foundation/Beginner). Susun problem statement, 3 koleksi, 12 bank sintetis, aturan count dan nilai yang dihitung independen. Buat versi statis dengan data seluruhnya publik. Tulis baseline dan test. Pada tingkat Intermediate, revisi filter dan state; buat PRD dan prompt final, simulasi akses pada UI hanya sebagai simulasi, jangan klaim keamanan. Untuk jalur Advanced/Professional opsional, buat backend dummy dengan role guest/free/premium, API metadata dan isi terpisah, authorization server, fixtures dan test negatif. Tidak semua siswa harus membangun backend jika tujuan tidak membutuhkan.

Latihan production: build lokal reproducible, install bersih, screenshot dan test interaksi; buat runbook, backup/restore atau rebuild yang sesuai, gate register G01–G50 dengan alasan applicability. Sisipkan bug aman di fixture, reproduksi, patch dan retest. Serahkan brainstorming.md yang dipilih sendiri, PRD, paket ZIP/prompt, artefak berjalan, evidence dan audit GO/HOLD lokal. Jangan menyebut live terverifikasi jika deployment tidak dilakukan. Capstone pilihan: OEE simulator, dokumen PDF dummy, atau otomasi laporan; gunakan data sintetis dan kendali yang sama.

### Contoh kerja dan batas kesimpulan

Semua contoh merupakan rancangan pendidikan orisinal. Nilai, skema dan input di bawah sintetis. Jangan menganggap contoh sebagai hasil audit aplikasi pelanggan. Contoh di bagian ini menjadi bahan latihan, bukan aplikasi final.

#### G-A — Dari keahlian matematika ke oracle independen

Guru menentukan aturan: satu poin untuk jawaban benar; salah/kosong nol; input dengan panjang berbeda ditolak. Buat fixture kunci `[2, 4, 6]`; jawaban `[2, None, 7]` expected 1. Kunci independen berasal dari penghitungan domain, bukan dari program. Berikut ilustrasi Python untuk dibaca. Hasil pada pernyataan assert adalah acuan latihan, tanpa klaim pengujian runtime Python.

```python
def score(key, answers):
    if len(key) != len(answers):
        raise ValueError('jumlah jawaban tidak sama dengan kunci')
    return sum(a is not None and a == k for k, a in zip(key, answers))

assert score([2, 4, 6], [2, None, 7]) == 1
assert score([2, 4, 6], [2, 4, 6]) == 3
assert score([2, 4, 6], [None, None, None]) == 0
try:
    score([2], [])
except ValueError:
    pass
else:
    raise AssertionError('panjang tidak valid harus ditolak')
```

Kode contoh hanya untuk aturan fixture; jika jawaban desimal, ekspresi ekuivalen, toleransi numerik atau penalti diperkenalkan, PRD dan oracle perlu diperbarui. Python bukan syarat Jago Prompt; konsep dapat diterapkan pada JS/PHP atau bahasa lain. Test ini tidak membuktikan UI, storage, security atau kebenaran kunci matematika.

#### G-B — Data publik dan privat tidak sama

Fixture: `bank(id, status, visibility, title, count)` dan `question(id, bank_id, content, answer)`. Aturan R-01: hanya metadata published yang diizinkan terlihat untuk guest. R-02: isi bank premium tidak dikirim ke guest. R-03: premium aktif boleh membaca isi yang memenuhi policy. Filter daftar metadata tidak harus sama dengan policy isi.

| Fixture | Expected guest list | Expected guest content |
|---|---|---|
| P1 published, metadata public, premium | P1 tampil (judul/count saja) | Tolak |
| P2 draft | Tidak tampil | Tolak |
| F1 published, public, free | F1 tampil | Ikuti aturan konten free resmi |

Dalam database sungguhan, hindari SELECT * untuk response publik; whitelist field yang diizinkan; periksa policy di server per resource. Dalam website statis, apa yang sudah dikirim ke browser tidak privat hanya karena UI menyembunyikannya. Contoh desain endpoint GET `/catalog` mengembalikan metadata; GET `/bank/{id}/questions` menjalankan pemeriksaan akses terpisah. Ini skema ilustratif, bukan endpoint nyata Dynanca. Uji direct request hanya pada sandbox milik sendiri, gunakan akun dummy.

#### G-C — Workflow deterministik + model

Tugas: ekstrak judul, tanggal, jumlah dari dokumen dummy. Parser deterministik membaca schema dasar; model membantu ketika format bervariasi; validator menolak tipe atau field invalid; item low-confidence diarahkan ke review manusia; output valid masuk CSV. Jangan jalankan output model sebagai command. Kontrak tool read-only `validate_record(record) -> {ok, errors}`; tool penulisan `save_validated_record` harus memeriksa schema dan permission secara independen. Evaluasi menggunakan fixture yang memiliki ground truth, misalnya 10 dokumen dummy dan masing-masing 3 field. Jika 27/30 field benar, field accuracy = 90%; laporan juga harus memeriksa dokumen yang gagal, false positives, biaya, variasi dan keterbatasan; bukan menyatakan semua tugas selesai. Jangan mengarang skor aktual; ini contoh perhitungan.

#### G-D — OEE sebagai latihan deterministic core

OEE (Overall Equipment Effectiveness) umumnya dipelajari sebagai Availability × Performance × Quality dengan definisi data produksi yang disepakati. Fixture ilustratif: planned production time 100 menit, run time 80 menit, ideal cycle 1 menit/unit, total 70 unit, good 63. Availability=80/100=0,8; Performance=70/80=0,875; Quality=63/70=0,9; OEE=0,63 atau 63%. Periksa denominator nol, data hilang, satuan dan event duplikat; jangan memaksakan persentase palsu ketika data tidak lengkap. Model boleh menjelaskan hasil, tidak menggantikan kalkulasi yang dapat diaudit. Definisi OEE dan waktu ideal berbeda sesuai kebijakan operasional, validasi ahli industri sebelum pemakaian nyata. Tidak ada kendali mesin atau klaim keselamatan.

#### G-E — Acceptance subjektif menjadi observable

Permintaan “UI harus mudah” terlalu luas. Ubah menjadi tujuan: pelajar dapat menemukan modul dan memulai latihan dengan jelas pada perangkat target; tombol kembali tidak menghilangkan progres; teks dapat dibaca, keyboard focus terlihat; jalur ID dan EN menuju modul ekuivalen. Tentukan skenario tugas, kondisi, batas waktu/steps jika disetujui, dan feedback dari pengguna nyata. Screenshot mendukung pemeriksaan visual, tetapi tidak membuktikan fungsi tombol atau kepuasan. Simulasi agen merupakan verifikasi awal; UAT tetap diberi label belum dilakukan sampai manusia menguji.

#### G-F — Evidence dan stop rule

Contoh baris register: `R-01, T-01, kandidat lokal v2, fixture 12 bank, expected 240, actual belum dijalankan, NOT TESTED, evidence tidak ada`. Setelah menjalankan uji nyata, isi actual dan lokasi log. Jangan mengubah expected ke nilai aktual hanya supaya lulus. Catat setiap run yang relevan. Contoh biaya ilustratif: biaya model input/output + API + waktu manusia; jika dua retry tidak menghasilkan evidence baru, replan/stop. Hash ZIP membuktikan identitas bytes, bukan bahwa kode benar. Verifikasi semantik memerlukan review dan tes; verifikasi independen memerlukan pemeriksa yang benar-benar berbeda dan menginspeksi bukti.

### Tiga seminar kasus dengan pembahasan

#### Seminar 1 · Ketika satu tanda mengubah makna dokumen

Sebuah dokumen matematika berisi “−5 < x ≤ 3”, tabel empat baris dan catatan kaki yang menjelaskan satuan. Setelah ekspor, halaman terlihat rapi tetapi tanda minus hilang. Di bagian lain, tanda lebih kecil berubah menjadi lebih kecil atau sama dengan.

**Apa yang harus diperiksa dahulu?** Pisahkan makna, urutan dan tampilan. Bandingkan isi asli dengan representasi setelah pemrosesan teks, kemudian dengan hasil visual dan teks yang diekstrak kembali. Bila sumber dan teks hasil ekstraksi benar tetapi gambar salah, periksa representasi visual dan ketersediaan glyph. Bila teks sudah berbeda sebelum render, telusuri tahap parsing atau normalisasi. Ekstraksi yang salah sendiri juga mungkin terjadi, sehingga satu cara baca tidak cukup.

**Pembuktian domain.** Pilih x = −5. Pertidaksamaan asli tidak menerima titik ini. Perubahan menjadi −5 ≤ x akan menerimanya. Uji juga titik 0 yang memenuhi syarat asli tetapi gagal jika batas kiri berubah menjadi 5. Titik 3 seharusnya tetap diterima. Dengan demikian, pengujian transformasi menyertakan konsekuensi semantik, bukan sekadar penampilan karakter.

**Keputusan.** Tahan keluaran yang mengubah makna. Setelah koreksi, uji simbol serupa, baris tabel, catatan kaki, pemenggalan halaman dan isi yang disalin. Jangan menjanjikan semua dokumen matematika aman berdasarkan tiga titik atau satu font. Catat jenis masukan yang memang didukung.

#### Seminar 2 · Naskah tersimpan tetapi bagian terakhir lenyap

Dua perangkat membuka bab yang sama. Perangkat pertama menyimpan paragraf A secara daring. Perangkat kedua menambahkan paragraf B saat luring, kemudian tersambung. Saat membaca ulang hanya B yang tersisa.

**Pertanyaan diagnosis.** Apakah perubahan pertama pernah diterima? Apakah kedua perangkat memakai revisi awal sama? Apakah sinkronisasi mengirim seluruh bab atau hanya bagian berubah? Adakah salinan lokal yang lebih baru daripada salinan server? Jawaban menentukan apakah masalahnya kegagalan penulisan, konflik sinkronisasi atau pemilihan versi saat membaca.

**Rekonstruksi.** Misalkan versi dasar berbunyi “Pagi tiba.” Versi pertama menambah “Ia berangkat.” Versi kedua menambah “Hujan turun.” Kedua tambahan bisa dipertahankan dalam salinan pembanding. Urutannya memengaruhi cerita. Bila kedua penulis juga mengubah subjek yang sama, penggabungan otomatis dapat menghapus maksud. Buat keputusan konflik tersedia bagi pengguna dan pertahankan versi yang dapat dipulihkan.

**Pengujian.** Coba penyimpanan berurutan, bersamaan, koneksi putus sebelum konfirmasi, pembukaan ulang dan ekspor. Periksa isi, bukan sekadar jam modifikasi. Sebelum menimpa naskah aktif dengan cadangan, pulihkan cadangan ke salinan terpisah dan bandingkan.

#### Seminar 3 · Ketika otomatisasi memindahkan beban

Satu tim memproses 60 dokumen. Cara lama memerlukan enam menit per dokumen, total 360 menit. Alur baru memakai 30 menit persiapan, satu menit tinjauan untuk setiap dokumen dan tambahan delapan menit untuk setiap pengecualian. Bila 12 dokumen menjadi pengecualian, totalnya 30 + 60 + 96 = 186 menit. Penghematan waktu kerja manusia 174 menit.

**Uji sensitivitas.** Dengan n pengecualian, alur baru memerlukan 90 + 8n menit. Agar lebih cepat daripada 360 menit, n harus kurang dari 33,75. Pada 33 pengecualian total 354 menit, sedangkan 34 memberi 362 menit. Inilah titik saat penghematan waktu berbalik. Hitungan mengasumsikan setiap pengecualian menambah delapan menit di luar tinjauan awal dan tidak ada biaya lain.

Jika proses mesin berlangsung semalaman, durasi kalender dapat lebih panjang walau jam manusia berkurang. Pisahkan waktu proses, waktu tunggu, koreksi dan waktu sampai hasil diterima. Jangan menyimpulkan otomatisasi menguntungkan sebelum menghitung biaya layanan, pemeliharaan dan dampak keluaran salah.

### Praktikum akhir tanpa ketergantungan pada alat

Ambil satu lembar. Tuliskan masalah yang Anda kuasai, satu contoh normal, satu batas dan satu kasus yang sering disalahpahami. Pilih satu tugas yang aman dibantu AI dan satu keputusan yang tetap Anda pegang. Tentukan acuan jawaban sebelum membaca hasil. Lakukan perubahan kecil pada contoh dan prediksi bagian mana yang wajib tetap benar.

| Dimensi | 0 · Belum terlihat | 1 · Dengan bantuan | 2 · Mandiri |
|---|---|---|---|
| Memahami masalah | Langsung memilih alat | Menyebut pengguna | Menjelaskan kebutuhan, bukti dan alternatif |
| Menentukan batas | Wewenang terbuka | Menyebut larangan umum | Menentukan data, tindakan dan keputusan manusia |
| Merancang pengujian | Hanya contoh normal | Menambah satu kegagalan | Menetapkan acuan independen dan kasus pembeda |
| Menangani revisi | Mengulang perintah | Memperbaiki gejala | Melindungi perilaku lama dan menelusuri sebab |
| Menilai manfaat | Hanya menunjukkan keluaran | Menyebut metrik | Membandingkan hasil, biaya, risiko dan ketidakpastian |

Gunakan profil nilai untuk memilih latihan berikutnya. Siswa dengan nilai tinggi pada pemecahan masalah tetapi rendah pada kewenangan memerlukan latihan pembatasan tindakan. Penjumlahan poin tidak memberi izin rilis. Untuk diskusi penutup, ajukan pertanyaan ini — **Bukti apa yang akan membuat Anda bersedia mengubah kesimpulan sendiri?**

<a id="bagian-8"></a>

## VIII · Indeks, glosarium dan rujukan

<a id="indeks"></a>

### Indeks 85 kompetensi

| ID | Kompetensi | Modul |
|---|---|---|
| [V01](#v01) | Vibe Coding Fundamentals | [M01](#m01) |
| [V02](#v02) | Computational Thinking | [M02](#m02) |
| [V03](#v03) | Problem Decomposition | [M02](#m02) |
| [V04](#v04) | Algorithmic Thinking | [M02](#m02) |
| [V05](#v05) | Programming Logic | [M02](#m02) |
| [V06](#v06) | Software Development Life Cycle | [M03](#m03) |
| [V07](#v07) | AI Capabilities and Limitations | [M01](#m01) |
| [V08](#v08) | Technical Literacy | [M04](#m04) |
| [V09](#v09) | Reading and Understanding Code | [M04](#m04) |
| [V10](#v10) | Technology Stack Selection | [M05](#m05) |
| [V11](#v11) | Prompt Engineering | [M07](#m07) |
| [V12](#v12) | Context Engineering | [M08](#m08) |
| [V13](#v13) | Specification Engineering | [M09](#m09) |
| [V14](#v14) | Requirement Engineering | [M06](#m06) |
| [V15](#v15) | Problem Engineering | [M06](#m06) |
| [V16](#v16) | Harness Engineering | [M11](#m11) |
| [V17](#v17) | Product Requirements Document (PRD) | [M09](#m09) |
| [V18](#v18) | Acceptance Criteria | [M09](#m09) |
| [V19](#v19) | Scope Management | [M06](#m06) |
| [V20](#v20) | AI Instruction Architecture | [M07](#m07) |
| [V21](#v21) | Frontend Development | [M12](#m12) |
| [V22](#v22) | Backend Development | [M13](#m13) |
| [V23](#v23) | Database Fundamentals | [M14](#m14) |
| [V24](#v24) | API Architecture | [M13](#m13) |
| [V25](#v25) | Authentication | [M15](#m15) |
| [V26](#v26) | Authorization | [M15](#m15) |
| [V27](#v27) | Session Management | [M15](#m15) |
| [V28](#v28) | Software Architecture | [M05](#m05) |
| [V29](#v29) | State Management | [M14](#m14) |
| [V30](#v30) | Dependency Management | [M05](#m05) |
| [V31](#v31) | AI Coding Agents | [M10](#m10) |
| [V32](#v32) | Agentic Workflow | [M10](#m10) |
| [V33](#v33) | Multi-Agent Systems | [M11](#m11) |
| [V34](#v34) | Agent Orchestration | [M11](#m11) |
| [V35](#v35) | Tool Calling | [M10](#m10) |
| [V36](#v36) | Model Context Protocol (MCP) | [M10](#m10) |
| [V37](#v37) | Agent Memory | [M08](#m08) |
| [V38](#v38) | Human-in-the-Loop | [M11](#m11) |
| [V39](#v39) | Agent Permissions | [M15](#m15) |
| [V40](#v40) | Context Window Management | [M08](#m08) |
| [V41](#v41) | Debugging | [M17](#m17) |
| [V42](#v42) | Unit Testing | [M16](#m16) |
| [V43](#v43) | Integration Testing | [M16](#m16) |
| [V44](#v44) | End-to-End Testing | [M16](#m16) |
| [V45](#v45) | Regression Testing | [M17](#m17) |
| [V46](#v46) | Test-Driven Development | [M16](#m16) |
| [V47](#v47) | Software Auditing | [M18](#m18) |
| [V48](#v48) | Code Review | [M18](#m18) |
| [V49](#v49) | Security Testing | [M15](#m15) |
| [V50](#v50) | Evidence-Based Verification | [M18](#m18) |
| [V51](#v51) | Git Fundamentals | [M19](#m19) |
| [V52](#v52) | GitHub Workflow | [M19](#m19) |
| [V53](#v53) | Development Environment | [M20](#m20) |
| [V54](#v54) | Staging Environment | [M20](#m20) |
| [V55](#v55) | Production Environment | [M20](#m20) |
| [V56](#v56) | CI/CD | [M20](#m20) |
| [V57](#v57) | Deployment | [M20](#m20) |
| [V58](#v58) | Rollback Strategy | [M21](#m21) |
| [V59](#v59) | Monitoring and Observability | [M21](#m21) |
| [V60](#v60) | Software Maintenance | [M21](#m21) |
| [A01](#a01) | AI Fundamentals | [M01](#m01) |
| [A02](#a02) | Problem Engineering | [M06](#m06) |
| [A03](#a03) | Requirements Engineering | [M06](#m06) |
| [A04](#a04) | Prompt Engineering | [M07](#m07) |
| [A05](#a05) | Context Engineering | [M08](#m08) |
| [A06](#a06) | Knowledge Engineering | [M08](#m08) |
| [A07](#a07) | Specification Engineering | [M09](#m09) |
| [A08](#a08) | Task Decomposition | [M02](#m02) |
| [A09](#a09) | AI Planning | [M10](#m10) |
| [A10](#a10) | Workflow Engineering | [M10](#m10) |
| [A11](#a11) | Tool Engineering | [M10](#m10) |
| [A12](#a12) | Agentic Engineering | [M10](#m10) |
| [A13](#a13) | Harness Engineering | [M11](#m11) |
| [A14](#a14) | AI Orchestration | [M11](#m11) |
| [A15](#a15) | Memory Engineering | [M08](#m08) |
| [A16](#a16) | AI Automation | [M22](#m22) |
| [A17](#a17) | AI Integration | [M13](#m13) |
| [A18](#a18) | AI Evaluation | [M16](#m16) |
| [A19](#a19) | AI Quality Assurance | [M18](#m18) |
| [A20](#a20) | AI Debugging & Recovery | [M17](#m17) |
| [A21](#a21) | AI Observability | [M21](#m21) |
| [A22](#a22) | AI Security & Governance | [M15](#m15) |
| [A23](#a23) | AI Cost Engineering | [M21](#m21) |
| [A24](#a24) | AI Product Engineering | [M03](#m03) |
| [A25](#a25) | AI Entrepreneurship | [M23](#m23) |

### Glosarium untuk membaca laporan teknis

| Istilah | Arti dan pembeda penting |
|---|---|
| Acceptance criteria | Kondisi yang dapat diperiksa untuk menerima kebutuhan tertentu |
| ADR | Architecture Decision Record, catatan pilihan desain, alternatif dan konsekuensinya |
| Agent | Sistem yang dapat menentukan tindakan berikut berdasarkan tujuan, kemampuan dan pengamatan |
| API | Application Programming Interface, kontrak komunikasi antarbagian sistem |
| Artefak | Hasil konkret yang bisa disimpan dan diperiksa, seperti naskah atau hasil ekspor |
| Audit trail | Urutan catatan yang menghubungkan keputusan, perubahan dan bukti |
| Baseline | Keadaan pembanding dengan versi dan lingkup yang diketahui |
| Build | Proses atau keluaran penyiapan artefak dari sumber dan dependensi |
| Cache | Salinan sementara untuk mempercepat akses yang dapat menjadi kedaluwarsa |
| Capstone | Tugas terpadu yang menggabungkan beberapa kemampuan pada satu kasus |
| Checkpoint | Catatan keadaan yang cukup untuk melanjutkan pekerjaan dengan aman |
| CI/CD | Integrasi berkelanjutan serta penyiapan atau penerapan perubahan secara berkelanjutan |
| Commit | Rekaman versi dalam riwayat Git yang terkait dengan induk dan metadata |
| Context window | Batas konteks yang dapat diproses sesuai konfigurasi model |
| Defect | Ketidaksesuaian terhadap perilaku yang disyaratkan |
| Dependency | Komponen, keputusan atau kondisi yang diperlukan pekerjaan lain |
| Diff | Perbedaan antara dua keadaan yang dibandingkan |
| Entitlement | Hak menggunakan manfaat tertentu berdasarkan kebijakan yang berlaku |
| Expected dan actual | Hasil yang ditentukan sebelum uji serta hasil yang benar-benar diamati |
| Fallback | Jalur alternatif ketika cara utama tidak dapat memenuhi tujuan |
| Fidelity | Kesetiaan hasil terhadap maksud, batas dan substansi sumber |
| Fixture | Data dan kondisi awal yang sengaja disiapkan untuk pemeriksaan berulang |
| Gate | Syarat untuk melewati titik keputusan tertentu |
| Ground truth | Acuan yang diterima untuk tugas evaluasi dengan asal dan batas yang jelas |
| Harness | Gabungan alat, pembatasan, pengamatan dan pemeriksaan yang mengelilingi pelaksana |
| Hash | Sidik data untuk membandingkan keutuhan terhadap acuan tepercaya. Tidak menjamin kebenaran isi |
| Held-out set | Contoh yang dipisahkan dari pengembangan untuk penilaian berikutnya |
| Idempotency | Sifat ketika pengulangan identik memiliki efek yang dimaksud sama dengan satu pelaksanaan |
| Invariant | Syarat yang harus tetap benar sepanjang perubahan yang dibolehkan |
| Latency | Durasi dari awal permintaan sampai titik respons yang didefinisikan |
| LLM | Large Language Model, model bahasa berskala besar |
| Log, metric, trace | Catatan peristiwa, besaran terukur, dan jejak hubungan pekerjaan lintas komponen |
| MCP | Model Context Protocol, protokol pertukaran konteks dan kapabilitas aplikasi AI |
| Mock dan stub | Pengganti komponen untuk mengamati interaksi atau memberikan respons terkontrol |
| MVP | Minimum Viable Product, lingkup minimum yang memberi manfaat dan memungkinkan pembelajaran secara layak |
| Oracle | Dasar memutuskan hasil benar atau salah secara independen dari keluaran yang diuji |
| P95 | Persentil ke-95. Untuk metode peringkat terdekat pada 100 durasi terurut, ambil pengamatan ke-95 |
| Patch | Perubahan terbatas untuk memperbaiki perilaku tertentu |
| PRD | Product Requirements Document, dokumen kebutuhan dan batas keputusan produk |
| Prompt injection | Masukan tak tepercaya yang berupaya memengaruhi perilaku sistem di luar maksud yang sah |
| Provenance | Asal, versi dan perjalanan suatu informasi sampai digunakan |
| Pull request | Usulan penggabungan perubahan yang dapat ditinjau |
| RAG | Retrieval-Augmented Generation, generasi respons yang memanfaatkan informasi hasil pengambilan |
| Refactoring | Menata ulang struktur internal sambil menjaga perilaku yang disepakati |
| Regression | Kerusakan perilaku yang sebelumnya benar akibat perubahan |
| Release candidate | Versi calon rilis yang masih harus melewati pemeriksaan |
| Rollback dan restore | Kembali ke keadaan versi yang sesuai dan memulihkan data dari salinan yang sah |
| Sandbox | Lingkungan terbatas dengan sumber daya dan izin yang dikendalikan |
| Schema | Definisi struktur, tipe dan aturan data |
| Scope creep | Perluasan lingkup tanpa keputusan perubahan yang memadai |
| Secret | Data rahasia pemberi akses seperti kredensial yang tidak sepatutnya muncul dalam prompt atau bukti |
| Smoke test | Pemeriksaan singkat untuk mengetahui apakah fungsi inti cukup sehat untuk tes lanjutan |
| State | Keadaan yang memengaruhi tindakan sistem pada suatu waktu |
| Technical debt | Beban masa depan akibat kompromi atau struktur yang menyulitkan perubahan |
| Throughput | Banyak pekerjaan yang diselesaikan per satuan waktu |
| Timeout | Batas menunggu respons. Terlewatinya batas ini belum membuktikan operasi tidak terjadi |
| Traceability | Kemampuan menelusuri kebutuhan ke keputusan, hasil dan bukti serta kembali ke asalnya |
| UAT | User Acceptance Testing, pemeriksaan penerimaan oleh pengguna atau wakil yang berwenang |
| Work order | Satuan penugasan dengan masukan, keluaran, wewenang dan kondisi selesai |

<a id="pustaka"></a>

### Sumber dan batas penggunaan

**S1** — VIBE CODE.md, bahan pemilik untuk kompetensi, orientasi, tingkatan dan kasus. **S2** — BRIEFING_AI_SYSTEMS_ENGINEERING.md, bahan pemilik mengenai sistem kerja AI. **S3** — master prompt asli dan paket pengarahan milestones versi 1.0, termasuk delapan naskah pengayaan, 85 uraian kompetensi, spesifikasi 29 modul dan register gerbang. Naskah ini menyatukan materi pendidikan ke dalam satu buku. Instruksi administratif proyek tidak menjadi aturan universal bagi siswa.

#### Rujukan internal Jago Prompt

Nomor J mengacu pada bab program Professional Vibe Coding. Nama bab mengikuti peta materi pemilik. Tautan disertakan untuk penelusuran dan dapat berubah. Isi buku dapat dipakai tanpa akses ke situs.

- [J01 · Tujuan sebenarnya dari vibe coding](https://jago-prompt.pages.dev/vibe-coding/01/)
- [J02 · Peran manusia, ChatGPT, agen eksekutor, dan auditor](https://jago-prompt.pages.dev/vibe-coding/02/)
- [J03 · Tingkat kematangan: dari ide sampai production](https://jago-prompt.pages.dev/vibe-coding/03/)
- [J04 · Enam belas standar tujuan vibe coding](https://jago-prompt.pages.dev/vibe-coding/04/)
- [J05 · Prinsip desain arsitektur](https://jago-prompt.pages.dev/vibe-coding/05/)
- [J06 · Menjadikan produk mudah digunakan dan sulit disalahgunakan](https://jago-prompt.pages.dev/vibe-coding/06/)
- [J07 · Kesiapan operasional, kapasitas dan biaya](https://jago-prompt.pages.dev/vibe-coding/07/)
- [J08 · Kanon Mursofi — Delapan Langkah Vibe Coding](https://jago-prompt.pages.dev/vibe-coding/08/)
- [J09 · Bagaimana delapan langkah menghasilkan enam belas standar](https://jago-prompt.pages.dev/vibe-coding/09/)
- [J10 · 50 Production Readiness Gates](https://jago-prompt.pages.dev/vibe-coding/10/)
- [J11 · Cara membuktikan kualitas: dari requirement sampai evidence](https://jago-prompt.pages.dev/vibe-coding/11/)
- [J12 · Siklus pengujian, status, defect dan keputusan GO/HOLD](https://jago-prompt.pages.dev/vibe-coding/12/)
- [J13 · Studi kasus: perbaikan kecil pada SaaS bank soal](https://jago-prompt.pages.dev/vibe-coding/13/)
- [J14 · Simulasi audit dan keputusan release](https://jago-prompt.pages.dev/vibe-coding/14/)
- [J15 · Template dokumen yang diperlukan](https://jago-prompt.pages.dev/vibe-coding/15/)
- [J16 · Prompt profesional siap digunakan](https://jago-prompt.pages.dev/vibe-coding/16/)
- [J17 · Kebiasaan profesional yang membedakan vibe coder](https://jago-prompt.pages.dev/vibe-coding/17/)
- [J18 · Proyek latihan terpadu](https://jago-prompt.pages.dev/vibe-coding/18/)
- [J19 · Evaluasi pemahaman dan kunci jawaban](https://jago-prompt.pages.dev/vibe-coding/19/)
- [J20 · Kamus ringkas dan referensi](https://jago-prompt.pages.dev/vibe-coding/20/)

#### Literatur, standar dan dokumentasi

Rujukan berikut ditinjau pada 16 Desember 2026 sesuai bagian yang digunakan. Publikasi ilmiah, spesifikasi, artikel praktisi dan laporan industri memiliki bobot berbeda. Rujukan pada satu dokumen tidak menyatakan seluruh contoh atau kerangka kelas berasal dari penulis tersebut. Parameter layanan dan versi perangkat lunak perlu dicek kembali untuk implementasi tertentu.

- **R01** [Simon Willison · A quote from Andrej Karpathy](https://simonwillison.net/2025/Feb/6/andrej-karpathy/) — Catatan sekunder tentang penggunaan awal istilah vibe coding pada Februari 2025.
- **R02** [Anthropic · Building effective agents](https://www.anthropic.com/research/building-effective-agents) — Perbedaan alur tetap dan pemilihan tindakan oleh agen. Panduan praktisi.
- **R03** [OWASP · Application Security Verification Standard](https://asvs.owasp.org/) — Persyaratan verifikasi keamanan aplikasi. Gunakan versi kontrol yang sesuai.
- **R04** [W3C WAI · WCAG 2 Overview](https://www.w3.org/WAI/standards-guidelines/wcag/) — Peta pengantar prinsip aksesibilitas.
- **R05** [NIST SP 800-218 · Secure Software Development Framework 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) — Praktik pengembangan perangkat lunak yang aman sepanjang siklus hidup.
- **R06** [NIST AI 600-1 · Generative Artificial Intelligence Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) — Jenis risiko dan pengelolaan risiko AI generatif.
- **R07** [Model Context Protocol · Authorization, 2025-11-25](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2025-11-25/basic/authorization.mdx) — Cakupan otorisasi transport pada revisi yang disebut. Periksa revisi implementasi sebelum menerapkan.
- **R08** [Chacon dan Straub · Pro Git](https://git-scm.com/book/en/v2) — Model kerja version control, pencatatan perubahan dan cabang.
- **R09** [Liu dkk. · Lost in the Middle, TACL 2024](https://aclanthology.org/2024.tacl-1.9/) — Eksperimen posisi informasi pada tugas konteks panjang.
- **R10** [Anthropic · Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — Pengelolaan masukan, pencatatan dan pemadatan konteks.
- **R11** [Anthropic · Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — Rancangan pekerjaan bertahap dan penyerahan keadaan lintas sesi.
- **R12** [Google SRE · Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Sinyal operasi dan pemantauan gangguan.
- **R13** [IETF · RFC 9110, HTTP Semantics §9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html) — Makna idempotensi permintaan HTTP.
- **R14** [OWASP · LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — Risiko instruksi dari sumber tak tepercaya dan mitigasi berlapis.
- **R15** [PostgreSQL · Transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html) — Demonstrasi transaksi, pembatalan dan visibilitas hasil.
- **R16** [Yao dkk. · ReAct](https://arxiv.org/abs/2210.03629) — Eksperimen penggabungan penalaran dan tindakan. Lihat tugas dan batas model dalam makalah.
- **R17** [Sumers dkk. · Cognitive Architectures for Language Agents](https://arxiv.org/abs/2309.02427) — Kerangka akademik tentang memori, tindakan dan keputusan agen.
- **R18** [Anthropic · Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) — Tugas, percobaan, penilai dan hasil akhir.
- **R19** [Chroma · Context Rot](https://research.trychroma.com/context-rot) — Laporan eksperimen industri mengenai panjang input. Tidak menetapkan ambang universal.
- **R20** [Lewis dkk. · Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) — Rujukan riset mengenai pengambilan pengetahuan dan generasi jawaban.
- **R21** [W3C · Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/) — Kriteria normatif aksesibilitas. Daftar cek ringkas tidak cukup untuk klaim kesesuaian.
- **R22** [Vaswani dkk. · Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Transformer dan kompleksitas perhatian penuh.
- **R23** [Yang dkk. · Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409) — Contoh optimasi prompt berbasis evaluasi. Hasil pada tugas penelitian tidak otomatis berlaku pada proyek lain.
- **R24** [NIST SP 800-34 Rev. 1 · Contingency Planning Guide for Federal Information Systems](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) — Konsep kontinuitas dan pemulihan. Sesuaikan dengan organisasi.
- **R25** [Google SRE · Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) — SLI, SLO dan hubungan dengan komitmen layanan.
- **R26** [Microsoft Learn · Architectural principles](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles) — Pemisahan tanggung jawab, keterkaitan dan arah dependensi.
- **R27** [MySQL 8.4 · InnoDB and the ACID Model](https://dev.mysql.com/doc/refman/8.4/en/mysql-acid.html) — Hubungan sifat transaksi dan jaminan sistem tertentu.
- **R28** [Baeldung · A Solid Guide to SOLID Principles](https://www.baeldung.com/solid-principles) — Pengantar praktisi desain berorientasi objek.
- **R29** [NIST · De-Identification of Personal Information](https://www.nist.gov/publications/de-identification-personal-information) — Risiko identifikasi ulang dan batas penyamaran identitas.
