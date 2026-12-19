"""Professional extensions to Jago Prompt. Render in the active locale of build.py."""
import __main__ as B, csv, json, hashlib, re
from workshops import projects,prepare,root
from __main__ import L,local,ref,link,btn,section,shell,start,esc,url,pair,save,jsdata,copy_button,fav,opts,PAGES,NAV
def rows(prefix):return list(csv.DictReader(next((root/'plan').glob(prefix+'*.csv')).open(encoding='utf-8-sig')))
def pnum(i):return f'PA{i:02}'
def num(k):return int(k[-2:])
def bi(s):return local(pair(s))
def label(k):return local(NAV[k])
def go(k):return link(k,label(k),'text-link')
def actions(*args):return '<div class="actions deck">'+''.join(args)+'</div>'
def fold(title,body,attr=''):return f'<details class="fold" {attr}><summary>{esc(title)}</summary>{body}</details>'
def box(text):return '<p>'+esc(text)+'</p>'
def page(k,desc,body,parent=None,scripts=(),eyebrow=None):
 return shell(label(k),desc,start(label(k),desc,parent,eyebrow)+section(body,'jp-content'),scripts)
def register(k,title,path,parent=''):
 NAV[k]=pair(title) if type(title)==str else title
 assert k not in PAGES
 PAGES[k]=(path+'/index.html','en/'+path+'/index.html');groups[k]=parent or k
groups={}
NAV['builder']=pair('Prompt Builder|Prompt Builder')
for k,s in [('studio','Studio kreatif|Creative Studio'),('academy','Prompt Academy|Prompt Academy'),('prolabs','Lab profesional|Professional Labs'),('collection','Koleksi praktik|Practice collection'),('compare','Sebelum dan sesudah|Before and after'),('methods','Atlas metode|Method atlas')]:register(k,s,k)
tracks={k:pair(v) for k,v in zip(['FOUNDATION','AGENTS','CODING','IMAGE','VIDEO','AUDIO','PRODUCTION'],['Dasar|Foundations','Agen|Agents','Vibe coding|Vibe coding','Gambar|Images','Video|Video','Audio|Audio','Produksi|Production'])}
studios={'web':'Website & aplikasi|Websites & apps','image':'Gambar profesional|Professional images','video':'Video & animasi|Video & animation','write':'Tulisan & dokumen|Writing & documents','ads':'Iklan & pemasaran|Marketing & ads','edu':'Media pendidikan|Education','audio':'Arahan audio|Audio direction'}
programs={'web':[16,17,18,19,20,21,39,40],'image':list(range(22,30)),'video':list(range(30,36))+[38],'write':[2,3,4,5,7,8,9,10,11,12,13,14,15],'ads':[22,25,26,34,36,37,39],'edu':[1,5,6,7,13,29,38,40],'audio':[36,37,38,34]}
for k,s in studios.items():register(k,s,'studio/'+k,'studio')
mods={};labs={};shots={x['key']:x for x in B.data('pilot')};priority=B.data('priority');capture=B.data('capture')
images={'IMG001':'Foto katalog|Catalogue packshot','IMG002':'Ruang untuk judul|Room for a headline','IMG003':'Detail sambungan|Material detail','IMG133':'Ubah warna enamel|Recolour the enamel','IMG134':'Ubah arah cahaya|Redirect the light'}
alts=['Teko burgundi dengan dua paku keling perak di atas latar gading.|Burgundy kettle with two silver rivets against ivory.','Teko dan cangkir di kanan meja dengan dinding kosong di kiri.|Kettle and cup on the right with an open wall to the left.','Paku keling kuningan di antara enamel dan kayu berpori.|Brass rivet between enamel and porous wood.','Teko hijau kebiruan dengan gagang kayu terang.|Deep teal kettle with pale wooden handle.','Pantulan putih sempit dan bayangan keras ke kanan.|Narrow white reflection and hard shadow to the right.','Teko beralas lebar yang hampir memenuhi bingkai.|Broad-based kettle filling most of the frame.','Teko di tengah meja di antara buah dan penyaring kopi.|Centred kettle among berries and a coffee filter.','Seluruh teko tampak di depan penyaring dan tanaman.|Full kettle in front of a filter and plant.']
for k,a in zip([*images,'IMG001-before','IMG002-before','IMG003-before'],alts):shots[k]['alt']=pair(a)
for k,t in images.items():register(k,t,'studio/image/'+k.lower(),'studio')
for k,m in projects.items():register(k,m['title'],'studio/web/'+k.lower(),'studio')
for spec,d in zip(rows('ACADEMY'),B.data('academy'),strict=True):
 k=spec['module_id'];i=num(k);d['id']=k;d['track']=spec['track'];d['sources']=spec['source_member_paths'].splitlines();d['lab']=[];d['project']=[n for n,x in projects.items() if x['module']==k]
 d['chapter']=[2,14,2,21,3,12,16,4,15,15,16,21,16,19,20,19,18,18,19,20,20,17,17,17,22,22,17,17,3,23,23,17,23,22,20,17,17,23,19,25][i-1]
 d['title']={l:spec['title_'+l] for l in ['id','en']};mods[k]=d
 register(k,d['title'],'academy/'+k.lower(),'academy')
