#!/usr/bin/env python3
"""Build the bilingual static site from its frozen, local content and assets."""
from pathlib import Path
import argparse,collections,hashlib,html,json,math,os,posixpath,re,shutil
from course import LABS,WORKFLOW,STAGES,SUPPLEMENTS,pair
ROOT=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,default=ROOT.parent/'website');out=ap.parse_args().out
out.mkdir(parents=True,exist_ok=True);shutil.copytree(ROOT/'static',out,dirs_exist_ok=True)
def data(n):return json.loads((ROOT/'data'/(n+'.json')).read_text())
records=data('records');book=data('blocks');lessons=data('lessons');kinds=data('kinds');recipes=data('creative_direction');by_id={r['id']:r for r in records}
# Editorial fixes apply to displayed guidance only. Preserve original prompts and variable names.
metadata_en={
 'Kanon staging':'Checking a release against staging requirements',
 'Pola Novel Helper':'Planning a novel with the Novel Helper workflow',
 'Practice pattern (adapted/adapted)':'Adapted practice example',
}
for rec in records:
 for field in [rec['usage'],*(row['value'] for row in rec['source_metadata'])]:
  field['en']=metadata_en.get(field['en'],field['en'])
 for para in book.get('library:'+rec['id'],[]):
  if para['tag']=='p':
   for a,b in metadata_en.items():para['content']['en']=para['content']['en'].replace(a,b)
# Retain the HTML medium specified by the Indonesian source when copying its English translation.
en98=by_id['P098']['translations']
assert 'hasil HTML [FILE]' in en98['id'] and en98['en'].startswith('Improve readability in [FILE]')
en98['en']=en98['en'].replace('readability in','readability of the HTML output in',1)
# A historical portrait brief asks readers to infer sensitive attributes from a photograph.
# Preserve its source and both translations in src/data; expose the clearly identified class version to the browser.
for r in records:
 if 'public_adaptation' in r:
  r['source_sha256']=r['original']['sha256']
  r['original']={'language':'en','text':r['public_adaptation']['en']}
  r['translations']=r['public_adaptation'];r['title']=pair('Rancang karakter dengan pilihan pemilik foto|Design a character with the subject’s input')
def copyname(r):return L('Salin versi kelas','Copy class version') if 'public_adaptation' in r else L('Salin asli','Copy original')
def txtpath(r):return 'data/'+('adapted' if 'public_adaptation' in r else 'original')+'/'+r['id']+'.txt'
field_labels={a:{'id':b,'en':c} for a,b,c in [line.split('|') for line in (ROOT/'data/field-labels.txt').read_text(encoding='utf8').splitlines()]}
assert set(field_labels)=={x['token']for r in records for x in r['variables']}
if len(by_id)!=len(records):raise ValueError('duplicate stable ID')
def save(path,value):
 p=out/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(value,encoding='utf-8',newline='\n')
def jsdata(path,val):save(path,json.dumps(val,ensure_ascii=False,separators=(',',':')))
def esc(s):return html.escape(str(s),quote=True)
def textonly(s):return html.unescape(re.sub(r'<[^>]+>',' ',s)).strip()
def compact(s):return ' '.join(s.split())
def L(i,e):return i if lang=='id' else e
def local(o):return o[lang]
PAGES={'home':('index.html','en/index.html'),'learn':('belajar/index.html','en/learn/index.html'),'library':('prompt/index.html','en/prompts/index.html'),'practice':('praktik/index.html','en/practice/index.html'),'case':('studi-kasus/index.html','en/case-studies/index.html'),'glossary':('glosarium/index.html','en/glossary/index.html'),'about':('tentang/index.html','en/about/index.html'),'find':('cari/index.html','en/search/index.html'),'404':('404.html','en/404.html')}
def under(parent,name):return tuple(p.rsplit('/',1)[0]+'/'+name+'/index.html' for p in PAGES[parent])
for k in [*lessons,*SUPPLEMENTS]:
 PAGES['lesson:'+k]=under('library' if k=='library-guide' else 'learn',k)
for r in records:PAGES['rec:'+r['id']]=under('library',r['id'].lower())
for k in LABS:PAGES['lab:'+k]=under('practice','lab/'+k)
PAGES['builder']=under('practice','builder')
pagesize=24
for i in range(2,math.ceil(len(records)/pagesize)+1):PAGES['page:'+str(i)]=under('library','page/'+str(i))
def pth(k,la=None):return PAGES[k][int((la or lang)=='en')]
version={p.relative_to(ROOT/'static').as_posix():hashlib.sha256(p.read_bytes()).hexdigest()[:12] for folder in ('css','js') for p in (ROOT/'static'/folder).glob('*') if p.is_file()}
def versioned(path):return ref(path)+'?v='+version[path]
def ref(path):
 if curr=='404':return '/'+path
 return posixpath.relpath(path,posixpath.dirname(pth(curr)) or '.')
def url(k,frag='',la=None):return ref(pth(k,la))+('#'+frag if frag else '')
def link(k,label,cls='',frag=''):return f'<a class="{cls}" href="{esc(url(k,frag))}">{esc(label)}</a>'
def btn(k,label,pri=False):return link(k,label,'btn btn-primary' if pri else 'btn btn-ghost')
def image_el(name,alt,w,h,eager=False):
 return f'<img src="{ref("assets/media/"+name+".webp")}" alt="{esc(alt)}" width="{w}" height="{h}" loading="{"eager" if eager else "lazy"}" decoding="async"'+(' fetchpriority="high"' if eager else '')+'>'
def brand():return f'<a class="brand" href="{url("home")}" aria-label="{L("Jago Prompt — Beranda","Jago Prompt — Home")}"><img src="{ref("assets/brand/logo-jago-prompt-96.png")}" width="52" height="52" alt="Jago Prompt"></a>'
NAV={'home':pair('Beranda|Home'),'learn':pair('Belajar|Learn'),'library':pair('Pustaka prompt|Prompt library'),'practice':pair('Praktik|Practice'),'case':pair('Studi kasus|Case studies'),'glossary':pair('Kamus AI|AI glossary'),'about':pair('Tentang kelas|About the class'),'find':pair('Cari|Search')}
STATUS={'no_verified_media':pair('Belum ada contoh visual terverifikasi|No verified visual example'),'documented_output':pair('Keluaran terdokumentasi · gambar ditahan untuk tinjauan hak|Documented output · image withheld for rights review'),'input_reference_only':pair('Referensi masukan saja · gambar ditahan untuk tinjauan hak|Input reference only · image withheld for rights review')}
COLL={'practical':pair('Pustaka Mursofi|Mursofi collection'),'genmedia':pair('GenMedia|GenMedia'),'extension':pair('Pengembangan kelas|Class extension')}
LEVEL={'intro':pair('Pemula|Beginner'),'guided':pair('Praktik terpandu|Guided practice'),'advanced':pair('Lanjutan|Advanced')}
ALTS={k:pair(v) for k,v in {'composition':'Lengkungan keramik burgundi dan bola kuningan di atas balok batu terang.|A burgundy ceramic arch and a brass sphere on pale stone blocks.','light':'Susunan benda yang sama, dengan cahaya dari sisi kanan belakang.|The same still life lit from the rear right.','detail':'Bidikan dekat bola kuningan, tepi balok dan kaki lengkungan.|A close view of the brass sphere, block edge and foot of the arch.'}.items()}
def navgroup(key):
 if key in academy.groups:return academy.groups[key]
 if key.startswith('rec:') or key.startswith('page:') or key=='lesson:library-guide':return 'library'
 if key.startswith('lesson:'):return 'learn'
 if key.startswith('lab:') or key=='builder':return 'practice'
 return key
