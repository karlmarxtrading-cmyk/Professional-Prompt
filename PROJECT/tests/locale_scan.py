"""Inspect emitted HTML controls, labels, alternate text, metadata and cross-language markers."""
from validate import *
from lxml import html
z=E/'recovery';z.mkdir(exist_ok=True);routes=get(W/'data/routes.json')
words=dict(en=r'\b(saya|untuk|dengan|jika|lalu|adalah|agar|pilih|ketik|periksa|jumlah|halaman|tombol|tanda|langkah|contoh|dari|buka|sebutkan|kalimat|sesuai|kegiatan|laporan|pada|pindah|tampilkan|kolom|salin|sebelum|setelah|tidak|dan|latihan|coba|nilai|yang|bila|jawab|judul|simpan|petunjuk|teks|buat|setiap|gambar|untuk|saat|ulang|unduh|batas|sumber|tugas|boleh|terjadi|kembali|hilang|ini|kamu|murid|wajah|kelas|kunci|bagian|cara|tabel|anda|masuk|ruang|jangan|sebuah|dalam|berikut|perubahan|kesalahan|tanpa|apakah|hasil|sudah|pertama|berkas|terbuka|nomor|sekarang)\b',id=r'\b(the|these|their|which|enter|try|change|reset|why|personal|for|using|select|details|class|copy|from|repeat|with|save|search|click|download|show|answer|about|into|each|outcome|your|and|when|but|editors|translation|guided|compare|find|after|open|missing|was|then|will|there|this|before|example|next|what|with|previous|where|allow|check|provide|submitted|typography|scene|feedback|error|review|you|response|permission|course|device|missing|close|lesson|result|picture|diagram|page|under|read|original|theme|total|tutorial|practice|expected|change|conditions|image|description)\b')
rx={k:re.compile(v,re.I)for k,v in words.items()}
tags={'nav','button','label','summary','legend','option','h1','h2','h3','h4','figcaption','caption','th','a','output','footer','title','dt','time'}
space=lambda s:' '.join(s.split())
known=collections.defaultdict(list);snap=[];suspect=collections.defaultdict(list);common=collections.Counter()
def ui(node):
 return node.tag in tags or node.get('role')in ('alert','status','dialog','button','navigation')
def gather(doc,key,lang):
 d=collections.defaultdict(list)
 for node in doc.iter():
  if not isinstance(node.tag,str):continue
  if node.tag in ['script','style']:continue
  attrs={a:v for a,v in node.items() if a in ['alt','aria-label','aria-description','title','placeholder','aria-valuetext','label'] or (a=='content' and node.get('name')=='description')}
  if ui(node):attrs['caption']=node.text_content() if node.tag not in ['nav','footer','label','h2'] else ' '.join(node.xpath('./text()'))
  for a,value in attrs.items():
   val=space(value)
   if not val:continue
   tag=node.tag+'.'+a
   d[tag].append(val)
   known[(lang,tag,val)].append(key)
   if rx[lang].search(val):suspect[(lang,tag,val)].append(key)
  if node.tag in ['pre','code','textarea','script','style','option','svg','kbd'] or node.get('lang',lang)!=lang:continue
  for s in node.xpath('./text()'):
   v=space(s)
   if len(v)>6 and rx[lang].search(v):
    if any(a.tag in ['code','pre','textarea','script','style','kbd']or a.get('lang',lang)!=lang for a in node.iterancestors()):continue
    suspect[(lang,'body-'+node.tag,v)].append(key)
 return d
for k,paths in routes.items():
 scans={}
 for lang in ('id','en'):
  doc=html.fromstring((W/paths[lang]).read_text(encoding='utf8'));assert doc.get('lang')==lang
  scans[lang]=gather(doc,k,lang)
  snap.append(dict(key=k,locale=lang,path=paths[lang],sha=digest(W/paths[lang]),labels=sum(map(len,scans[lang].values()))))
 for tag,v in scans['id'].items():
  other=set(scans['en'][tag])
  for text in set(v)&other:
   if re.search('[A-Za-z]{3,}',text):common[tag,text]+=1
table(z/'locale-routes.csv',snap)
table(z/'locale-keys.csv',[dict(lang=k,role=a,value=b,uses=len(v),example=v[0])for (k,a,b),v in sorted(known.items())])
table(z/'locale-flags.csv',[dict(lang=k,role=a,value=b,uses=len(v),example=v[0])for (k,a,b),v in sorted(suspect.items())])
table(z/'locale-shared.csv',[dict(role=k,value=v,pairs=n)for (k,v),n in common.most_common()])
dump(z/'locale-stats.json',dict(website_sha256=treeID(tree(W)),when=now,pages=len(snap),keys=len(known),observations=sum(map(len,known.values())),shared=len(common),flagged=len(suspect)))
print('labels',len(known),'flags',len(suspect),'shared',len(common))
