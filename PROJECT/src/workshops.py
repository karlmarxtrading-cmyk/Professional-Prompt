"""Self-contained teaching projects. Same implementation, standalone demo and academy."""
import csv,hashlib,json,html,re,zipfile,io
from pathlib import Path
root=Path(__file__).resolve().parent
specs=list(csv.DictReader((root/'plan/VIBE_CODING_20_PROJECTS.csv').open(encoding='utf-8-sig')))
entries="""Halaman kelas kopi|Klik silabus harus menampilkan tiga topik dan memindahkan fokus. Escape menutup menu.|Syllabus must reveal three topics and move focus. Escape closes the menu.|CTA tanpa silabus|CTA without syllabus
Kuis pilihan ganda|Acak empat soal, satu poin per jawaban benar. Ulangi harus menghapus skor.|Shuffle four questions, award one point per right answer. Restart clears score.|Tidak ada cara mulai ulang|No way to restart
Kartu belajar|Balik untuk melihat arti. Simpan indeks kartu saat lanjut. Muat ulang pada kartu kedua.|Flip for definition. Persist index on Next. Reload on the second card.|Progres hilang saat dimuat ulang|Reload loses progress
Agenda belajar|Tolak tugas kosong. Ubah tenggat tanpa menambah baris. Simpan dan sediakan hapus.|Reject blank tasks. Edit due dates in place. Persist and support deletion.|Hanya bisa menambah dan menghapus|Only add and delete
Portofolio studio|Filter bidang. Tautkan proyek ke detail melalui hash. Uji tautan langsung dan kembali.|Filter by discipline. Link to detail via hash. Check deep link and return.|Nama tidak membuka detail|Names do not open details
Katalog kedai|Gabungkan kata kunci dan jenis, urutkan numerik termurah dahulu. Tangani hasil kosong.|Intersect keywords and type, sort by numeric price ascending. Handle empty results.|Urutan mengikuti data mentah|Follows input order
Keranjang belanja|Kalikan harga satuan dengan jumlah sebelum menjumlahkan. Nol menghapus baris. Tanpa pembayaran.|Multiply unit price by quantity before summing. Zero removes row. No payments.|Jumlah barang diabaikan|Quantity ignored in total
Kalkulator anggaran|Terima koma atau titik hingga dua desimal. Jumlahkan dalam satuan terkecil. Tolak nilai negatif.|Accept comma or dot up to two places. Sum in minor units. Reject negative values.|Bagian desimal terpotong|Decimals truncated
Dasbor penjualan|Gunakan baris hasil filter yang sama untuk batang, tabel dan total. Pekan 01 harus 50 unit.|Use the same filtered rows for bars, table and total. Week 01 must show 50 units.|Total mencakup dua pekan|Total includes both weeks
Editor Markdown|Tampilkan judul dan teks tebal dengan simpul DOM aman. Biarkan HTML sebagai teks. Unduh sumber.|Render headings and bold with safe DOM nodes. Leave HTML inert. Download source.|Tanda tebal tetap mentah|Bold syntax remains raw
Penyusun brief gambar|Pisahkan subjek dan elemen tetap. Tolak isian identik. Salin dan ekspor beserta rasio.|Separate subject and invariant. Reject identical entries. Copy and export with ratio.
Perencana storyboard|Pindah posisi bidikan tanpa mengubah durasi total. Batasi satu sampai 60 detik bulat per bidikan.|Reorder shots without changing total runtime. Require one to 60 whole seconds per shot.
Perancang formulir|Cegah label ganda dan kembalikan fokus ke isian wajib pertama yang kosong.|Prevent duplicate labels and focus the first missing required field.
Simulasi reservasi|Tandai pukul 09.00 sebagai terisi. Cegah pemilihan ganda dan jangan kirim pemesanan apa pun.|Reserve 09:00. Prevent double selection. Never submit an actual booking.
Papan Kanban|Pindah satu tahap lewat tombol keyboard. Pertahankan fokus, simpan posisi dan dukung urungkan.|Move one stage by keyboard. Retain focus, persist positions and provide undo.
Pencarian lokal|Dahulukan judul sama persis di atas tag. Terapkan filter kategori sebelum pemeringkatan.|Rank exact titles ahead of tags. Filter by category before ranking.
Catatan bacaan luring|Simpan halaman 0–80, tampilkan persentase dan tetap bekerja saat penyimpanan diblokir.|Persist pages 0–80, show percentage and keep working when storage is blocked.
Generator notulen|Wajibkan penerima, keputusan dan penanggung jawab. Pratinjau dan ekspor teks literal.|Require recipient, decision and owner. Preview and export literal text.
Komponen aksesibel|Kelola fokus dialog dan Escape. Ganti kontras tanpa memaksa transisi jika gerak dikurangi.|Manage dialog focus and Escape. Switch contrast and respect reduced motion.
Papan audit rilis|Impor larik JSON berisi ID unik. Tahan keputusan bila satu uji gagal, duplikat atau belum berjalan.|Import a JSON array with unique IDs. Hold for any failure, duplicate or unrun test.""".splitlines()
def meta(i):
 a=entries[i-1].split('|');s=specs[i-1];n=s['project_id'];tit=dict(id=a[0],en=s['brief_en'])
 fix=dict(id=a[1],en=a[2]);weak=dict(id='Buat '+a[0].lower()+' yang bisa dicoba.',en='Make a working '+tit['en'].lower()+'.')
 prompts=dict(id=f"Buat {a[0].lower()} untuk latihan lokal. {a[1]} Gunakan HTML semantik, CSS responsif dan JavaScript murni dalam bahasa Indonesia dan Inggris. Uji keyboard, tampilan 320 px, masukan tak sah dan alur utama. Sertakan kode, kasus uji dan catatan perubahan. Tanpa layanan eksternal.",en=f"Build a local {tit['en'].lower()} for learners. {a[2]} Use semantic HTML, responsive CSS and vanilla JS in Indonesian and English. Test keyboard operation, 320 px, invalid input and happy path. Return source, tests and change log. No external services.")
 return dict(id=n,title=tit,aim=fix,problem=dict(id=a[3],en=a[4]) if i<11 else None,weak=weak,prompt=prompts,module=s['module'])