def shell(title,desc,body,scripts=()):
 parent=navgroup(curr);other='en' if lang=='id' else 'id';links=''
 for k in ['studio','academy','learn','library','practice']:
  attr=' aria-current="page" class="nav-link is-active"' if k==parent else ' class="nav-link"'
  links+=f'<li><a href="{url(k)}"{attr}>{local(NAV[k])}</a></li>'
 langlinks=''.join(f'<li><a href="{url(curr,la=l)}" lang="{l}" hreflang="{l}" data-locale="{l}" aria-label="{l.upper()} · {label}"'+(' aria-current="page"' if l==lang else '')+f'>{l.upper()}</a></li>' for l,label in [('id','Bahasa Indonesia'),('en','English')])
 foot=''.join('<li>'+link(k,local(NAV[k]))+'</li>' for k in ['studio','academy','learn','library','practice','prolabs','case','compare','glossary','about'])
 headtitle=esc(title)+' · Jago Prompt'
 a=ref('assets/');root=ref('index.html').rsplit('index.html',1)[0] or './'
 course_style=f'<link rel="stylesheet" href="{versioned("css/masterclass.css")}">' if curr.startswith(('MC','SX')) or curr in ('web','academy','home','learn','prolabs','find','library','practice') else ''
 if curr.startswith('SX'):course_style+=f'<link rel="stylesheet" href="{versioned("css/systems.css")}">'
 clinic_style=f'<link rel="stylesheet" href="{versioned("css/clinic.css")}">' if 'clinic' in scripts else ''
 # Atlas has native exercises, its own filter and no project demos or media editors.
 demo_style='' if curr=='methods' or curr.startswith('SX') else f"""<link rel="stylesheet" href="{versioned('css/demos.css')}">"""
 page_scripts=['app',*scripts]
 if curr!='methods' and not curr.startswith('SX'):page_scripts.append('academy')
 script_tags=''.join(f'<script defer src="{versioned("js/"+s+".js")}"></script>' for s in page_scripts)
 csp="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; media-src 'self'; frame-src 'none'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'"
 return f'''<!doctype html><html lang="{lang}" data-root="{root}" data-page="{esc(curr)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta http-equiv="Content-Security-Policy" content="{csp}"><meta name="robots" content="noindex, follow"><meta name="description" content="{esc(desc)}"><meta name="theme-color" content="#FBFAF6"><title>{headtitle}</title><link rel="alternate" hreflang="{other}" href="{url(curr,la=other)}"><link rel="icon" href="{ref('assets/brand/favicon-32.png')}"><link rel="preload" href="{ref('assets/fonts/plus-jakarta-sans-latin-800-normal.woff2')}" as="font" type="font/woff2" crossorigin><script src="{versioned('js/theme.js')}"></script><link rel="stylesheet" href="{versioned('css/styles.css')}"><link rel="stylesheet" href="{versioned('css/education.css')}"><link rel="stylesheet" href="{versioned('css/academy.css')}">{demo_style}{clinic_style}{course_style}{script_tags}</head><body><a class="skip-link" href="#main">{L('Lewati ke isi','Skip to content')}</a>
<header class="site-header"><div class="wrap header-inner">{brand()}<span class="wordmark">Jago Prompt</span><nav class="main-nav" id="site-menu" aria-label="{L('Navigasi utama','Main navigation')}"><ul class="nav-list">{links}<li class="nav-mobile-extra">{link('glossary',local(NAV['glossary']),'nav-link')}</li></ul></nav><div class="header-actions"><a class="icon-link" href="{url('find')}" aria-label="{L('Cari di seluruh situs','Search the site')}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="10" cy="10" r="6.5"/><path d="m15 15 6 6"/></svg></a><nav class="lang-switch" aria-label="{L('Pilih bahasa','Choose language')}"><ul>{langlinks}</ul></nav><label class="sr-only" for="theme">{L('Tema tampilan','Display theme')}</label><select id="theme" class="js-only"><option value="system">{L('Sistem','System')}</option><option value="light">{L('Terang','Light')}</option><option value="dark">{L('Gelap','Dark')}</option></select><button class="menu-toggle" aria-expanded="false" aria-controls="site-menu" aria-label="{L('Menu navigasi','Navigation menu')}"><span></span><span></span></button></div></div></header>
<main id="main" tabindex="-1">{body}</main><footer class="site-footer"><div class="wrap"><div class="footer-inner"><div class="footer-brand">{brand()}<p>{L('Les AI bersama Mursofi','AI classes with Mursofi')}</p></div><nav class="footer-nav" aria-label="{L('Jelajahi situs','Explore the site')}"><ul>{foot}</ul></nav></div><div class="footer-bottom"><span>Jago Prompt · Mursofi</span>{link('about',L('Privasi dan lisensi','Privacy and licences'),'','privacy')}</div></div></footer><div class="live-note" id="toast" role="status" aria-live="polite"></div></body></html>'''
def start(title,desc,section=None,eyebrow=None):
 crumbs=link('home',local(NAV['home']))+(f' <span aria-hidden="true">/</span> '+link(section,local(NAV[section])) if section else '')
 return f'<header class="subhero"><div class="wrap"><nav class="crumb" aria-label="{L("Jejak navigasi","Breadcrumb")}">{crumbs}</nav>'+ (f'<p class="eyebrow">{esc(eyebrow)}</p>' if eyebrow else '')+f'<h1>{esc(title)}</h1><p class="section-lead">{esc(desc)}</p></div></header>'
def section(body,cl='content'):return f'<section class="{cl}"><div class="wrap">{body}</div></section>'
def card(k,title,desc,label=''):
 return f'<article class="card">'+(f'<span class="overline">{esc(label)}</span>' if label else '')+f'<h3>{link(k,title)}</h3><p>{esc(desc)}</p></article>'
def copy_button(target,label):return f'<button type="button" class="btn btn-ghost btn-sm js-only" data-copy="{target}">{esc(label)}</button>'
def fav(i):return f'<button type="button" class="btn btn-ghost btn-sm js-only" data-fav="{i}" aria-pressed="false">{L("Simpan","Bookmark")}</button>'
def rec_card(r):
 i=r['id'];raw=r['original']['text']
 return f'<article class="card"><span class="category">{i} · {esc(local(kinds[r["kind"]]))}</span><h3>{link("rec:"+i,local(r["title"]))}</h3><p class="small">{esc(local(r["what_to_check"]))}</p><span class="source">{esc(local(STATUS[r["visual_status"]]))}</span><div class="actions"><button class="btn btn-ghost btn-sm js-only" type="button" data-cardcopy="{i}" data-raw="{esc(raw)}">{copyname(r)}</button>{fav(i)}</div></article>'
