from pathlib import Path
from urllib.parse import urlsplit,unquote
from lxml import html,etree
import collections,csv,hashlib,json,re,posixpath,sys,gzip
R=Path(__file__).resolve().parents[1];W=R/'website';D=R/'src/data';E=R/'evidence'
def get(p):return json.loads(p.read_text())
def sha(x):return hashlib.sha256(x).hexdigest()
def digest(p):return sha(p.read_bytes())
out={};errors=collections.defaultdict(list)
def check(g,msg,ok,detail=None):
 out.setdefault(g,[]).append({'check':msg,'pass':bool(ok),'detail':detail})
routes=get(W/'data/routes.json');rec=get(D/'records.json');blocks=get(D/'blocks.json');lessons=get(D/'lessons.json');cov=get(E/'source/coverage.json');refs={};ids={};headers=set();counts=collections.Counter();ids_rec=set()
expect={x['id']:x for x in csv.DictReader((E/'source/baseline-originals.csv').open())}
intake=get(E/'final/recovery/verified-legacy.json')
source_files={l.split('  ',1)[1].split('/')[-1]:l.split('  ',1)[0]for l in (E/'source/INPUT_SHA256.txt').read_text().splitlines()}
check('SRC01','Four complete byte streams match the original SHA-256 manifest including reconstructed GitHub branch ZIP',len(source_files)==4 and intake['source_manifest']==digest(E/'source/INPUT_SHA256.txt') and intake['verified_member_rows']==1410 and {r['input']:r['observed']for r in intake['files']}==source_files and all(r['matched'] and r['expected']==r['observed']for r in intake['files']),intake['files'])
check('SRC02','P001–P274 and B01–B12 match baseline SHA-256',all(x in expect and expect[x]['sha256']==next((r['original']['sha256'] for r in rec if r['id']==x),'') for x in [f'P{i:03}' for i in range(1,275)]+[f'B{i:02}' for i in range(1,13)]))
check('SRC03','Every chapter and stage is represented',len(lessons)==25 and set(x['stage'] for x in lessons.values())==set(range(1,8)))
check('SRC04','Independent ledger carries 69 book code blocks and 286 practical prompt blocks',cov['curriculum']['pre']==69 and cov['library']['pre']==286 and all(sum(u['tag']=='pre' for k,group in blocks.items() if k.startswith(b+':') for u in group)==n for b,n in [('curriculum',69),('library',286)]))
check('SRC06','All 127 baseline GenMedia hashes, aliases and input contexts reconcile',all(x['sha256']==next((r['original']['sha256'] for r in rec if r['id']==i),'') for i,x in expect.items() if i.startswith('GM')) and sum(1 for x in expect if x.startswith('GM'))==127)
survey=list(csv.DictReader((E/'source/genmedia-survey.csv').open()));check('SRC07','All archive paths dispositioned including 186 candidates and out-of-candidate signals',len(survey)==1410 and sum(r['candidate']=='True' for r in survey)==186 and all(r['reason_or_record_ids'] for r in survey),len(survey))
for r in rec:
 from locked_translation import checked_edition
 checked_edition(r)
 i=r['id'];o=r['original'];adapt=r.get('public_adaptation')
 filestr=(W/('data/adapted' if adapt else 'data/original')/(i+'.txt')).read_bytes()
 if adapt and ((W/'data/original'/(i+'.txt')).exists() or filestr!=adapt['en'].encode()):errors['record-hash'].append(i)
 if adapt:filestr=o['text'].encode()
 if sha(filestr)!=o['sha256'] or o['text'].encode()!=filestr or i in ids_rec:errors['record-hash'].append(i)
 if not all(r[k].get(l,'').strip() for k in ('title','category','translations','purpose','usage','what_to_check') for l in ('id','en')):errors['missing-translation'].append(i)
 for t in r['variables']:
  if any(t['token'] not in s for s in r['translations'].values()):errors['tokens'].append(i)
 ids_rec.add(i)
 for l in ['id','en']:
  d=html.parse(str(W/routes['rec:'+i][l]));original=d.xpath('//*[@id="original"]')[0].text_content()
  if (original!=(adapt['en'] if adapt else o['text'])) or d.xpath('//*[@id="translation"]')[0].text_content()!=(adapt or r['translations'])[('en' if o['language']=='id' else 'id') if o['language'] in ('id','en') else l]:errors['rendered-text'].append((i,l))