lab_names='Tujuan dan batasan|Data atau instruksi|Validasi JSON|Contoh pembanding|Bukti dan ketidakpastian|Kontrak serah terima|Izin alat|Pencarian konteks|Paket keterampilan|Kritik dan revisi|Dari PRD ke tes|Tampilan dan keyboard|Audit perubahan|Komposisi gambar|Cahaya dan material|Penyuntingan dan kontinuitas|Waktu dan kamera|Mutu temporal|Audio dan takarir|Keputusan rilis'.split('|')
for s,title in zip(rows('PROFESSIONAL'),lab_names,strict=True):
 k=s['lab_id'];labs[k]=s['module_refs'].split(',')
 for m in labs[k]:mods[m]['lab'].append(k)
 register(k,dict(id=title,en=s['title_en']),'prolabs/'+k.lower(),'prolabs')
for k,d in mods.items():
 if not d['lab']:d['lab']=[min(labs,key=lambda a:min(abs(num(k)-num(x)) for x in labs[a]))]
 for field in ('goal','weak','prompt','why','sample','transfer'):assert all(d[field][l].strip() for l in ['id','en'])
assert (len(mods),len(labs),len(projects))==(40,20,20)
prepare(B.out)
catalogue_index=[]
for k,d in mods.items():
 prefix={'ANTH':'ANTH','SKILL':'SK','DAIR':'DAIR','GEN':'GEX','NANO':'NANO'}
 src=d['sources'][0].split('/')[0]
 group=next((a for a,s in [('ANTH','prompt-eng-'),('SKILL','skills-'),('DAIR','Prompt-Engineering'),('GEN','genmedia-'),('NANO','Awesome-')] if src.startswith(s)))
 rid=prefix[group]+f'{num(k):04d}'
 d['prompt_id']=rid
 catalogue_index.append({'id':rid,'title':d['title'],'module_ids':[k],'original':{'text':d['prompt']['en'],'language':'en','sha256':hashlib.sha256(d['prompt']['en'].encode()).hexdigest()},'translations':d['prompt'],'source_units':d['sources'],'outcome_tags':[d['track']],'studio':[a for a,v in programs.items() if num(k) in v],'model_constraints':'general','example_ids':d['project']+[k+'#experiment',k+'#worked'],'rights_status':'class_original','revision_of':k+'#weak','routes':dict(zip(('id','en'),PAGES[k]))})
assert len({x['original']['sha256'] for x in catalogue_index})==40
jsdata('data/pro/prompts.json',catalogue_index)
import clinic
clinic.enrich(mods)
jsdata('data/pro/modules.json',mods);jsdata('data/pro/projects.json',projects)
def record(k):
 if k in mods:return mods[k]['prompt']['en']
 if k in projects:return projects[k]['prompt']['en']
 return shots[k]['args']['prompt']
def topics():
 for k in groups:
  terms=' '.join(NAV[k].values())
  if k.startswith('MC'):terms+=' '+B.masterclass.keywords(k)
  if k in field.cards:terms+=' '+field.terms(k)
  if k in mods:terms+=' '+mods[k]['prompt_id']+' '+' '.join(mods[k]['goal'].values())+' '+' '.join(z[1] for z in priority if z[3]==k)
  if k in mods or k in projects or k in images:terms+=' '+record(k)
  yield {'id':k,'t':label(k),'url':B.pth(k),'terms':terms,'label':label(groups[k])}
def pic(k,sz='small',eager=False):
 x=shots[k];p=ref('assets/media/images/'+k)
 return f'<img src="{p}-480.webp" srcset="{p}-480.webp 480w, {p}-960.webp 960w, {p}.webp {x["width"]}w" sizes="{"(max-width:740px) 94vw, 48vw" if sz=="wide" else "(max-width:490px) 44vw, (max-width:1000px) 45vw, 32vw" if B.curr in ("home","studio") else "(max-width:720px) 90vw, 32vw"}" width="{x["width"]}" height="{x["height"]}" alt="{esc(local(x["alt"]))}" loading="{"eager" if eager else "lazy"}" decoding="async">'
def inspect(k):return f'<a class="jp-inspect" href="{ref("assets/media/images/"+k+".webp")}" target="_blank" rel="noopener noreferrer">{pic(k,"wide")}<span>{L("Lihat ukuran penuh","Full resolution")} ↗</span></a>'
def movie():
 l=B.lang;base=ref('assets/media/screen-'+l);c=capture[l]
 return f'''<figure class="jp-clip"><video controls playsinline preload="none" width="960" height="760" poster="{base}.webp" aria-label="{L('Rekaman layar perencana storyboard','Storyboard planner screen recording')}" data-file="{base}.mp4"><track kind="captions" srclang="{l}" src="{base}.{l}.vtt" label="{l.upper()}" default><track kind="captions" srclang="{'id' if l=='en' else 'en'}" src="{base}.{'id' if l=='en' else 'en'}.vtt"></video>
 <button class="btn btn-primary play js-only" type="button">{L("Putar rekaman layar","Play screen recording")} · {c["duration"]:.1f} s</button><figcaption>{L('Rekaman browser VC12 dengan dua nada penanda. Tanpa narasi.','VC12 browser capture with two timing tones and no narration.')} <a href="{base}.mp4">{L("Buka MP4","Open MP4")}</a></figcaption></figure>'''+fold(L('Transkrip dan keterangan bunyi','Transcript and sound notes'),box(local(mods['PA34']['sample']))+box(L('Nada rendah pada 1 dtk menandai isian. Nada tinggi pada 3 dtk menandai penambahan.','The low cue at 1 s marks entry. The high cue at 3 s marks addition.')))