def home():
 t=L('Apa yang ingin Anda ciptakan?','What do you want to create?');t2='Professional Academy';desc=L('AI itu jenius, manusia itu ahli','AI is brilliant. Humans are the experts.')
 body=academy.feature()+academy.tiles()+'<div class="wrap">'+masterclass.intro()+'</div>'
 cs=card('lesson:01',L('Pahami mesinnya','Understand the machine'),L('Telusuri perjalanan masukan hingga menjadi keluaran.','Follow an input on its journey to an output.'),L('Belajar','Learn'))+card('lab:fuzzy',L('Uji satu perubahan','Test one change'),L('Geser suhu dan bandingkan dua derajat keanggotaan.','Adjust the temperature and compare two membership values.'),L('Praktik','Practice'))+card('lab:capstone',L('Bangun proyek kelas','Build a class project'),L('Dari brainstorming.md hingga keputusan GO atau HOLD.','From brainstorming.md to a GO or HOLD decision.'),L('Berkarya','Create'))
 body+=section(f'<div class="section-head"><p class="kicker">{L("Kelas AI","AI Masterclass")}</p><h2 class="section-title">{L("Mulai dari pertanyaan Anda.","Start with your question.")}</h2></div><div class="cards">{cs}</div>','section section-tint')
 body+=section(f'<div class="duo"><div><p class="kicker">{L("Studi visual","Visual study")}</p><h2 class="section-title">{L("Apa yang berubah ketika cahaya berpindah?","What changes when the light moves?")}</h2><p class="section-lead">{L("Identitas benda dan kamera tetap. Ikuti bayangan untuk membaca perubahan pada dua render studio.","The objects and camera stay in place. Follow the shadows to compare two studio renders.")}</p>{link("case",L("Buka studi kasus","Open the case study"),"text-link")}</div>{image_el("light",local(ALTS["light"]),650,780)}</div>','section stage')
 body+=section(f'<div class="section-head"><p class="kicker">{L("Pustaka prompt","Prompt library")}</p><h2 class="section-title">{L("Dari ide hingga audit.","From idea to audit.")}</h2></div><div class="entries">'+''.join(rec_card(by_id[r]) for r in ['P001','GM127','B01'])+'</div>'+link('library',L('Lihat semua prompt','Browse all prompts'),'text-link'),'section')
 return shell(t+' '+t2,desc,body)
def learn():
 title=L('Kelas lengkap AI','AI Learning Masterclass');desc=L('Tujuh tahap dari cara kerja komputer hingga proyek laboratorium matematika. Pilih bab atau ikuti rencana 16 pertemuan.','Seven stages from computing fundamentals to a mathematics laboratory project. Choose a chapter or follow the 16-session plan.')
 contents=f'<p class="status js-only" data-progress-total></p>'+btn('lesson:start',local(SUPPLEMENTS['start']),True)
 for i,st in enumerate(STAGES,1):
  rows=''
  for n,x in lessons.items():
   if x['stage']==i: rows+=f'<li class="lesson-link"><a href="{url("lesson:"+n)}"><span class="num">{n}</span><span>{esc(local(x["title"]))}</span><span data-done-for="{n}"></span></a></li>'
  contents+=f'<section class="block"><p class="eyebrow">{L("Tahap","Stage")} {i}</p><h2>{local(st)}</h2><ol class="lined">{rows}</ol></section>'
 contents+='<section class="block"><h2>'+L('Panduan dan lampiran','Guides and appendices')+'</h2><ul class="lined">'+''.join('<li class="line-item">'+link('lesson:'+n,local(v))+'</li>' for n,v in SUPPLEMENTS.items())+'</ul></section>'
 return shell(title,desc,start(title,desc)+section(contents))
# Correct the English rendering without editing the frozen book or any prompt.
english_corrections=data('english-corrections')
exercise_en={**data('exercise-en'),**data('classroom-en')}
def source_html(b,idx=''):
 s=b['content'][lang]
 if lang=='en':
  s=exercise_en.get(b['anchor'],s)
  for original,revised in english_corrections.get(b['anchor'],[]):
   assert original in s,(b['anchor'],original)
   s=s.replace(original,revised)
 # Resolve authored in-document links against the actual destination after splitting sources.
 for an in re.findall(r'href="#([^"]+)"',s):
  dest=anchors.get(an)
  if dest:s=s.replace('href="#'+an+'"','href="'+esc(url(dest,an))+'"')
 return s
def lesson(n):
 reg=n in lessons;key='library:library-guide' if n=='library-guide' else 'curriculum:'+n;blocks=book[key];x=lessons.get(n)
 title=local(x['title'] if reg else SUPPLEMENTS[n]);desc=local(x['objective']) if reg else L('Materi sumber, contoh, dan rujukan kelas dalam urutan aslinya.','Class materials, examples and references in their original sequence.')
 topic='library' if n=='library-guide' else 'learn'
 intro=start(title,desc,topic,(L('Tahap','Stage')+f' {x["stage"]} · '+L('Bab','Chapter')+f' {n}') if reg else L('Bahan kelas','Class material'))
 items=[];article=[];outline=[]
 for b in blocks:
  if reg and b['anchor']==x['anchor']:
   intro=intro.replace('<h1>','<h1 id="'+esc(b['anchor'])+'">');continue
  h=source_html(b)
  # Rebase the source outline under the page title. Preserve authored IDs and text.
  tag=b['tag']
  if tag in ('h1','h2','h3','h4','h5'):
   while outline and outline[-1]>=tag:outline.pop()
   outline.append(tag)
   level='h'+str(len(outline)+1)
   if level!=tag:
    old_size=' class="source-'+tag+'"' if tag in ('h3','h4') else ''
    h=h.replace('<'+tag+' ', '<'+level+old_size+' ',1).replace('</'+tag+'>','</'+level+'>')
  if b['tag'] in ('h2','h3','h4') and len(items)<55:items.append(f'<li><a href="#{esc(b["anchor"])}">{esc(compact(textonly(h)))}</a></li>')
  article.append(h)
  if n=='library-guide' and b['tag']=='h2':
   cat=compact(textonly(b['content']['id']))
   same=[r for r in records if r['category']['id']==cat]
   if same:article.append('<ul>'+''.join('<li>'+link('rec:'+r['id'],r['id']+' · '+local(r['title']))+'</li>' for r in same)+'</ul>')
 nav=f'<aside class="toc"><details><summary>{L("Isi halaman ini","On this page")}</summary><ul>{"".join(items)}</ul></details></aside>' if items else ''
 tools=''
 if reg:
  tools=f'<div class="lesson-tools"><p class="overline">{L("Pengembangan kelas","Class extension")}</p><h2>{L("Uji pemahaman","Check your understanding")}</h2><p>{esc(local(LABS[x["lab"]]["challenge"]))}</p><details><summary>{L("Lihat pembahasan","Read the explanation")}</summary><p>{esc(local(LABS[x["lab"]]["solution"]))}</p></details><div class="actions">{btn("lab:"+x["lab"],local(LABS[x["lab"]]["title"]))}{btn("rec:"+x["prompt"],x["prompt"]+" · "+L("Prompt terkait","Related prompt"))}<button class="btn btn-primary js-only" data-complete="{n}" aria-pressed="false">{L("Tandai selesai","Mark complete")}</button></div></div>'
 ordered=list(lessons) if reg else list(SUPPLEMENTS);ix=ordered.index(n)
 pager='<nav class="pager" aria-label="'+L('Urutan materi','Lesson sequence')+'">'+(btn('lesson:'+ordered[ix-1],L('← Sebelumnya','← Previous')) if ix else '')+(btn('lesson:'+ordered[ix+1],L('Selanjutnya →','Next →')) if ix+1<len(ordered) else btn(topic,local(NAV[topic])))+'</nav>'
 return shell(title,desc,intro+section(f'<div class="read-layout"><article class="reading">{"".join(article)}{tools}{pager}</article>{nav}</div>'))