projects={x['id']:x for x in map(meta,range(1,21))}
def prepare(out):
 dist=out/'downloads';dist.mkdir(exist_ok=True)
 for n,x in projects.items():
  folder=root.parent/'projects'/n;folder.mkdir(parents=True,exist_ok=True)
  js=(root/'static/js/demos.js').read_text(encoding='utf8');parts=re.split(r'^// VC\d+$',js,flags=re.M)
  js=parts[0]+parts[int(n[2:])].rstrip().removesuffix('}\n}').rstrip()+'\n }\n}\n'
  if n=='VC20':js=parts[0]+parts[-1]
  css="""*{box-sizing:border-box}body{font:1rem/1.6 system-ui,sans-serif;background:#fbfaf6;color:#211923;max-width:780px;padding:14px;margin:0 auto;--accent:#6e233a}button,input,textarea,select,a{font:inherit;border:1px solid currentColor;padding:10px;border-radius:8px;color:inherit;background:transparent}button,a{cursor:pointer}a{display:inline-block}header{margin:16px 0}button:disabled{opacity:.5}dialog{color:inherit;background:var(--paper,white)}@media(prefers-color-scheme:dark){body{--paper:#2a2526;--ink:#fff;--accent:#ffc4d6;--tint:#443639;background:#201c1d;color:#fff}option{background:#211923}}""" +(root/'static/css/demos.css').read_text()
  files={'demo.js':js,'style.css':css}
  for l in ('id','en'):
   for mode in ('a','b') if x['problem'] else ('b',):
    def file(k):return ('before-' if mode=='a' else '')+('index' if k=='id' else 'en')+'.html'
    files[file(l)]=f"""<!doctype html><html lang="{l}"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, follow"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'none'"><title>{x['title'][l]}</title><link rel="stylesheet" href="style.css"><script defer src="demo.js"></script><body><header><a href="{file('id')}">ID</a> <a href="{file('en')}">EN</a></header><main><h1>{x['title'][l]}</h1><p>{x['aim'][l]}</p><div data-demo="{n}" data-version="{mode}"></div></main></body></html>"""
  diff=(x['problem']['en']+' → ' if x['problem'] else 'First implementation · ')+x['aim']['en']
  files.update({'README.md':f"""# {n} · {x['title']['en']}
Open index.html via python -m http.server 8000 --bind 127.0.0.1 in this folder. Browser only, HTML/CSS/JS. No external dependencies at runtime. Local device storage only. Reset by clearing site data. No cloud or transactions. For QA install Python 3.12+, playwright and Chromium. Run python test.py. For A/B projects before-index.html shows the deliberately limited draft. Revert by restoring the last verified ZIP. Use an isolated static origin if hosting. Classroom example supplied for the owner's review. No third-party assets or licence grant on the Jago Prompt brand.""",
   'brainstorming.md':f"# 01–02 · {n}\n{x['weak']['id']}\n\n{x['weak']['en']}\n\nPengguna ingin mencoba tanpa akun. Bandingkan dengan proses manual di kertas. {x['aim']['id']} Apakah bisa dilakukan tanpa tetikus?\n\nPrefer a single local interaction over a sign-in flow. {x['aim']['en']} Can it be done by keyboard?",
   'PRD.md':f"# 03 · {x['title']['en']}\n{x['aim']['id']}\n\n{x['aim']['en']}\n\nScope · {specs[int(n[2:])-1]['minimum_functionality']}. Local browser state. No production data, authentication or remote writes. Use text nodes. Keyboard, empty, boundary and primary flows must be checked. See the executable probe in test.py.",
   'EXECUTE.md':'# 04–05 · ID\n'+x['prompt']['id']+'\n\n## EN\n'+x['prompt']['en'],
   'CHANGELOG.md':'# 06 · Feedback\n'+diff+'\n\nSee demo.js and the acceptance probe. Draft and revision share a harness.','QA.md':'# 07–08 · HASIL.ZIP · Audit GO/HOLD\nRun python test.py. Require a passing revised probe and inspect keyboard focus and narrow view. Hold on any unexpected result. Measured results from the delivered build are outside this source archive in evidence/final/tests/projects.json.'})
  files['test.py']=(root/'project_test.py').read_text().replace('PROJECT = None',f'PROJECT = "{n}"')
  with zipfile.ZipFile(dist/(n+'.zip'),'w') as z:
   for file,content in sorted(files.items()):
    b=content.replace('\r\n','\n').encode()
    (folder/file).write_bytes(b);z.writestr(zipfile.ZipInfo(file,(2026,12,13,0,0,0)),b,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
  x['sha256']=hashlib.sha256((dist/(n+'.zip')).read_bytes()).hexdigest()