def feature():
 return f'''<div class="wrap jp-head"><div><p class="eyebrow">Jago Prompt · Professional Academy</p><h1 class="hero-title">{L("Apa yang ingin Anda","What do you want to")} <span class="accent">{L("ciptakan?","create?")}</span></h1></div><p>{L("AI itu jenius, manusia itu ahli","AI is brilliant. Humans are the experts.")}<br>{L("Pilih karya, periksa hasilnya, lalu coba sendiri.","Choose a project, inspect the result and try it yourself.")}</p></div>'''
def preview(k,theme='light'):
 p=ref('assets/media/demo/'+k+'-'+B.lang+'-'+theme+'.webp')
 return f'<img class="dthumb" width="600" height="300" loading="lazy" decoding="async" alt="{L("Tampilan demo","Demo screen")} · {esc(label(k))}" src="{p}">'
def tiles():
 items=''
 for i,k in enumerate(list(studios)[:-1]):
  v=[f'<div class="jp-paper jp-code"><small>HTML &nbsp; CSS &nbsp; JS</small><b>&lt; {L("Kelas","Class")} /&gt;</b><em>VC01 &nbsp; ↗</em></div>',pic('IMG001','small',True),f'<img src="{ref("assets/media/screen-"+B.lang+".webp")}" alt="{L("Tampilan perencana storyboard","Storyboard planner interface")}" width="960" height="760" loading="lazy"><span class="jp-screen">▶ &nbsp; VC12</span>',f'<div class="jp-paper jp-letter"><small>{L("NOTULEN","MINUTES")} &nbsp; / &nbsp; 02</small><b>{L("Kirim naskah","Send draft")}</b><em>Rani &nbsp; / &nbsp; {L("Jumat","Friday")}</em></div>',pic('IMG002'),'<div class="jp-paper jp-math"><small>PA08</small><b>19 + 5 = 24</b><em>'+L('Cek balik','Inverse check')+'</em></div>'][i]
  if k=='web':v=preview('VC01','dark')
  items+=f'<a class="jp-tile" href="{url(k)}"><div class="jp-art">{v}</div><div class="jp-tile-label"><span>{label(k)}</span><span aria-hidden="true">↗</span></div></a>'
 return '<div class="wrap jp-hub"><div class="jp-tiles">'+items+'</div>'+actions(*(go(k) for k in ['gallery','cinema','compare','audio','academy','prolabs','builder']))+'</div>'
def gallery(keys):
 chunks=[]
 for k in keys:
  s=mods.get(k,projects.get(k,{}));what=s.get('goal',s.get('aim',shots.get(k,{}).get('alt')))
  visual=pic(k) if k in images else preview(k,'dark' if num(k) in (1,5,7,9,11,16,19) else 'light') if k in projects else ''
  desc=local(what) if what else ' · '.join(labs[k])
  track=local(tracks[s['track']]) if k in mods else L('Demo aktif','Live demo') if k in projects else L('Gambar AI','AI image') if k in images else L('Latihan lokal','Local exercise')
  chunks.append(f'<article class="jp-card">{visual}<div><small>{k} &nbsp; / &nbsp; {track}</small><h2>{link(k,label(k))}</h2><p>{esc(desc)}</p><span data-jdone="{k}"></span></div></article>')
 return '<div class="jp-grid">'+''.join(chunks)+'</div>'
def edit(k,txt=None,reading=None):
 txt=txt or record(k)
 return f'''<div class="jp-prompt"><div class="jp-line"><h2>{L("Prompt eksekusi","Execution prompt")}</h2>{actions(copy_button("exact",L("Salin asli","Copy original")),fav(k))}</div><pre id="exact" lang="en">{esc(txt)}</pre>
 {fold(L('Terjemahan Indonesia','Indonesian translation'),'<p lang="id">'+esc(reading)+'</p>') if reading else ''}
 {fold(L('Sesuaikan dan unduh','Customize and download'),f'<label>{L("Versi Anda","Your version")}<textarea id="draft" lang="en" rows="7">{esc(txt)}</textarea></label>'+actions('<button type="button" class="btn btn-ghost" data-dup="draft">'+L("Salin versi saya","Copy my version")+'</button>',exports('draft'),'<button type="button" class="btn btn-ghost" id="undo-draft">'+L("Atur ulang","Reset")+'</button>'))}</div>'''
def exports(k):return f'<button type="button" data-save="{k}" class="btn btn-ghost js-only">{L("Unduh","Download")} ↓</button>'
def paths(k):
 return actions(*(go(n) for n in k))
def review(k):
 return fold(L('Beri nilai dengan bukti','Score with evidence'),f'''<p>{L("Beri 0 jika syarat tidak terpenuhi, 1 jika cacat besar, 2 jika sebagian, 3 jika hanya cacat kecil, atau 4 jika seluruhnya terbukti. Pelanggaran izin atau perubahan maksud menghentikan rilis.","Use 0 for a missing requirement, 1 for major defects, 2 for partial, 3 for minor defects and 4 for complete evidence. Stop for missing rights or changed intent.")}</p><div class="jp-grade">{''.join('<label>'+bi(q)+'<select><option value="">—</option>'+opts([(i,i) for i in range(5)])+'</select></label>' for q in ['Maksud|Intent','Ketepatan|Accuracy','Mutu teknis|Technical quality','Syarat khusus|Task criterion'])}<label>{L("Bukti atau letak cacat","Evidence or defect location")}<textarea></textarea></label><output aria-live="polite"></output>{exports('grade')}</div>''')