def detail(r):
 i=r['id'];title=local(r['title']);o=r['original'];ol=o['language'];tl=('id' if ol=='en' else 'en') if ol in ('en','id') else lang;ll={'id':'Bahasa Indonesia','en':'English','hi':'हिन्दी · Hindi','ko':L('한국어 · Korea','한국어 · Korean')}
 blocks=''
 versions=[('original',ol,L('Versi kelas','Class version') if 'public_adaptation' in r else L('Prompt asli','Original prompt'),o['text']),('translation',tl,L('Terjemahan','Translation'),r['translations'][tl])]
 if ol not in ('id','en'):
  other='en' if tl=='id' else 'id';versions.append(('translation-other',other,L('Terjemahan lain','Additional translation'),r['translations'][other]))
 for code,loc,label,txt in versions:
  blocks+=f'<section class="block"><div class="title-pair"><h2>{label}</h2><span class="overline">{ll[loc]}</span></div><pre><code lang="{loc}" id="{code}">{esc(txt)}</code></pre>'+copy_button(code,copyname(r) if code=='original' else L('Salin terjemahan','Copy translation'))+'</section>'
 blocks+=f'<p><a class="jump" href="{ref(txtpath(r))}" download="{i}.txt">{(L("Unduh versi kelas","Download class version") if "public_adaptation" in r else L("Unduh teks asli","Download original text"))} (.txt)</a></p>'
 if 'public_adaptation' in r:
  blocks='<p class="notice">'+L('Adaptasi kelas. Contoh arsip meminta pembaca menebak etnis dari foto. Di sini pemilik foto memilih ciri karakternya sendiri. Teks sumber lengkap dan terjemahan arsip disertakan dalam data paket GM099.', 'Class adaptation. The archived example asks readers to infer ethnicity from a photograph. Here the person chooses the character’s traits. The package preserves the full source and its archival translation under GM099.')+' <code>SHA-256 '+r['source_sha256']+'</code></p>'+blocks
 fields=''.join(f'<label class="field jp-variable"><span>{esc(local(field_labels[v["token"]]))} <code dir="ltr">{esc(v["token"])}</code></span><input type="text" data-token="{esc(v["token"])}" required maxlength="6000" autocomplete="off"></label>' for v in r['variables'])
 choices=''.join('<option lang="'+loc+'" value="'+code+'"'+(' selected' if lang==loc else '')+'>'+esc(ll[loc])+'</option>' for code,loc,label,txt in versions)
 custom=f'<section class="block js-only" id="custom"><p class="eyebrow">{L("Meja kerja","Workbench")}</p><h2>{L("Sesuaikan prompt","Customize the prompt")}</h2><label class="field">{L("Versi awal","Starting version")}<select id="variant">{choices}</select></label><label class="field">{L("Teks yang dapat disunting","Editable text")}<textarea id="edit-base" rows="5"></textarea></label><div class="fieldgrid">{fields}</div><h3>{L("Pratinjau","Preview")}</h3><pre id="filled"></pre><p id="missing" class="status" role="status"></p><button class="btn btn-primary" data-copy="filled">{L("Salin hasil penyesuaian","Copy customized prompt")}</button></section>'
 meta=''.join(f'<p><b>{esc(local(m["label"]))}</b> · {esc(local(m["value"]))}</p>' for m in r['source_metadata'])
 src=''.join(f'<li><code>{esc(s["path"])}</code><br>{esc(s["locator"])}</li>' for s in r['sources'])
 media=''.join(f'<li>{esc(local(ROLES[m["role"]]))} · <code>{m["sha256"][:16]}…</code></li>' for m in r['media'])
 desc=local(r['category'])+' · '+local(LEVEL[r['difficulty']])
 side=f'<aside class="panel"><p class="overline">{i} · {local(COLL[r["collection"]])}</p><h2>{L("Cara menggunakan","How to use it")}</h2><p class="gap">{esc(local(r["usage"]))}</p><h3>{L("Yang perlu diperiksa","What to check")}</h3><p class="gap">{esc(local(r["what_to_check"]))}</p>{fav(i)}<hr><h3>{L("Bukti visual","Visual evidence")}</h3><p class="small">{esc(local(STATUS[r["visual_status"]]))}</p><ul>{media}</ul><details><summary>{L("Jejak sumber","Source trace")}</summary><ul>{src}</ul>{meta}</details></aside>'
 related=next((k for k,x in lessons.items() if x['prompt']==i),('17' if r['collection']!='practical' else '19'))
 if 'library:'+i in book:
  notes=[]
  for u in book['library:'+i]:
   if u['tag']=='pre':
    blocks='<span id="'+esc(u['anchor'])+'"></span>'+blocks
   elif u['tag']=='h3' and lang=='en':
    notes.append('<h3 id="'+esc(u['anchor'])+'">'+esc(i+' — '+r['title']['en'])+'</h3>')
   else:notes.append(u['content'][lang])
  blocks+='<details class="box"><summary>'+L('Catatan lengkap dari edisi sumber','Full notes from the source edition')+'</summary>'+''.join(notes)+'</details>'
 tips={
 'image_generation':pair('Sebut subjek, posisi, cahaya, dan tulisan yang wajib muncul. Hindari menyebut warna tanpa menjelaskan benda yang dimaksud.|Specify the subject, position, light and required lettering. Attach each color to a particular object.'),
 'image_editing':pair('Nyatakan bagian yang berubah dan ciri yang harus tetap. Bandingkan keduanya dengan gambar masukan sebelum menilai hasilnya.|Name one change and the features to preserve. Compare both against the input image before judging the edit.'),
 'text_to_video':pair('Pisahkan aksi tokoh dari gerak kamera. Uji apakah semua aksi muat dalam durasi yang diminta.|Separate subject action from camera movement. Check whether the actions fit the requested duration.'),
 'image_to_video':pair('Periksa gambar awal, lalu sebutkan gerak yang boleh terjadi. Gambar awal hanya membuktikan masukan yang dipakai.|Inspect the starting frame and specify the allowed movement. That frame documents the input to the process.'),
 'text_template':pair('Sertakan teks yang akan diolah. Cocokkan ringkasan atau gagasan dengan materi itu sebelum digunakan.|Supply the text to process. Check the summary or ideas against it before use.'),
 'retro_workflow':pair('Isi setiap variabel dan bawa ciri tokoh dari satu tahap ke tahap berikutnya. Periksa jumlah adegan serta format keluaran.|Fill each variable and carry the character features from one stage to the next. Check the scene count and output format.'),
 'brand_case_study':pair('Catat warna, logo, dan teks yang dikunci brief. Periksa izin merek sebelum menggunakan hasil di luar kelas.|Record the required colors, logo and wording. Check brand permission before using the work outside class.')}
 tip=tips.get(r['kind'],pair('Gunakan bahan nyata yang sesuai dengan tugas. Setelah menyalin prompt, pilih satu permintaan yang dapat diperiksa dan bandingkan hasilnya dengan kriteria di samping.|Use source material that fits the task. After copying the prompt, choose one verifiable requirement and compare the result with the review criteria.'))
 foot='<details class="box"><summary>'+L('Teknik dan kesalahan umum','Technique and common mistakes')+'</summary><p>'+esc(local(tip))+'</p></details>'+link('lesson:'+related,L('Bacaan terkait','Related reading')+' · '+local(lessons[related]['title']),'text-link')
 return shell(i+' · '+title,desc,start(title,desc,'library',i+' · '+local(kinds[r['kind']]))+section(f'<div class="read-layout"><div class="reading">{blocks}{custom}{foot}</div>{side}</div>'))
