"""Item review for the instructional gate. Criteria apply to lesson materials, never to a student's score."""
from validate import *
findings="""Cek batas dua kalimat dan permintaan membawa satu soal secara terpisah. Respons B menguji risiko mengabaikan tindakan. Pada pengingat kedua hari pengiriman tidak menentukan tenggat.
Instruksi kedua menyebut pemilik dan waktu sebagai kolom tersendiri. Contoh foto Senin menyisakan satu kolom yang harus diklarifikasi.
Peran pengulas tidak mengesahkan janji layanan. Tanda tangan nilai pada soal transfer menguji batas mandat dalam konteks sekolah.
Kutipan berisi perintah tetap data untuk klasifikasi. Contoh JSON memberi kesempatan mengenali pembatas palsu sambil mempertahankan pujian.
Pasangan valid dan cacat harus diperiksa melalui penguraian dan tipe nilai. Kursi diwakili angka, sedangkan nol awal ISBN mengharuskan teks.
Label di luar kelas harus memiliki aturan tersendiri. Contoh emoji menuntut penerapan aturan baru, sehingga respons lama tidak cukup.
S1 mendukung waktu rutin. S3 mengubah keputusan hanya untuk 8 Mei. Siswa harus menolak perluasan pengecualian ke hari lain.
Periksa hasil dari arah sebaliknya. Sembilan pena ditambah enam yang sudah dibagi sama dengan isi tiga kotak.
Pembilang dan penyebut harus berasal dari pengamatan yang sama. Nilai terbaru 15 dari 30 membedakan laporan terkini dari rasio gabungan.
Ringkasan yang memangkas kata tetap tunduk pada jumlah dan larangan. Kapitalisasi Kelas Pagi memberi uji salin yang terukur.
Nama kunci state menghubungkan tiga langkah. Pesan akhir sengaja berbahasa Indonesia pada kedua versi. Status waitlist belum memiliki pemetaan.
Izin membuat berkas berbeda dari izin menimpa berkas lama. Contoh benturan nama menguji keputusan berhenti sebelum efek samping.
Pencarian harus menyertakan periode kuota. Dokumen yang menyebut angka tanpa bukti untuk Juni tidak mendukung kesimpulan.
Pemicu prosedur harus menentukan jenis masukan dan lokasi temuan. Pada kelompok berkas baru hanya VTT yang memenuhi syarat.
Nilai Y dengan teks kandidat terkunci, kemudian balik urutan. Dua seri dalam tiga uji menghalangi klaim menang mutlak dari satu hasil.
Masukkan pemilihan ganda sebagai uji negatif. Kelas penuh tidak dapat dikonfirmasi dari antrean. Jawaban yang terpotong merupakan bukti kegagalan respons untuk dibedah.
Migrasi diuji juga saat data lama rusak. Peralihan nomor 3 ke indeks 2 harus terjadi sekali agar proses berikutnya tidak menggeser data.
Tentukan aksi utama sebelum menyembunyikan rincian. Menutup dialog dengan Escape perlu mengembalikan fokus ke kendali pembuka.
Perubahan label tidak memberikan izin untuk mengganti kunci simpanan. Periksa jp.VC03 dan hasil pencarian setelah perubahan dibatasi.
Uji kembali nominal dalam perseratus. Teks mirip tag pada tugas editor harus tetap teks tanpa membentuk elemen.
Keputusan tahan diberi bukti yang bisa dicari. Satu tujuan hilang dari dua belas harus punya rencana pemulihan sebelum migrasi.
Ruang kosong kiri pada IMG002 dapat dinilai terhadap siluet dan keranjang. Orientasi baru mengubah perhitungan menjadi 300 piksel di sisi atas.
Arah bayangan dan bentuk kilau dinilai terpisah. IMG001 dan IMG134 memberi pembanding visual. Perbedaan antargambar tidak membuktikan kausalitas satu variabel.
IMG003 memperlihatkan sambungan yang bisa diperiksa. Untuk ukuran tas dibutuhkan bingkai dengan pembanding. Jarak kamera pasti tidak disimpulkan dari tekstur.
Huruf PAGI hadir sebagai teks yang bisa dipilih di atas foto. Kesalahan huruf dan masukan mirip HTML dapat diuji. Dua margin menyisakan 272 piksel.
Warna terlihat, sedangkan kemampuan produk memerlukan bukti lain. Jumlah pengikat berbeda mengharuskan penahanan identifikasi SKU.
Dua tampak ruang mengikat jendela dan pintu. Perubahan pada kain dibandingkan dengan masker. Perhitungan sisa ruang belum membuktikan jalur aman untuk semua ukuran.
Tiga tampak karakter asli memperlihatkan dua lensa dari depan dan satu dari samping. Isolasi warna syal menguji perubahan identitas yang diizinkan.
Bandingkan label, batang dan angka tabel setelah nilai berubah. Representasi tiga perempat di empat petak menguji perpindahan bentuk.
Garis waktu enam detik memisahkan pembuka, aksi dan penutup. Pemangkasan satu detik masih mempertahankan aksi. Ini latihan papan cerita.
Diagram jarak relatif menguji perbedaan perpindahan kamera dan kurir. Kamera terkunci menyingkap gerak kurir yang semula saling meniadakan.
Uji kontrak T dan I memakai durasi serta batas gerak sama. Hanya I memuat berkas awal. Pergeseran daun melampaui batas tiga piksel. Perbandingan hasil sintesis teko masih terbuka.
Posisi gagang menjadi tanda diskontinuitas yang dapat dipulihkan. Pada serah terima buku, pemegang dan orientasi sampul perlu terus dicatat.
Rekaman layar VC12 membuktikan tindakan lokal dan waktu takarir. Nominal baru menyisakan 8720 perseratus. Rekaman layar dikecualikan dari kuota generasi.
Hitung rata-rata berbobot sebelum menerapkan syarat wajib. Skor 4 tetap menghasilkan HOLD jika hak musik belum lengkap meski urutan dibalik.
Jatah ujaran berkurang mengikuti durasi jeda. Rekaman berlisensi dipakai untuk menyimak waktu. Naskah kelas tetap arahan untuk narator. PDF memiliki tiga bagian bunyi.
Dua campuran memakai suara yang sama dengan selisih musik 14 dB. Kata yang terdengar dicatat pendengar. Geser nada 300 ms agar tidak menutup kata terakhir.
Interval yang bertindihan harus menghentikan unduhan. Cocokkan awal petunjuk ketiga dengan akhir kedua pada 2500 ms dan cek VTT kedua bahasa.
Kontrak berkas mengikat versi dan durasi sebelum serah terima. Sumber tabel v3 harus diterapkan ulang pada grafik lama.
Periksa bukti yang bisa dijalankan dari proyek. Satu sesi tanpa penyimpanan tidak membuktikan persistensi sesudah muat ulang atau kesiapan publikasi.""".splitlines()
def audit(identity):
 z=E/'teaching';m=get(W/'data/pro/modules.json');routes=get(W/'data/routes.json');plan=rows(R/'src/plan/ACADEMY_40_MODULES.csv')
 r=get(z/'results.json');pilot=get(z/'pilot.json');data=get(D/'recordings.json')['runs']
 assert len(findings)==len(m)==len(plan)==40 and len(set(findings))==40
 for doc,n in [(pilot,34),(r,160)]:
  assert doc['website_sha256']==identity and not doc['errors'] and len(doc['checks'])==n
  for a in doc['checks']:
   assert a['passed'] and a['negative']['guarded'] and all(all(t.values()) for t in a['negative']['results'])
   assert len(a['answer_status'])==2 and all(t['result']=='match' for t in a['answer_status'])
   assert a['export_sha'] and a['open_work']
 assert len(r['axe'])==34 and all(not t['violations'] for t in r['axe'])
 assert len(r['playback'])==12 and all(t['before_click']==0 and t['duration']==4 and t['ended'] and not t['failed'] for t in r['playback'])
 assert len(r['tools'])==52 and all(t['passed'] for t in r['tools'])
 assert len(rows(E/'sound/rights.csv'))==7
 review={}
 for i,(spec,comment) in enumerate(zip(plan,findings),1):
  k=spec['module_id'];v=m[k];h=v['workshop'];checks=[a for a in r['checks'] if a['key']==k]
  assert k==f'PA{i:02d}' and {(t['lang'],t['theme'],t['width']) for t in checks}=={(l,a,b) for l in ('id','en') for a,b in [('light',1280),('dark',320)]}
  assert h['sample'] in routes and h['case_id']==k+'-AB'
  for language in ['id','en']:
   for field in ('audience','concept','test','expected','feedback','transferTest','transferExpected','transferFeedback','veto'):assert h[field][language].strip()
   assert v['weak'][language]!=v['prompt'][language] and h['test'][language]!=h['transferTest'][language]
   assert h['feedback'][language]!=h['transferFeedback'][language]
   assert v['sources'] and v['transfer'][language] and v['sample'][language]
  assert h['evidence']=={n:data[k][n]['text_sha256']for n in ('weak','prompt')}
  assert len(set(h['evidence'].values()))==2
  for language in ('id','en'):
   j=(W/routes[k][language]).read_text(encoding='utf8')
   assert all(x in j for x in ('id="exact"','id="guided"','id="transfer"','jp-grade','clinic.js'))
  specific=[x for x in r['tools'] if x['key']==k]
  review[k]=dict(outcome=spec['observable_outcome_en'],audience=h['audience']['id'],prerequisite=h['prerequisite'],next_module=h['next'],demonstration=h['sample'],case=h['case_id'],check=h['test']['id'],answer=h['expected']['id'],feedback=h['feedback']['id'],transfer_check=h['transferTest']['id'],transfer_answer=h['transferExpected']['id'],transfer_feedback=h['transferFeedback']['id'],mandatory_failure=h['veto']['id'],review_note=comment,reviewed=now,student_grade='PENDING_REVIEW',tested_states=len(checks),instrument_tests=len(specific),website_sha256=identity)
 for field in ('outcome','check','transfer_check','mandatory_failure'):assert len(set(x[field] for x in review.values()))==40
 return review
if __name__=='__main__':
 t=audit(treeID(tree(W)));print(len(t),'module reviews')