actual=B.data('recordings')
experiments=actual['runs']
drills={}
for i,line in enumerate((root/'data/visual-drills.txt').read_text(encoding='utf8').splitlines(),1):
 n,r,s=line.split('|');drills.setdefault('PA'+n,[]).append(('VD%03d'%i,dict(id=r,en=s)))
assert len(drills)==9 and sum(map(len,drills.values()))==162
for lesson,row in experiments.items():
 for variant in ('weak','prompt'):
  a=row[variant]
  if lesson in mods:assert a['question']==mods[lesson][variant]['en']
  assert a['text_sha256']==hashlib.sha256(a['text'].encode()).hexdigest()
def trials(k,lab=False):
 row=experiments[k];meta=actual['metadata']
 title=L('Jawaban model dari arsip','Archived model replies')
 short=L('Buka dua jawaban asli. Cari satu bagian yang perlu diperiksa sebelum memakai hasilnya.','Open two original answers. Identify one detail to verify before using either.')
 cards='';references=''
 for version,letter in [('weak','A'),('prompt','B')]:
  x=row[version];slot='response-'+letter
  lang='id' if k=='PA11' and version=='prompt' else 'en'
  state=L('Terpotong pada 96 token','Cut off at 96 tokens') if x['finish']=='length' else L('Berhenti alami','Natural stop')
  name=L('Prompt awal','First prompt') if version=='weak' else L('Prompt revisi','Revised prompt')
  cards+=f'<article class="jp-trial"><h3>{letter} · {name}</h3><p lang="en">{esc(x["question"])}</p><div class="jp-response"><small>{L("Hasil model","Model output")} · {state}</small><pre id="{slot}" lang="{lang}" tabindex="0">{esc(x["text"])}</pre>'+copy_button(slot,L('Salin hasil ','Copy output ')+letter)+'</div></article>'
  repeat=L('Uji kedua identik','Second run identical') if x['repeat'] else L('Uji kedua berbeda','Second run differs')
  references+=f'<p>{letter} · {x["end"]} · {repeat}</p><code>{x["text_sha256"]}</code>'
 meta_text=box('Qwen2.5-0.5B-Instruct · Q4_K_M · node-llama-cpp '+meta['version']+' · CPU · '+L('suhu','temperature')+' 0 · seed 137 · 96 '+L('token maksimum','token maximum'))+box(L('Setiap prompt dijalankan dua kali dengan konteks baru. SHA-256 hasil pertama ditampilkan per jawaban. Dua ulangan tidak membuktikan konsistensi umum.','Each prompt ran twice in fresh contexts. Each digest identifies the first output. Two runs do not establish general consistency.'))+'<h4>'+L('Instruksi sistem','System instruction')+'</h4><p lang="en">'+esc(meta['system'])+'</p>'+references
 limit=box(L('Model hanya menerima teks bahasa Inggris. Jawaban dapat salah. Model tidak melihat media atau menjalankan aplikasi.','The model received only English text. Answers can be wrong. It could not see media or run the app.'))
 body=limit+'<div class="jp-replies">'+cards+'</div><div class="jp-diagnosis"><h3>'+L('Apa yang perlu diperbaiki?','What needs correction?')+'</h3>'+box(local(row['note']))+'</div>'+fold(L('Parameter dan bukti','Settings and evidence'),meta_text)
 return '<section class="jp-experiment" id="experiment"><h2>'+title+'</h2>'+box(short)+fold(L('Bandingkan hasil A dan B','Compare outputs A and B'),body,'data-pair="'+k+'"')+'</section>'
def extra_drills(k):
 if k not in drills:return ''
 line=''
 for key,v in drills[k]:
  line+=f'<li id="{key}"><span>{key}</span><p id="text-{key}">{esc(local(v))}</p>'+copy_button('text-'+key,L('Salin latihan ','Copy exercise ')+key)+'</li>'
 return '<section class="jp-drills" id="drills"><h2>'+L('Latihan arahan visual','Visual direction practice')+'</h2>'+box(L('Pilih satu tantangan. Tetapkan satu hal yang harus tetap sama dan tulis cara memeriksanya. Gunakan acuan buatan sendiri.','Choose one challenge. Specify one invariant and a way to test it. Use references you own.'))+fold(L('Pilih latihan','Choose an exercise')+' · '+str(len(drills[k])),'<ol>'+line+'</ol>','data-exercises')+'</section>'
def drill_links():
 return '<h2 class="jp-heading">'+L('Latihan arahan visual','Visual direction practice')+'</h2>'+box(L('162 tantangan mandiri. Pilih keterampilan untuk membuka latihan di modul terkait.','162 independent challenges. Pick a skill to open practice in its module.'))+'<div class="jp-directions">'+''.join(link(k,label(k)+' · '+str(len(drills[k])),'text-link','drills') for k in sorted(drills))+'</div>'