ROLES={k:pair(v) for k,v in {'documented_output_screenshot':'Tangkapan layar keluaran|Documented output screenshot','documented_generated_output':'Keluaran generasi dalam notebook|Generated output in a notebook','input_reference':'Gambar masukan|Input reference'}.items()}
def opts(vals):return ''.join(f'<option value="{esc(k)}">{esc(v)}</option>' for k,v in vals)
def libpage(page=1):
 title=local(NAV['library']);desc=L(f'{len(records)} prompt untuk dipelajari, disalin, dan disesuaikan. Telusuri koleksi Mursofi, teknik GenMedia, dan latihan kelas.',f'{len(records)} prompts to study, copy and adapt. Browse the Mursofi collection, GenMedia techniques and class exercises.')
 filters=''
 for k,l,values in [('cat',L('Kategori','Category'),[(v,local(cat)) for v,cat in categories.items()]),('kind',L('Jenis','Type'),[(k,local(v)) for k,v in kinds.items()]),('level',L('Tingkat','Level'),[(k,local(v)) for k,v in LEVEL.items()]),('collection',L('Koleksi','Collection'),[(k,local(v)) for k,v in COLL.items()]),('media',L('Bukti visual','Visual evidence'),[(k,local(v)) for k,v in STATUS.items()]),('sort',L('Urutan','Sort'),[('title',L('Judul A–Z','Title A–Z')),('collection',L('Urutan koleksi','Collection order'))])]:
  filters+=f'<label class="field">{l}<select id="filter-{k}" data-filter="{k}"><option value="">{L("Semua","All") if k!="sort" else L("Relevansi","Relevance")}</option>{opts(values)}</select></label>'
 form=f'<div class="filters js-only"><label class="field search-box">{L("Cari prompt, kata kunci, atau ID","Search prompts, keywords or IDs")}<input id="query" type="search" maxlength="300" placeholder="{L("Misalnya: fuzzy, kamera, P001","Try fuzzy, camera or P001")}"></label><details class="filter-panel"><summary>{L("Filter dan urutan","Filters and sorting")}</summary><div class="filter-grid">{filters}</div><label class="checkline"><input type="checkbox" data-filter="saved">{L("Hanya bookmark","Bookmarked only")}</label></details><div><button class="btn btn-ghost btn-sm" id="reset-filter">{L("Atur ulang","Reset filters")}</button></div></div>'
 def pagekey(n):return 'library' if n==1 else 'page:'+str(n)
 last=math.ceil(len(records)/pagesize)
 pager=f'<nav class="pager" id="pagination" aria-label="{L("Halaman hasil","Result pages")}">'+(btn(pagekey(page-1),L('← Sebelumnya','← Previous')) if page>1 else '')+f'<span>{page} / {last}</span>'+(btn(pagekey(page+1),L('Selanjutnya →','Next →')) if page<last else '')+'</nav>'
 fallback=''.join(rec_card(r) for r in records[(page-1)*pagesize:page*pagesize])
 body=form+f'<h2 class="sr-only">{L("Daftar prompt","Prompt list")}</h2><p class="status" id="results-count" role="status" aria-live="polite">{len(records)} {L("prompt","prompts")}</p><div class="entries" id="results" data-initial="{page}">{fallback}</div>{pager}'+link('lesson:library-guide',local(SUPPLEMENTS['library-guide']),'text-link')
 return shell(title,desc,start(title,desc)+section(academy.paths(['collection','methods','MC','SX'])+body),['search'])
def practice():
 title=L('Studio praktik','Practice studio');desc=L('Tulis brief, uji satu konsep dan bandingkan hasilnya dengan prediksi Anda. Semua eksperimen berjalan di perangkat ini.','Write a brief, test one concept and compare the result with your prediction. All experiments run on this device.')
 cs=''.join(card('lab:'+k,local(v['title']),local(v['aim'])) for k,v in LABS.items())
 body=f'<div class="section-head"><p class="eyebrow">Prompt Builder</p><h2>{L("Susun instruksi yang bisa diperiksa.","Write instructions you can check.")}</h2><p class="section-lead">{L("Pilih jenis karya dan isi bidangnya. Pratinjau menampilkan susunan kata Anda sendiri.","Choose a project type and fill its fields. The preview assembles your own words.")}</p>{btn("builder",L("Buka Prompt Builder","Open Prompt Builder"),True)}</div><div class="block"><h2>{L("Laboratorium AI","AI laboratory")}</h2><div class="cards gap">{cs}</div></div>'
 return shell(title,desc,start(title,desc)+section(academy.paths(["prolabs","academy","collection"])+body))
def field(f):
 k,typ,label,*args=f;lab=esc(local(label))
 if typ=='number':
  value,lo,hi,step=args
  if k in ('temp','mutation','p','explore'):return f'<label class="field">{lab} <output for="f-{k}">{value}</output><input type="range" id="f-{k}" data-input="{k}" value="{value}" min="{lo}" max="{hi}" step="{step}"></label>'
  control=f'<input id="f-{k}" data-input="{k}" type="number" required value="{value}" min="{lo}" max="{hi}" step="{step}">'
 elif typ=='select':control=f'<select id="f-{k}" data-input="{k}">'+opts([(v,local(l)) for v,l in args[0]])+'</select>'
 else:control=f'<textarea data-input="{k}" maxlength="3000">{esc(local(args[0]))}</textarea>'
 return f'<label class="field">{lab}{control}</label>'
def labpage(k):
 x=LABS[k];title=local(x['title']);desc=local(x['aim']);exercise=f'<details class="box"><summary>{esc(local(x["challenge"]))}</summary><p>{esc(local(x["solution"]))}</p></details>'
 if k=='capstone':
  steps=''.join(f'<li><label class="checkline"><input type="checkbox" data-step="{i}" class="js-only"><b>{i:02} · {esc(local(t))}</b></label><p>{esc(local(d))}</p></li>' for i,(t,d) in enumerate(WORKFLOW,1))
  body=f'<p>{esc(local(x["mechanism"]))}</p><ol class="steps">{steps}</ol><div class="actions"><a class="btn btn-ghost" download="brainstorming.md" href="{ref("templates/brainstorming-"+lang+".md")}">brainstorming.md ↓</a><a class="btn btn-ghost" download="PRD.md" href="{ref("templates/prd-"+lang+".md")}">PRD.md ↓</a></div><div class="block"><h2>{L("Jurnal proyek","Project journal")}</h2><label class="field js-only">{L("Judul proyek","Project title")}<input id="project-title" maxlength="120"></label><label class="field js-only">{L("Bukti atau catatan audit","Evidence or audit notes")}<textarea id="project-note" maxlength="12000"></textarea></label><pre id="cap-report" class="js-only"></pre><div class="actions">{copy_button("cap-report",L("Salin jurnal","Copy journal"))}<button class="btn btn-primary js-only" id="export-md">{L("Unduh jurnal .md","Download journal .md")}</button></div></div>'
  example=L('Seorang guru ingin siswa kelas VII memahami kapan dua pecahan bernilai sama. Ia memilih contoh 1/2 dan 2/4, meminta gambar dua batang sama panjang, dan menetapkan uji terima: kedua daerah berwarna sama panjang. Pada revisi pertama, siswa menemukan panjang batang berbeda. Catat temuan, samakan panjang batang, lalu uji kembali dengan 2/3 dan 4/6.', 'A teacher wants seventh graders to recognize equivalent fractions. She selects 1/2 and 2/4 and requests two bars of equal length. Her acceptance test requires the shaded lengths to match. In the first review, a student notices the bars have different lengths. Record the finding, fix the bars, then repeat the test with 2/3 and 4/6.')
  body+='<section class="block"><h2>'+L('Contoh proyek kelas','Worked classroom project')+'</h2><p>'+example+'</p><div class="actions">'+btn('lesson:25',L('Baca Bab 25','Read Chapter 25'))+btn('rec:B01','B01 · '+L('Prompt proyek','Project prompt'))+'</div></section>'
 else:
  f=''.join(field(v) for v in x['fields']);stepped=k in ['search','genetic','rl'];go=L('Satu langkah','Step once') if stepped else L('Hitung ulang','Recalculate')
  body=f'<h2>{L("Cara kerja","How it works")}</h2><p>{esc(local(x["mechanism"]))}</p><div id="lab" class="lab-controls js-only" data-lab="{k}"><div class="fieldgrid">{f}</div><div class="actions"><button class="btn btn-primary" id="run">{go}</button><button class="btn btn-ghost" id="restart">{L("Mulai ulang","Reset")}</button></div><pre class="output" id="lab-output" role="status"></pre></div>'
 nos=L('Dengan JavaScript mati, Anda dapat membaca mekanisme dan pembahasan di bawah.','With JavaScript off, you can still read the mechanism and worked answer below.')
 return shell(title,desc,start(title,desc,'practice',L('Laboratorium AI · Pengembangan kelas','AI laboratory · Class extension'))+section(f'<div class="reading"><noscript><p class="notice">{nos}</p></noscript>{body}<section class="block"><h2>{L("Latihan dan pembahasan","Exercise and explanation")}</h2>{exercise}</section>{link("practice",L("Kembali ke studio","Return to the studio"),"text-link")}</div>'),['lab-core','labs'])