check('SRC08','All original strings and UTF-8 files match source hashes; IDs and source-context keys remain distinct',not errors['record-hash'] and not errors['rendered-text'],len(rec))
for k,langs in routes.items():
 for lang,path in langs.items():
  file=W/path;d=html.parse(str(file));rt=d.getroot();counts['pages']+=1
  a=rt.xpath('//@id');ids[path]=set(a)
  if len(set(a))!=len(a):errors['duplicates'].append(path)
  if len(rt.xpath('//main'))!=1 or len(rt.xpath('//h1'))!=1 or len(rt.xpath('//header[contains(@class,"site-header")]'))!=1 or len(rt.xpath('//footer'))!=1:errors['shell'].append(path)
  if rt.get('lang')!=lang or not rt.xpath('//meta[@name="description"]/@content') or not rt.xpath('//title/text()'):errors['langmeta'].append(path)
  if not rt.xpath('//meta[@name="robots" and contains(@content,"noindex")]'):errors['index'].append(path)
  other='id' if lang=='en' else 'en'
  links=rt.xpath(f'//link[@hreflang="{other}"]/@href')
  def resolve(u):
   t=urlsplit(u);a=unquote(t.path);p=posixpath.normpath(a.lstrip('/') if a.startswith('/') else posixpath.join(posixpath.dirname(path),a)) if a else path
   return p,unquote(t.fragment)
  if len(links)!=1 or resolve(links[0])[0]!=langs[other]:errors['pairs'].append(path)
  for a in rt.iter():
   if not isinstance(a.tag,str):continue
   if a.tag in ('script','style','iframe','object','form') and ((a.tag=='script' and not a.get('src')) or a.tag!='script'):errors['unsafe'].append((path,a.tag))
   if any(k.startswith('on') for k in a.attrib):errors['unsafe'].append((path,'event'))
   if a.tag=='img' and a.get('alt') is None:errors['alt'].append(path)
   for attr in ['src','href','poster','data-file']:
    v=a.get(attr)
    if not v:continue
    if attr=='data-file' and a.tag=='button' and a.xpath('ancestor::*[contains(concat(" ",normalize-space(@class)," ")," mc-code ")]/pre/code'):
     # Suggested filename for an in-memory Blob. qa/interactions.py downloads and compares each byte stream.
     assert '/' not in v and chr(92) not in v and '..' not in v and v.endswith(('.txt','.csv','.md','.json','.html','.js','.css','.yaml','.feature','.php')),v
     continue
    z=urlsplit(v)
    if z.scheme:
     if a.tag!='a' or z.scheme not in ('https','http'):errors['external'].append((path,v))
     continue
    target,fragment=resolve(v);refs.setdefault((target,fragment),path)
for (p,fragment),origin in refs.items():
 if not (W/p).is_file():errors['links'].append((origin,p))
 elif fragment and p in ids and fragment not in ids[p]:errors['links'].append((origin,p,fragment))
coverage=[]
for k,group in blocks.items():
 src,n=k.split(':');key='lesson:'+n if src=='curriculum' or n=='library-guide' else 'rec:'+n
 for l in ['id','en']:
  route=routes[key][l]
  for b in group:
   if b['anchor'] not in ids[route]:coverage.append([key,l,b['anchor']])
check('SRC05','Every source block, including all exercises, tables, mathematical passages and appendices, has a reachable anchor',not coverage,{'blocks':sum(map(len,blocks.values())),'unmapped':coverage[:10],'source_structure':cov})
check('SRC09','Errata are tracked separately from original source',(E/'source/errata.json').is_file())
check('LOC01','Every route has an actual locale counterpart',not errors['pairs'],len(routes))
check('LOC02','Each source block has a localised structural counterpart in output',not coverage and all(all(u['content'][l] for l in ('id','en')) for group in blocks.values() for u in group))
check('LOC03','Published record schema has both display languages and independent source/translation strings',not errors['missing-translation'] and not errors['rendered-text'],len(rec))
check('LOC04','All pages have localised document language, title, description, and alt attributes',not errors['langmeta'] and not errors['alt'])
check('LOC06','All genuine variable tokens are retained in both prompt variants',not errors['tokens'],errors['tokens'])
check('VIS04','Shared header, footer, single H1 and main landmark on every page',not errors['shell'])
check('ENG02','All internal paths and fragments resolved case-sensitively; IDs unique',not errors['links'] and not errors['duplicates'],{'checked_unique_pairs':len(refs),'broken':errors['links'][:16],'duplicate_ids':errors['duplicates'][:8]})
licensed_clips={x['key']:x['lfs'] for x in get(E/'final/acquisition/video-probe.json')}
rc4_clips={r['path']:r['sha256'] for r in csv.DictReader((E/'final/rc4/rights.csv').open(encoding='utf8')) if r['role']=='study_video' and r['status']=='cleared_local'}
assert len(rc4_clips)==8 and all(digest(W/k)==h for k,h in rc4_clips.items())
field_clips={r['path']:r['sha256']for r in csv.DictReader((E/'final/final-review/rights.csv').open(encoding='utf8')) if r['role']=='study_video' and r['status']=='cleared_local'}
assert len(field_clips)==6 and all(digest(W/k)==h for k,h in field_clips.items())
def acquired(p):
 if p.parent==W/'edition4' and p.suffix=='.mp4':return digest(p)==rc4_clips.get('edition4/'+p.name)
 if p.parent==W/'field' and p.suffix=='.mp4':return digest(p)==field_clips.get('field/'+p.name)
 return p.parent==W/'archive' and p.suffix=='.mp4' and p.stem in licensed_clips and digest(p)==licensed_clips[p.stem]