def module(k):
 d=mods[k];i=num(k);first=i in (1,11,16,22,30,36,39);prev='PA01' if first and i>1 else pnum(i-1)
 metadata=local(tracks[d['track']])+' · '+L('Perkiraan ','Estimate ')+str((12 if i<=10 else 20 if i<=29 else 25))+' min'
 chapter='lesson:%02d'%d['chapter'];body='<div class="jp-reader">'
 body+=actions(link(chapter,L('Bab ','Chapter ')+str(d['chapter']),'text-link'),link(prev,L('Prasyarat ','Prerequisite ')+prev,'text-link') if i>1 else L('Tanpa prasyarat','No prerequisites'),link('methods',label('methods'),'text-link',k))
 body+=clinic.begin(k,d)
 live={22:'IMG002',23:'IMG134',24:'IMG003',25:'IMG002',26:'IMG001',28:'IMG133'}.get(i)
 if live:body+=f'<a class="jp-photo" href="{url(live)}">{pic(live,"wide")}</a>'+go(live)
 if i in [30,34,37,38]:body+=movie()
 if d['project']:body+=gallery(d['project'][:2])
 body+='<div class="jp-work" id="worked"><small>'+L('Contoh jawaban kelas · disusun untuk latihan','Worked answer · authored for practice')+'</small><blockquote'+(' lang="id"' if k=='PA11' else '')+'>'+esc(local(d['sample']))+'</blockquote></div>'
 body+='<h2 id="weak">'+L('Titik awal','Starting point')+' · '+d['prompt_id']+'</h2>'+box(local(d['weak']))+edit(k,reading=d['prompt']['id'])+box(local(d['why']))
 if 22<=i<=35:
  sample=['D29','D39','D10','D21','D28','D42','D31','D01','V01','V08','V15','V21','V04','V07'][i-22]
  body+=actions(go('cinema' if i>=30 else 'experiments'),go(sample))
 body+=trials(k)+clinic.instrument(i)+clinic.check(k,d)+actions(link(d['workshop']['sample'],L('Buka contoh terkait','Open related example')+' · '+label(d['workshop']['sample']),'text-link'))
 body+='<h2>'+L('Latihan terpandu','Guided exercise')+'</h2>'+box(L('Tandai satu syarat yang hilang pada prompt awal. Tulis ulang lalu bandingkan dengan hasil di atas.','Identify a requirement missing in the first prompt. Rewrite and compare against the worked answer.'))+f'<label>{L("Revisi Anda","Your revision")}<textarea id="guided"></textarea></label>'
 body+=fold(L('Periksa jawaban','Check your answer'),box(local(d['prompt']))+box(local(d['why']))+box(L('Tahan hasil jika gagal pada syarat ini.','Hold if this requirement fails.'))+box(local(d['goal'])),'class-notes')
 body+='<h2>'+L('Coba pada masalah lain','Transfer task')+'</h2>'+box(local(d['transfer']))+f'<label>{L("Hasil dan alasan memilihnya","Result and rationale")}<textarea id="transfer"></textarea></label>'+actions(exports('exercise'),*map(go,d['lab']))+review(k)
 body+=clinic.check(k,d,True)+clinic.assess(k,d)+extra_drills(k)
 import portfolio
 body+=portfolio.first(k)
 import fieldwork
 body+=fieldwork.render(k,L)
 body+=fold(L('Sumber dan batas penggunaan','Sources and limits'),box(L("Materi ditulis ulang dari konsep pada arsip 13 Desember 2026. Contoh kelas bukan rekaman API. Hasil model dapat berubah. Simpan versi, parameter, biaya, bukti izin dan minimal dua pengulangan sebelum membuat klaim konsistensi.","Original lesson based on concepts in the 13 December 2026 snapshot. Worked answers are authored, not API transcripts. Model results vary. Record version, parameters, cost, rights and repeated trials before claiming consistency."))+''.join('<p><code>'+esc(p)+'</code></p>' for p in d['sources'])+''.join('<p>'+esc(sym)+' · '+loc+'</p>' for p,sym,loc,m,ll in priority if m==k))
 body+=actions(f'<button class="btn btn-ghost js-only" data-complete="{k}">{L("Tandai selesai","Mark complete")}</button>',btn(pnum(i+1),L('Lanjut · ','Next · ')+pnum(i+1),True) if i<40 else btn('LABP20',label('LABP20'),True))
 return page(k,local(d['goal']),body+'</div>','academy',['clinic'],k+' · '+metadata)