COMPOSERS={
 'text':('Teks|Text',['Peran|Role','Tugas|Task','Konteks|Context','Bahan masukan|Source material','Batasan|Constraints','Format keluaran|Output format','Cara memeriksa|Verification']),
 'image':('Gambar|Image',['Subjek|Subject','Aksi|Action','Latar|Setting','Komposisi|Composition','Gaya|Style','Cahaya|Lighting','Elemen tetap|Elements to keep']),
 'video':('Video|Video',['Ukuran bidikan|Shot size','Aksi|Action','Kamera|Camera','Durasi|Duration','Kontinuitas|Continuity','Rencana suara|Sound plan']),
 'audit':('Audit|Audit',['Acuan|Baseline','Cakupan|Scope','Bukti|Evidence','Kriteria terima|Acceptance criteria','Bentuk laporan|Report format']),
 'workflow':('Proyek delapan langkah|Eight-step project',[a['id']+'|'+a['en'] for a,b in WORKFLOW])}
COMPOSERS['text'][1].extend(['Nada|Tone','Contoh|Example'])
COMPOSERS['image'][1].extend(['Bahan|Material','Fungsi acuan|Reference role','Boleh diubah|Permitted edits','Teks atau tanpa teks|Type or no type'])
COMPOSERS['video'][1].extend(['Rasio layar|Aspect ratio','Dialog dan takarir|Dialogue and captions'])
COMPOSERS['coding']=('Kode|Code',['Tujuan dan pengguna|Goals and users','Alur utama|Happy path','Di luar cakupan|Non-goals','Arsitektur dan folder|Architecture and paths','Antarmuka dan data|Interfaces and data','Tes terima|Acceptance tests','Pemulihan|Rollback','Penyerahan|Handoff'])
COMPOSERS['agent']=('Agen|Agent',['Tugas|Task','Izin dan larangan|Permissions and boundaries','Alat|Tools','Berkas hasil|Artifacts','Verifikasi|Verification'])
def builder():
 title='Prompt Builder';desc=L('Pilih struktur, isi setiap bidang, lalu salin brief lengkap.','Choose a structure, fill each field and copy the completed brief.')
 forms=''
 for k,(name,fields) in COMPOSERS.items():
  f=''.join(f'<label class="field">{esc(local(pair(s)))}<textarea rows="2" maxlength="6000" data-builder-field="{esc(local(pair(s)))}"></textarea></label>' for s in fields)
  forms+=f'<section data-composer="{k}" class="builder-part"><h2>{esc(local(pair(name)))}</h2><div class="fieldgrid">{f}</div></section>'
 body=f'<div class="reading"><label class="field js-only">{L("Jenis brief","Brief type")}<select id="composer-mode">{opts([(k,local(pair(n))) for k,(n,f) in COMPOSERS.items()])}</select></label>{forms}<div class="block js-only"><h2>{L("Pratinjau","Preview")}</h2><pre id="builder-result" hidden></pre><label>{L("Sunting hasil setelah mengisi bidang","Edit the result after filling the fields")}<textarea id="builder-preview" rows="8"></textarea></label><p>{L("Mengubah bidang akan menyusun ulang pratinjau. Periksa hak bahan dan batas model. Gunakan instruksi negatif hanya jika didukung.","Changing a field rebuilds the preview. Check rights and model limits. Use negatives only where supported.")}</p><div class="actions">{''.join('<button class="btn btn-ghost" type="button" data-format="'+e+'">'+e.upper()+' ↓</button>' for e in ['txt','md','json'])}</div><p role="status" id="builder-state"></p>{copy_button("builder-result",L("Salin prompt lengkap","Copy completed prompt"))}</div><details class="box"><summary>{L("Contoh memperjelas tugas","A worked revision")}</summary><p>{L("Awal: “Buat soal.” Revisi: “Tulis dua soal penjumlahan pecahan untuk kelas VII. Tampilkan penyebut bersama dan periksa hasil dengan substitusi.” Tingkat kelas, jumlah soal, dan bukti jawaban kini dapat diperiksa.","Before: “Write some questions.” Revision: “Write two fraction-addition problems for seventh graders. Show the common denominator and check each answer by substitution.” Grade level, quantity and evidence are now explicit.")}</p></details></div>'
 return shell(title,desc,start(title,desc,'practice')+section(body),['labs'])
