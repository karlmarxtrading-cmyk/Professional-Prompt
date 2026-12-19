from source import *
a=read('blocks.json');units=read(D/'frozen.json')
ks=list(starts.values())
old='01 02 08 16 15 02 15 12 18 01 18 03 08 15 05 16 13 16 11 17 02 02 02 05 06 05 13 13 11 12 14 12 03 07 10 18 07 18 05 11 04 10 18 13 14 18 20 20 20'.split()
assert len(ks)==len(old),(ks,len(old))
prior=dict(zip(ks,('MC'+n for n in old)))
def info(k):
 group=[x for x in a if x['k']==k];n=ks.index(k);m=k.startswith('M')
 origin=next((x for x in group if x['t']=='h4' and m or not m and x['t'].startswith('h') and x['t']!='header'))
 label=origin['id'];en=origin.get('en','')
 if m:
  req=lines[origin['i']+2];needs=re.findall(r'M\d\d',req);level=req.split(' ·')[0][1:]
  goal=next(x for x in group if x['id'].startswith('**Tujuan'));obj=goal['id'].split('—')[-1].strip();eng=goal.get('en','').split('—')[-1].strip()
 else:
  needs=([ks[n-1]] if n and n<46 else []);level='Foundation' if n<3 else 'Reference' if n>=46 else 'Applied';obj=eng=''
 assert all(ks.index(q)<n for q in needs),(k,needs)
 return dict(title=[label,en],needs=needs,level=level,obj=[obj,eng],minutes=3+sum(len(x['id'].split()) for x in group)//155,old=prior[k])
def ledger():
 for uid,bid,h,r,t,z,k,tag in units:
  yield [uid,bid,h,r,t,z,'','L'+str(r),'L'+str(r),'ENRICH' if k!='index' else 'NEW',prior[k],k,key(k),path(k,'id'),tag,path(k,'en'),tag,*['PENDING']*4,'','planned','','frozen.json','','']
def curr():
 for k in ks:
  m=info(k)
  yield [k,key(k),*m['title'],*m['title'],m['level'],';'.join(m['needs']),*m['obj'],m['minutes'],';'.join(x[0]for x in units if x[-2]==k),prior[k],path(k,'id'),'main',path(k,'en'),'main','practice','feedback','reading']
if __name__=='__main__':
 (D/'SOURCE_AUDIT.md').write_text(f"""# Inventaris / Inventory

ID · Pilih master di akar (17 Des), bukan rancangan lama dalam contract (16 Des). SHA-256 {sha(master)}. Baca penuh UTF-8, 2.493 baris. Pemeriksaan pertama menggunakan markdown-it-py dengan tabel, kedua memindai setiap rentang fisik dan memastikan semua baris nonkosong terwakili, termasuk tautan dan blok Python. AST.json menyimpan struktur induk. Inventaris merinci judul, baris tabel beserta kepala, butir daftar, kutipan dan paragraf. Pemisah tabel, penanda, identitas dan dua judul navigasi tetap dilacak. Unit adalah pernyataan dalam konteks paragraf, relasi judul, baris perbandingan, butir, contoh dan sumber. Bukti G dipisah dari pertanyaan, fungsi dari tes. Nomor baris menjadi identitas stabil. Pembacaan semantik berlanjut selama penyuntingan dan peninjauan.

EN · Root edition selected by location, recency and status. Markdown AST and separate line walk cover every nonblank span, with one fenced program. Lists, tables and quotes use leaf blocks and parent spans. 1,520 blocks, 1,353 substantive, {len(units)} units. Preserve headings that convey structure. Never deduplicate by topic. Each claim retains its full context at its block anchor. Frozen denominator SHA-256 {sha(D/'frozen.json')}. PASS requires both locales rendered and both meanings reviewed. Audit internal links, claims about HTTP, MCP, SLOs, classification, scoring and source provenance. S3 describes prior editorial inputs. Treat the supplied book as authoritative. J01–20 have local destinations. Fifty teaching gates must remain distinct from the legacy register and the fifteen package checks. / Tiga kelompok gerbang mempunyai konteks berbeda.
""",encoding='utf8')
 table(D,'KNOWLEDGE_TRACEABILITY',ledger());status(2,['SOURCE_BLOCK_INVENTORY.csv','frozen.json','SOURCE_AUDIT.md'])
 table(D,'CURRICULUM_MAP',curr())
 (D/'INTEGRATION_BLUEPRINT.md').write_text("""# Sistem kerja AI / AI systems

ID · Tambah jalur pendalaman di bawah masterclass. Gunakan registry academy, shell, menu, tema, progres opsional jp.done.*, rute en/ dan komponen yang ada. Pertahankan 20 bab dan semua jangkar. Jalur mengantar dari nilai kuis ke wewenang, spesifikasi, agen, 29 kasus sesuai dependensi, audit, register, seminar, proyek dan referensi. Pemula mulai dari kuis. Pengguna mahir langsung menuju kode V/A, gerbang, atau istilah. Tiap kasus mengaitkan tujuan → masalah → pertanyaan → bukti → pembahasan → latihan variasi. Tautkan bab lama menurut fungsi (MC13 membahas visibilitas, MC11 acuan, MC12 kegagalan, MC10 alat register). Tidak ada pemindahan progres antarprogram. Perkiraan waktu memakai 155 kata/menit + tiga menit berpikir.

EN · Extend the existing catalogue, keep the prior title and chapter entry, expose the applied path alongside it. Route by topic in source order with prerequisite links and no locks. Native sections, short reading measure, decision before disclosure, cross-references, local table scrolling. Compile one language and lesson at a time. Preserve shared styles, header, alternate links, bookmarks, old search results, originals, assets, CSP and privacy. Surface identifiers in global search and detailed terms in the course index. Tackle A25 versus PA25, distinguish the two gate registers. Use a single paired data source. Protect every old URL and control. Estimate reading at 155 wpm plus three minutes of practice.

G01 hashes → G02 real build & browser → G03 frozen inventory → G04 exact anchor reconciliation → G05 primary references and local code → G06 language, routes and interaction parity → G07 prerequisite graph, rubric and role tasks → G08 compare discovery before and after → G09 320/390/768/1024/1440, keyboard, zoom, contrast and axe → G10 original tests and asset reconciliation → G11 cold/repeat, three runs or more, investigate +5% or 50ms, no consistent loss. New lesson targets 2500ms, CLS 0.1, interaction proxy 200ms → G12 clean serve, crawl and console → G13 safety checks and changes → G14 private root limits → G15 clean archive, hash, rebuild, smoke and prior decisions. See BASELINE_REPORT.md for test families.
""",encoding='utf8')
 status(3,['CURRICULUM_MAP.csv','INTEGRATION_BLUEPRINT.md']);print(len(ks),[k for k in ks if not info(k)['needs']])