translations=['Teko tuang enamel burgundi tanpa merek bergagang mapel. Foto produk mendatar berlatar gading hangat. Tampak tiga perempat sejajar mata. Masukkan seluruh cerat, tutup dan pegangan dengan ruang di sekeliling. Pantulan kotak cahaya pada lengkung badan dan bayangan kontak tegas di alas gading mulus. Tanpa benda lain atau tulisan.','Teko tuang enamel burgundi tanpa merek bergagang mapel saat sarapan. Foto editorial mendatar dengan bingkai 3:2 berukuran 1536 × 1024 piksel. Letakkan teko utuh di sepertiga kanan meja kayu ek pucat di halaman Indonesia saat fajar. Satu cangkir gading kecil dan beberapa biji kopi. Sinar rendah menembus daun dan bayangan tenang di dinding pucat sebelah kiri untuk judul. Sisakan ruang kosong. Tanpa huruf atau orang.','Teko tuang enamel burgundi tanpa merek bergagang mapel. Foto produk mendatar jarak dekat dengan bingkai 3:2 berukuran 1536 × 1024 piksel. Makro sambungan gagang mapel berurat halus dengan penyangga enamel. Bingkai rapat pada paku kuningan. Cahaya memanjang menyerempet pori dan membuat pantulan sempit di enamel. Fokus dangkal. Tanpa huruf.']
base_edit='Sunting foto teko fiktif ini. Pertahankan bingkai 3:2, siluet, cerat, dua paku keling perak, kenop dan gagang kayu serta latar gading polos. '
translations.extend([base_edit+'Ubah hanya enamel burgundi termasuk cerat, dudukan dan tutup menjadi hijau kebiruan tua. Pertahankan bayangan dan pantulan. Tanpa tambahan.',base_edit+'Ganti cahaya lembut dari depan menjadi keras dari kiri atas. Buat bayangan panjang ke kanan dan pantulan sempit. Pertahankan bahan, warna dan desain. Tanpa benda baru.'])
notes=['Kedua versi sudah memuat seluruh teko. Pada B jarak di atas kenop bertambah, tetapi sudut masih mendekati profil. Jejak dua paku dan bentuk kenop berbeda. Nilai komposisi saja, bukan kesamaan barang.|Both versions fit the kettle. B adds space above the knob but remains close to a profile. Rivet placement and knob shape differ. Judge framing separately from identity.','Pada A, buah dan penyaring mengisi sisi kiri. B menyisakan dinding kosong. Uji kontras judul di area bayangan daun. Kedua foto berukuran 1536 × 1024. Keranjang roti di sisi kanan B menarik perhatian dari teko.|A fills the left side with fruit and a filter. B leaves an open wall. Check headline contrast across the leaf shadows. Both photos measure 1536 × 1024. The bread basket competes with the kettle on the right.','A menunjukkan sebagian ruangan. B memusatkan perhatian pada serat dan paku kuningan. Kedua foto berukuran 1536 × 1024. Jangan simpulkan jumlah paku keseluruhan dari bingkai sempit ini.|A shows the room. B isolates wood grain and a brass rivet. Both photos measure 1536 × 1024. The tight framing prevents a full rivet count.','Bandingkan tepi cerat, jumlah paku dan warna kayu. Badan serta tutup menjadi hijau kebiruan. Bentuk masih dekat dengan acuan, tetapi detail pantulan tidak identik pada tingkat piksel.|Check the spout edge, rivet count and wood colour. Body and lid turn teal. Geometry remains close to the input, though reflections are not pixel identical.','Sumber kiri atas tampak dari bayangan ke kanan. Pantulan melebar pada A dan menyempit pada B. Area gelap di dekat gagang mengurangi detail.|A rightward shadow suggests an upper-left key. The broad highlight in A narrows in B. Deep shadow near the handle costs detail.']
def imagepage(k):
 j=list(images).index(k);old=k+'-before' if j<3 else 'IMG001';x=shots[k];a=shots[old]
 body='<div class="jp-reader">'+inspect(k)+edit(k,reading=translations[j])
 body+=f'<h2>{L("Bandingkan","Compare")} · {("CMP0"+str(j+1)) if j<3 else L("Suntingan","Edit")}</h2><div class="jp-pair"><figure><figcaption>A · {L("Awal","Before") if j<3 else L("Acuan","Input")}</figcaption>{inspect(old)}</figure><figure><figcaption>B · {L("Revisi","Revision")}</figcaption>{inspect(k)}</figure></div>'
 body+=('<pre id="weak" lang="en">'+esc(record(old))+'</pre>'+copy_button('weak',L('Salin prompt awal','Copy initial prompt')) if j<3 else go(old))
 body+=box(bi(notes[j]))+box(L('Periksa batas bingkai, cacat bentuk, kejelasan bahan dan maksud. Tolak perubahan identitas jika dipakai sebagai foto barang yang sama.','Check framing, shape defects, material clarity and intent. Reject identity changes for a single product listing.'))+review(k)
 body+=fold(L('Bukti produksi','Production record'),box(L('Gambar AI fiktif. OpenAI ImageGen bawaan. Versi model, seed dan pengaturan internal tidak ditampilkan. Opsi latar transparan mati. Satu sampel per versi ditampilkan. IMG002 dan IMG003 dibuat ulang dengan rasio 3:2 agar sesuai dengan foto awal.','Fictional AI work. Built-in OpenAI ImageGen. Model version, seed and internal settings unavailable. Transparency off. One sample shown per version. IMG002 and IMG003 were regenerated at 3:2 to match the initial photos.'))+''.join(f'<p>{v["key"]} · {v["end"]} · {v["width"]} × {v["height"]} · PNG SHA-256 <code>{v["sha256"]}</code></p>' for v in (a,x))+go('about'))
 body+=paths(['PA26' if j<3 else 'PA28',['LABP14','LABP14','PA24','LABP16','LABP15'][j],'image','compare'])
 return page(k,local(x['alt']),body+'</div>','image',(),k+' · '+L('Hasil generatif','Generated result'))