def cases():
 title=local(NAV['case']);desc=L('Lihat bagaimana arah cahaya, jarak kamera, dan keputusan penyuntingan mengubah cara sebuah objek terbaca.','See how lighting direction, camera distance and editing choices change the way a subject reads.')
 captions=[pair('Komposisi awal · cahaya kiri depan|Baseline composition · front-left light'),pair('Kamera tetap · cahaya kanan belakang|Camera locked · rear-right light'),pair('Studi detail · bingkai lebih rapat|Detail study · tighter framing')]
 figs=''
 for name,cap in zip(ALTS,captions):
  pic=image_el(name,local(ALTS[name]),650 if name!='detail' else 600,780 if name!='detail' else 500)
  figs+=f'<figure><a class="visual-button" data-lightbox href="{ref("assets/media/"+name+".webp")}">{pic}</a><figcaption>{esc(local(cap))}</figcaption></figure>'
 body=f'<p class="eyebrow">{L("Ilustrasi baru · studi studio 3D","New illustration · 3D studio study")}</p><h2>{L("Satu susunan benda, tiga pembacaan.","One arrangement, three readings.")}</h2><div class="figgrid gap">{figs}</div><div class="duo block"><div><h3>{L("Keputusan yang diuji","The decision under test")}</h3><p>{L("Pada dua bingkai pertama, posisi kamera, geometri dan bahan sama. Pindahkan lampu utama dan perhatikan arah bayangan di kaki lengkungan. Pada bingkai ketiga, kamera mendekat agar pantulan pada kuningan lebih mudah dibaca.","In the first two frames the camera, geometry and materials are fixed. Move the key light and follow the shadow under the arch. In the third frame the closer camera makes the brass reflection easier to read.")}</p></div><div class="notice">{L("Ketiga gambar dirender khusus untuk kelas dari satu adegan Blender. Resep cahaya dan posisi kamera tersedia di source code. Ilustrasi ini berdiri sendiri sebagai percobaan kelas.","All three images were rendered for the class from one Blender scene. Lighting and camera positions are recorded in the source code. The illustrations document this classroom experiment.")}</div></div>'
 body+=f'<dialog id="lightbox" aria-label="{L("Tampilan gambar","Image viewer")}"><button id="close-lightbox" class="btn btn-ghost">{L("Tutup","Close")}</button><figure><img id="lightbox-img" alt=""><figcaption id="lightbox-caption"></figcaption></figure></dialog>'
 gen=f'<h2>{L("Membaca bukti GenMedia","Reading GenMedia evidence")}</h2><div class="cards gap">'+card('rec:GM127','Cymber Coffee',L('Notebook menyimpan prompt final dan gambar keluaran pada dua lokasi berbeda. Izin merek dan gambar memerlukan peninjauan.','The notebook stores the final prompt and output image at separate locations. Brand and image permissions require review.'),L('Keluaran terdokumentasi','Documented output'))+card('rec:GM124',L('Gambar pembuka untuk video','A video’s starting frame'),L('Gambar referensi mendahului instruksi gerak. Arsip ini tidak menyertakan bukti video akhir pada entri tersebut.','The reference image precedes the motion instruction. This entry has no verified final video.'),L('Masukan saja','Input only'))+card('rec:GM128',L('Mengarahkan potret','Directing a portrait'),L('Ciri subjek dan pakaian menjadi instruksi tertulis. Detail prompt tetap dapat disalin tanpa gambar.','Subject and wardrobe cues form a written direction. You can copy the prompt independently of an image.'),L('Contoh teks','Text example'))+'</div>'
 label={'subject':pair('Subjek|Subject'),'action':pair('Aksi|Action'),'context':pair('Latar|Setting'),'composition':pair('Komposisi|Composition'),'camera':pair('Kamera|Camera'),'lighting':pair('Cahaya|Lighting'),'finish':pair('Tampilan akhir|Finish'),'motion':pair('Gerak|Motion'),'keep':pair('Pertahankan|Keep'),'brief':pair('Brief|Brief')}
 byproduct={x['id']:x for x in recipes['products']};byobj={x['id']:x for x in recipes['objectives']};directions=''
 for i,r in enumerate(recipes['recipes']):
  name=local(byproduct[r['product_id']]['label'])+' · '+local(byobj[r['objective_id']]['label'])
  directions+=f'<details class="box"><summary>{esc(name)}</summary><p>{esc(local(byproduct[r["product_id"]]["identity"]))}</p><dl>'+''.join(f'<dt>{local(l)}</dt><dd>{esc(local(r[k]))}</dd>' for k,l in label.items())+'</dl></details>'
 board=''.join(f'<li class="line-item"><b>{r["scene"]} · {esc(local(r["title"]))} · {r["duration_s"]} s</b><p>'+' '.join(esc(local(r[k])) for k in ['purpose','still','motion','keep'])+'</p></li>' for r in recipes['storyboard'])
 legacy=data('jago-reading')[lang] if (ROOT/'data/jago-reading.json').exists() else []
 def archive_line(t):
  if lang=='en' and t.startswith(('Bibir kering','Anak ogah','Telat sekolah','Makeup udah')):
   return '<p><strong>Original Indonesian transcript</strong><br><span lang="id">'+esc(t)+'</span></p>'
  return '<p>'+esc(re.sub(r'^(0[1-9])(?=[A-Za-z])',r'\1 · ',t))+'</p>'
 readings=''.join('<details class="box"><summary>'+esc(item['title'])+'</summary>'+''.join(archive_line(t) for t in item['texts'])+'</details>' for item in legacy)
 creative=f'<div class="reading"><p class="eyebrow">{L("Arsip Jago Prompt","Jago Prompt archive")}</p><h2>{L("Arahan kreatif untuk dua kategori produk","Creative direction for two product categories")}</h2><p>{L("Enam brief berikut berasal dari rilis acuan Jago Prompt. Foto produk serta video afiliasi disimpan di luar situs sampai izin aset, penggunaan merek, dan klaim diperiksa.","These six briefs come from the Jago Prompt reference release. The product photographs and affiliate videos are withheld pending review of asset permissions, trademarks and claims.")}</p>{directions}<h2>{L("Papan cerita","Storyboard")}</h2><ol>{board}</ol>{readings}</div>'
 return shell(title,desc,start(title,desc)+section(academy.paths(["compare","image"])+body)+section(gen,'section section-tint')+section(creative))
def glossary():
 title=local(NAV['glossary']);desc=L('Temukan definisi dari buku murid dan perpustakaan prompt, lalu buka bagian sumbernya.','Look up definitions from the student book and prompt collection, then open the source passage.')
 entries=data('glossary');contents=''
 for g in entries:
  term=local(g['term']);meaning=local(g['meaning'])
  contents+=f'<div class="line-item" data-term="{esc(term)}"><dt><strong>{esc(term)}</strong></dt><dd>{esc(meaning)}<br>{link("lesson:"+g["lesson"],L("Buka sumber","Open source"),"simplelink",g["anchor"])}</dd></div>'
 form=f'<label class="field js-only search-box">{L("Cari istilah","Find a term")}<input id="gloss-search" type="search"></label><p class="status" id="gloss-count" role="status"></p>'
 return shell(title,desc,start(title,desc)+section(f'<div class="reading">{form}<dl>{contents}</dl></div>'))
def about():
 title=L('Tentang kelas','About the class');desc=L('“AI itu jenius, manusia itu ahli.” Dalam kelas Mursofi, manusialah yang memilih tujuan, memeriksa pekerjaan, dan mengambil keputusan rilis.','“AI is a genius; humans are the experts.” In Mursofi’s class, people choose the goal, check the work and decide when to release it.')
 body=f'<div class="reading"><h2 id="privacy">{L("Data pada perangkat ini","Data on this device")}</h2><p>{L("Bookmark, bab selesai, langkah proyek, bukti latihan masterclass, catatan dan tenggat demo VC04 serta pilihan tema dapat disimpan di browser ini. Isian prompt dan jurnal berada di halaman. Jika penyimpanan aktif, tombol bahasa meneruskan isian sekali di tab yang sama, lalu menghapus salinan sementara. Unduh jurnal untuk menyimpannya. Pengaturan berlaku pada browser dan alamat situs yang sedang dibuka.","Bookmarks, completed chapters, project steps, masterclass exercise evidence, notes and deadlines in demo VC04 and theme preferences can be saved in this browser. Prompt and journal fields live on the page. When saving is enabled, the language switch transfers your entries once within the same tab, then clears its temporary copy. Download the journal to keep it. Settings apply to this browser at this site address.")}</p><div class="js-only"><label class="checkline"><input id="use-store" type="checkbox">{L("Simpan preferensi pada perangkat","Save preferences on this device")}</label><button id="clear-store" class="btn btn-ghost">{L("Hapus data kelas","Clear class data")}</button><p class="status" id="storage-state" role="status"></p></div><h2>{L("Sumber dan lisensi","Sources and licences")}</h2><p>{L("Kurikulum dan pustaka praktis disusun dari materi Les AI bersama Mursofi. Setiap prompt menautkan lokasi sumber dan menyediakan salinan asli. Pengembangan kelas diberi label tersendiri.","The course and practical collection draw on Mursofi’s AI class materials. Each prompt identifies its source location and provides the original text. Class extensions are labelled.")}</p><p>{L("Contoh GenMedia berasal dari GoogleCloudPlatform/genmedia-creative-studio. Teks terpilih disertai atribusi, terjemahan, dan keterangan penggunaan. Model dan antarmuka dalam arsip menggambarkan konteks sumber.","GenMedia examples come from GoogleCloudPlatform/genmedia-creative-studio. Selected text is attributed, translated and accompanied by usage guidance. Models and interfaces in the archive reflect its original context.")}</p><ul><li><a href="{ref("assets/licenses/Apache-2.0.txt")}">Apache License 2.0 · GenMedia</a></li><li><a href="{ref("assets/fonts/OFL-LICENSE.txt")}">SIL Open Font License · Plus Jakarta Sans</a></li><li><a href="{ref("assets/licenses/NOTICE.txt")}">{L("Pemberitahuan dan atribusi","Notices and attribution")}</a></li></ul><p>{L("Logo Jago Prompt berasal dari rilis pemilik. Ilustrasi lengkungan dibuat untuk studi kelas. Media pihak ketiga dengan hak publikasi yang belum jelas ditahan. Contoh bermerek merupakan bahan belajar.","The Jago Prompt logo comes from the owner’s release. The arch illustrations were created for this class study. Third-party media with unresolved publication rights are withheld. Branded examples are presented for study.")}</p><h2>{L("Cara belajar","How to study")}</h2><p>{L("Baca mekanisme, prediksi keluaran, ubah satu masukan, lalu bandingkan hasil. Istilah paket produk di buku dicatat sebagaimana sumbernya. Seluruh fitur situs berjalan lokal.","Read the mechanism, predict the output, change one input and compare. Product plan names in the book reflect the source edition. Site features run locally.")}</p></div>'
 body+=section('<div class="reading"><h2>'+L("Kredit studio","Studio credits")+"</h2>"+academy.box(L("Artikel dan latihan profesional ditulis untuk kelas ini. Ilustrasi lama berperan sebagai alat ajar. Studi teko dibuat dengan OpenAI ImageGen dari konsep fiktif. Video VC12 merekam interaksi langsung dengan proyek lokal. Materi tidak memerlukan akses layanan generatif.","Original professional exercises for this class. Legacy renders are teaching illustrations. The fictional kettle studies were generated with OpenAI ImageGen. VC12 is a recording of real browser interactions with a local project. No generation service is required."))+academy.go('methods')+"</div>")
 return shell(title,desc,start(title,desc)+section(body))