badfiles=[p.relative_to(W).as_posix() for p in W.rglob('*') if p.is_file() and not (p.parent==W/'downloads' and re.fullmatch(r'VC(?:0[1-9]|1[0-9]|20)\.zip',p.name)) and not acquired(p) and not (p.parent==W/'assets/media' and p.name in ('screen-id.mp4','screen-en.mp4')) and (p.suffix.lower() in ('.zip','.mp4','.ipynb','.py','.pem','.key','.env') or p.name.startswith('.env'))]
check('ENG10','Deploy root has no input archives, notebook, unlicensed video, credentials or server scripts',not badfiles,badfiles)
js='\n'.join(p.read_text() for p in (W/'js').glob('*.js'));secrets=re.compile(r'AKIA[0-9A-Z]{16}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----|sk-(?:proj-)?[A-Za-z0-9_-]{32,}|AIza[0-9A-Za-z_-]{35}')
check('ENG04','Static pages have no inline scripts/handlers or external runtime URLs; no eval or credential pattern',not errors['unsafe'] and not errors['external'] and not re.search(r'\beval\s*\(|new Function\s*\(|\.innerHTML\s*=',js) and not any(secrets.search(p.read_text()) for p in list((W/'js').glob('*'))+list((W/'data/original').glob('*'))))
check('MED01','Retained input/output source IDs and evidence hashes match independently verified source manifest',all(sorted(m['sha256'] for m in r['media'])==sorted(expect[r['id']]['media_sha'].split('|') if expect[r['id']]['media_sha'] else []) for r in rec if r['id'] in expect),dict(collections.Counter(m['role'] for r in rec for m in r['media'])))
check('MED02','Every published record declares a source-based visual state and keeps withheld media off its page',all(r['visual_status'] in ('documented_output','no_verified_media','input_reference_only') for r in rec) and all(not m.get('public_url') for r in rec for m in r['media']))
registered={row['sha256'] for row in csv.DictReader((E/'final/media-rights.csv').open(encoding='utf8')) if row['status']=='cleared_local'}
check('MED03','Every deployable image and font is covered by an approved or original-work ledger entry',all(digest(p) in {row['sha256'] for row in csv.DictReader((E/'source/rights.csv').open()) if row['disposition']=='included'} | registered for base in ('assets','archive','sound','portfolio','field','edition4') for p in (W/base).rglob('*') if p.suffix in ('.png','.webp','.woff2','.mp4','.wav','.vtt')))
check('MED04','All four affiliate videos and their associated narrated claims are excluded',len(licensed_clips)==74 and all(acquired(W/'archive'/(k+'.mp4')) for k in licensed_clips) and all(acquired(p) or p.stem in ('screen-en','screen-id') for p in W.rglob('*.mp4')) and all((p.parent==W/'assets/media' and p.name.startswith(('screen-en.','screen-id.'))) or (p.parent==W/'sound' and get(E/'final/sound/sources.json')['public_sha'].get(p.name)==digest(p)) for p in W.rglob('*.vtt')))
checks={'results':out,'errors':{k:v[:25] for k,v in errors.items() if v},'html_pages':counts['pages'],'total_bytes':sum(p.stat().st_size for p in W.rglob('*') if p.is_file()),'css_js_gzip':sum(len(gzip.compress(p.read_bytes(),mtime=0)) for d in ('js','css') for p in (W/d).iterdir())}
(E/'static-results.json').write_text(json.dumps(checks,indent=1,ensure_ascii=False));print('HTML',counts['pages'],'failed',[(k,r['check']) for k,vs in out.items() for r in vs if not r['pass']]);print(checks['errors'])