def demo(n,v='b'):return f'<div data-demo="{n}" data-version="{v}"><noscript>{L("Aktifkan JavaScript untuk demo.","Enable JavaScript for this demo.")}</noscript></div>'
steps=['ChatGPT · ide|ChatGPT · idea','brainstorming.md|brainstorming.md','PRD.md|PRD.md','ZIP pengarahan + prompt|Brief ZIP + prompt','Agent Work|Agent Work','Umpan balik|Feedback','HASIL.ZIP|HASIL.ZIP','Audit GO/HOLD|GO/HOLD audit']
def project(k):
 x=projects[k];i=num(k);case='CMP'+str(40+i)
 body='<div class="jp-reader">'+demo(k)+actions(f'<a class="btn btn-primary" href="{ref("downloads/"+k+".zip")}" download>{L("Unduh sumber","Download source")} · ZIP</a>',go(x['module']))+edit(k,reading=x['prompt']['id'])
 if i<=10:
  body+=f'<h2 id="{case}">{case} · {label("compare")}</h2>'+box(local(x['weak']))+fold('A · '+L('Coba versi awal','Try first version'),demo(k,'a'))+box('A · '+local(x['problem']))+box('B · '+local(x['aim']))+box(L('Gunakan tindakan sama pada A dan B. Ukur terhadap syarat di atas. A adalah implementasi terbatas untuk latihan. B berjalan di bagian atas halaman. Kedua versi memakai perangkat uji dan data dasar yang sama.','Replay the same actions on A and B. Judge against the requirement above. A is a deliberately limited exercise build. B runs at the top. Both share a test harness and initial data.'))+review(k)
 body+=fold(L('Delapan langkah supervisi','Eight supervision steps'),'<ol>'+''.join('<li>'+bi(x)+'</li>' for x in steps)+'</ol>'+box(L('Buka berkas PRD.md dan jalankan python test.py dari paket ekstraksi dengan Playwright. Setujui hanya setelah hasil dapat diulang.','Read PRD.md and run python test.py from the extracted package with Playwright. Approve only after reproducing the result.'))+f'<p>SHA-256 <code>{x["sha256"]}</code></p>')+paths(['LABP11','LABP13','compare','web'])
 return page(k,local(x['aim']),body+'</div>','web',['demos'],k+' · '+L('Demo lokal','Local demo'))
def catalogue(k):
 body=''
 if k=='studio':return shell(label(k),L('Pilih jenis karya.','Choose your medium.'),feature()+tiles())
 if k=='compare':
  body=field.nav()+gallery(list(images)[:3])+gallery(list(projects)[:10])
  return page(k,L('Periksa 40 pasangan gambar, 37 pasangan video, dan sepuluh revisi kode. Baca batas setiap percobaan sebelum memberi nilai.','Inspect 40 image pairs, 37 video pairs and ten code revisions. Read the limits of each trial before scoring.'),body,'studio')
 if k in studios:
  if k in ('image','ads','video','edu'):body+=field.nav()
  if k=='web':body+=B.masterclass.intro(True)+gallery(projects)
  if k in ('image','ads'):body+=gallery(list(images) if k=='image' else ['IMG002','IMG001','IMG003'])
  if k in ('video','audio'):body+='<div class="jp-duo"><div>'+movie()+'</div><div><h2>'+label('PA34')+'</h2>'+box(local(mods['PA34']['sample']))+paths(['VC12','LABP18','LABP19'])+'</div></div>'
  if k in ('write','edu'):
   m='PA02' if k=='write' else 'PA08'
   body+='<div class="jp-work">'+go(m)+'<blockquote>'+esc(local(mods[m]['sample']))+'</blockquote>'+btn(m,L('Pelajari prompt','Study prompt'),True)+'</div>'+gallery(['VC18','VC10'] if k=='write' else ['VC02','VC03','VC04'])
  if k in ('image','video'):
   import portfolio
   body='<p class="pf-enter">'+link(k,L('Sunting prompt dari hasil nyata','Edit a prompt from real work')+' ↓','text-link','workbench')+'</p>'+body+portfolio.show(k)
  if k=='image':body+=drill_links()
  body+='<h2 class="jp-heading">Prompt Academy</h2>'+gallery([pnum(i) for i in programs[k]])+paths(['audio','collection','builder','compare'])
  return page(k,L('Buka contoh untuk melihat cara membuat dan menilainya.','Open a worked example to learn how to make and evaluate it.'),body,'studio',['portfolio'] if k in ('image','video') else ())
 if k=='prolabs':return page(k,L('Uji satu keputusan dengan data tetap. Hasil dihitung di perangkat Anda.','Test one decision with fixed data. Checks run on your device.'),gallery(labs)+paths(['practice','academy','builder','MC']),'practice')
 if k=='academy':
  body=B.masterclass.intro(True)+paths(['methods','prolabs','collection','compare'])+'<p id="resume" role="status"></p>'
  for tr in tracks:
   body+=f'<h2 class="jp-heading" id="{tr}">{local(tracks[tr])}</h2>'+gallery([m for m in mods if mods[m]['track']==tr])
  return page(k,L('Mulai dari dasar, praktikkan pada karya, lalu audit seperti supervisor. Tandai modul untuk melanjutkan di perangkat ini.','Start with the foundations, apply them to an artifact and audit as a supervisor. Mark modules to resume on this device.'),body)
 if k=='collection':
  def choose(name,title,values):return f'<label>{title}<select id="col-{name}">'+opts([('',L('Semua','All'))]+values)+'</select></label>'
  keys=[*mods,*projects,*images]
  body='<div class="jp-filter js-only"><label>'+L('Cari','Search')+'<input id="col-query" type="search"></label>'+choose('studio','Studio',[(x,label(x)) for x in studios])+choose('mode',L('Bentuk','Medium'),[('photo',L('Hasil gambar','Image output')),('demo',L('Demo aktif','Live demo')),('lesson',L('Modul','Lesson'))])+choose('level',L('Tahap','Level'),[('1',L('Dasar','Foundation')),('2',L('Praktik','Practice')),('3',L('Supervisi','Supervision'))])+choose('model','Model',[('openai','OpenAI ImageGen'),('general',L('Lintas model','Model independent'))])+f'<label><input id="col-saved" type="checkbox"> {L("Tersimpan","Bookmarks")}</label><button id="col-reset" class="btn btn-ghost">{L("Atur ulang","Reset")}</button></div><p role="status" id="col-total">{len(keys)}</p><div class="jp-list">'
  for n in keys:
   kind='photo' if n in images else 'demo' if n in projects else 'lesson'
   match=' '.join(x for x in programs if (n in mods and num(n) in programs[x]) or n in projects and (x=='web' or (x=='edu' and num(n) in [2,3,4]) or (x=='write' and num(n) in [10,18])) or n in images and x in ['ads','image'])
   level=1 if n in mods and num(n)<11 else 3 if n in mods and num(n)>=39 else 2
   body+=f'<div data-item="{n}" data-mode="{kind}" data-studio="{match}" data-level="{level}" data-model="{"openai" if kind=="photo" else "general"}" data-terms="{esc(record(n))} {mods[n]["prompt_id"] if n in mods else ""}"><small>{n}</small>{go(n)}{fav(n)}</div>'
  return page(k,L('Telusuri materi praktik atau buka pustaka asli untuk semua catatan sumber.','Explore practice material or visit the original library for all source records.'),field.nav()+paths(['library','methods'])+body+'</div>','studio')