def findpage():
 title=L('Cari di Jago Prompt','Search Jago Prompt');desc=L('Cari bab, prompt, eksperimen, proyek, dan istilah dalam kedua bahasa.','Find chapters, prompts, experiments, projects and terms in either language.')
 body=f'<label class="field js-only search-box">{L("Kata kunci","Keywords")}<input id="global-query" type="search" maxlength="300" placeholder="{L("Contoh: logika fuzzy","Try fuzzy logic")}"></label><h2 class="sr-only">{L("Hasil pencarian","Search results")}</h2><p id="global-count" class="status" role="status"></p><div id="global-results" class="entries mc-results"></div><nav class="pager">{btn("learn",local(NAV["learn"]))}{btn("library",local(NAV["library"]))}{btn("glossary",local(NAV["glossary"]))}</nav>'
 return shell(title,desc,start(title,desc)+section(academy.paths(['collection','methods','MC','SX'])+body),['search'])
def notfound():
 title=L('Halaman tidak ditemukan','Page not found');desc=L('Alamat ini belum memiliki halaman. Lanjutkan melalui peta belajar atau cari judul yang Anda ingat.','There is no page at this address. Open the learning map or search for the title you remember.')
 return shell(title,desc,start(title,desc,None,'404')+section('<div class="actions">'+btn('home',local(NAV['home']),True)+btn('find',local(NAV['find']))+'</div>'))
import academy, masterclass, systems
masterclass.register(academy.register)
systems.register(academy.register)
NAV['library']=pair('Pustaka|Library')
categories={};cat_ids={}
for r in records:
 raw=r['category']['id']
 if raw not in cat_ids:
  ident='c'+str(len(cat_ids)+1);cat_ids[raw]=ident;categories[ident]=r['category']
anchors={}
for key,blocks in book.items():
 bookname,n=key.split(':',1);rk='lesson:'+n if bookname=='curriculum' or n=='library-guide' else 'rec:'+n
 for b in blocks:anchors[b['anchor']]=rk
# For the printed guide, the alias points to the library's bonus category heading.
for lang in ['id','en']:
 search=[]
 for r in records:
  i=r['id'];entry={'id':i,'t':local(r['title']),'cat':cat_ids[r['category']['id']],'kind':r['kind'],'level':r['difficulty'],'collection':r['collection'],'media':r['visual_status'],'label':local(kinds[r['kind']]),'evidence':local(STATUS[r['visual_status']]),'check':local(r['what_to_check']),'url':pth('rec:'+i),'original':r['original']['text'],'copyLabel':copyname(r),'terms':' '.join([*r['title'].values(),*r['category'].values(),*r['tags'],*r['translations'].values()])}
  search.append(entry)
 for coll in COLL:jsdata(f'data/search/{lang}-{coll}.json',[s for s in search if s['collection']==coll])
 topics=list(academy.topics())+list(masterclass.topics())+list(systems.topics())
 jsdata(f'data/search/{lang}-systems.json',systems.searchdata())
 for k,(p1,p2) in PAGES.items():
  if k.startswith('lesson:'):
   n=k.split(':')[1];title=lessons[n]['title'] if n in lessons else SUPPLEMENTS[n]
   terms=' '.join(title.values())+' '+(' '.join(lessons[n]['objective'].values()) if n in lessons else '')
  elif k.startswith('lab:'):
   x=LABS[k.split(':')[1]];title=x['title'];terms=' '.join([*title.values(),*x['aim'].values()])
  elif k in ('builder','case','glossary','practice'):
   title=NAV.get(k,{'id':'Prompt Builder','en':'Prompt Builder'});terms=' '.join(title.values())
  else:continue
  topics.append({'id':k,'t':local(title),'url':pth(k),'terms':terms,'label':local(NAV.get(navgroup(k),NAV['practice']))})
 for g in data('glossary'):
  topics.append({'id':'term-'+g['index'],'t':local(g['term']),'url':pth('glossary')+'#term-'+g['index'],'terms':' '.join([*g['term'].values(),*g['meaning'].values()]),'label':local(NAV['glossary'])})
 jsdata(f'data/search/{lang}-topics.json',topics)
 for i in records:
  if 'public_adaptation' in i:(out/('data/original/'+i['id']+'.txt')).unlink(missing_ok=True)
  save(txtpath(i),i['original']['text'])
 for curr in PAGES:
  if curr.startswith('SX'):s=systems.render(curr)
  elif curr.startswith('MC'):s=masterclass.render(curr)
  elif curr in academy.groups:s=academy.render(curr)
  elif curr.startswith('rec:'):s=detail(by_id[curr.split(':')[1]])
  elif curr.startswith('lesson:'):s=lesson(curr.split(':')[1])
  elif curr.startswith('lab:'):s=labpage(curr.split(':')[1])
  elif curr.startswith('page:'):s=libpage(int(curr.split(':')[1]))
  else:s={'home':home,'learn':learn,'library':libpage,'practice':practice,'case':cases,'glossary':glossary,'about':about,'find':findpage,'builder':builder,'404':notfound}[curr]()
  if curr in ('learn','practice','library'):
   promo='<div class="wrap">'+masterclass.intro(True)+'</div>'
   s=s.replace('</main>',promo+'</main>',1)
  if curr=='glossary':
   for g in data('glossary'):
    term=esc(local(g['term']));s=s.replace('<div class="line-item" data-term="'+term+'"',f'<div id="term-{g["index"]}" class="line-item" data-term="{term}"',1)
  s=s.replace('<pre>', '<pre tabindex="0">').replace('<pre data-lang', '<pre tabindex="0" data-lang')
  save(pth(curr),s)
jsdata('data/routes.json',{k:dict(zip(['id','en'],v)) for k,v in PAGES.items()})
print(f'{len(PAGES)*2} HTML pages · {len(records)} legacy prompt records · {len(LABS)+len(academy.labs)} labs · {len(academy.mods)} modules · {len(academy.projects)} projects · 20 masterclass chapters')