def render(k):
 if k in field.keys:return field.render(k)
 if k in mods:return module(k)
 if k in images:return imagepage(k)
 if k in projects:return project(k)
 if k in labs:return labpage(k)
 if k=='methods':return atlas()
 return catalogue(k)
def labpage(k):
 i=num(k);m=labs[k][0];t=local(mods[m]['goal'])
 a={14:('IMG002-before','IMG002'),15:('IMG001','IMG134'),16:('IMG001','IMG133')}.get(i)
 body='<div class="jp-reader">'
 if a:body+='<div class="jp-pair">'+''.join(f'<figure><figcaption>{n}</figcaption>{inspect(n)}</figure>' for n in a)+'</div>'
 if 17<=i<=19:body+=movie()
 if i==19:
  c=capture[B.lang];body+='<p>'+L('Amplitudo puncak per 50 milidetik','Peak amplitude per 50 milliseconds')+f' · {c["peak_dbfs"]} dBFS</p><canvas id="wave" width="720" height="100" data-peaks="{esc(json.dumps(c["peaks_50ms"]))}" aria-label="{L("Dua pulsa pada 1 dan 3 detik","Two pulses at 1 and 3 seconds")}"></canvas>'
 if i==12:body+=f'<div id="view-demo">{demo("VC06")}</div>'
 if i==10:body+=box('A · '+local(mods['PA02']['weak']))+box('B · '+local(mods['PA02']['prompt']))+box(local(mods['PA02']['sample']))+fold(L('Bandingkan revisi yang dapat diuji','Compare a testable revision'),box(local(projects['VC08']['problem']))+box(local(projects['VC08']['aim']))+go('VC08'))
 body+=f'<div class="jp-lab" data-pro="{i}"><noscript>{L("Aktifkan JavaScript untuk memeriksa jawaban.","Enable JavaScript to check answers.")}</noscript></div>'+fold(L('Panduan penilaian','Scoring guide'),box(local(mods[m]['why']))+box(local(mods[m]['transfer'])))+review(k)+paths(labs[k]+['prolabs'])
 if i in (4,10):
  key='LABP04' if i==4 else 'PA02'
  body+='<div data-reveal-model><noscript>'+L('Baca setelah mencoba soal.','Read after attempting the exercise.')+'</noscript>'+trials(key,True)+'</div>'
 return page(k,t,body+'</div>','prolabs',['demos','professional'] if i==12 else ['professional'],k+' · '+L('Pemeriksaan lokal','Local check'))
def atlas():
 from reference import notes,skills,titles_id
 from decisions import decisions
 from checkpoints import checkpoints, challenge
 assert set(checkpoints()).issubset(mods)
 body='<div class="jp-reader">'+decisions(mods)
 for k,d in mods.items():
  items=[x for x in notes if x[0]==num(k)]
  body+=f'<section id="{k}" class="jp-note"><h2>{k} · {go(k)}</h2>'+box(local(d['why']))
  for _,name,tip in items:body+='<h3>'+esc(L(titles_id.get(name,name),name))+'</h3>'+box(bi(tip))
  body+=challenge(k,L)
  body+=fold(L('Lokasi dalam sumber','Source locations'),''.join('<p><code>'+esc(p)+'</code></p>' for p in d['sources'])+''.join('<p>'+esc(sym)+' · '+loc+'</p>' for p,sym,loc,m,ll in priority if m==k))+'</section>'
 body+='<h2 class="jp-heading">Agent Skills</h2>'+''.join(fold(name,box(bi(tip))+go(pnum(i))) for i,name,tip in skills)
 body+=box(L('Sumber ide berasal dari snapshot DAIR.AI, tutorial Anthropic, GenMedia Creative Studio, Agent Skills dan Nano Banana. Karya pihak ketiga tidak disalin ke galeri. Periksa hak penggunaan setiap bahan sebelum menerbitkan.','Ideas draw on the DAIR.AI snapshot, Anthropic tutorial, GenMedia Creative Studio, Agent Skills and Nano Banana. Third-party illustrations were excluded. Check each asset before publishing.'))
 return page('methods',L('Kapan memilih suatu teknik dan bagaimana menemukan kelemahannya.','When to choose a method and how to test its limitations.'),body+'</div>','academy',['decisions'])

import field
field.setup(register)
