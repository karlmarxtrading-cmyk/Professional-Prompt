"""Offline, read-only index. Supply verified extraction root. No importing or executing repository content."""
import re,csv,json,hashlib,ast,datetime,collections,sys
from pathlib import Path as P
R=P(__file__).resolve().parents[1];E=R/'evidence/final';A=R/'tests/locks';raw=P(sys.argv[1])
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def writer(n,c):
 w=csv.writer((E/(n+'.csv')).open('w',encoding='utf-8',newline=''));w.writerow(c.split());return w
def sha(b):return hashlib.sha256(b).hexdigest()
def join(xs):return ' '.join(sorted(set(xs)))
ar={x['source_id']:x['sha256'] for x in rows(A/'ARCHIVE_INVENTORY.csv')}
mods=collections.defaultdict(list);labs=collections.defaultdict(list)
for x in rows(R/'src/plan/ACADEMY_40_MODULES.csv'):
 for p in x['source_member_paths'].splitlines():mods[p].append(x['module_id'])
for x in rows(R/'src/plan/PROFESSIONAL_LABS_20.csv'):
 for k in x['module_refs'].split(','):labs[k].append(x['lab_id'])
skills=rows(A/'SKILLS_MAP.csv');lock=rows(A/'ALL_FILES_SHA256_AND_TRIAGE.csv')
assert not set(mods)-{x['member_path'] for x in lock}
priority={'PROMPT_IMPROVEMENT':10,'PROMPT_HEALTH':10,'VIDEO_PROMPT_HEALTH':31,'TRIMMER':10,'METAPROMPT':15,'PAIRWISE_METAPROMPT':15,'VEO_PROMPT_EFFECTIVENESS':35,'PAIRWISE_VEO_PROMPT':35,'VEO_PROMPT_INTENT':15,'PAIRWISE_VEO_VIDEO':35,'VEO_VIDEO_REALIZATION':35,'EXTEND_VIDEO':33,'IMAGE_DESCRIPTION':28,'IMAGE_GENERATION':28,'VEO_PROMPT':32,'PLANNER_BASE':39,'STORYBOARD_PLANNER_BASE':30,'ASSEMBLER_INSTRUCTION':38,'AUDIO_INSTRUCTION':37,'CAMERA_SHOTS':28,'build_prompt':28,'on_design_click':27,'on_generate_story_click':30,'on_regenerate_single_frame':30}
tech={'zeroshot':6,'fewshot':6,'consistency':15,'cot':8,'tot':8,'graph':8,'pal':8,'art':12,'ape':10,'activeprompt':6,'dsp':11,'meta-prompting':10,'multimodalcot':29,'knowledge':7,'react':12,'reflexion':10,'prompt_chaining':11,'rag':13}
by_skill=dict(zip([r['path'].split('/')[-2] for r in skills],[1,22,25,25,12,3,16,16,18,2,12,7,29,14,38,18,17,20,5,14]))
def target(p):
 if p in mods:return join(mods[p])
 if src=='JAGO':return 'legacy'
 if src=='ANTH':return 'PA%02d'%next((n for s,n in [('10.1',11),('10.2',12),('10.3',13),('10_1',11),('10_2',12),('10_3',15),('10_4',13),('11',15),('01',2),('02',1),('03',3),('04',4),('05',5),('06',8),('07',6),('08',9),('09',10)] if P(p).name.startswith(s)),1)
 if src=='NANO':return 'PA22 PA28 PA29'
 if src=='SKILL':return 'PA%02d'%next((v for s,v in by_skill.items() if '/'+s+'/' in p),14)
 key=P(p).name.split('.')[0]
 if src=='DAIR' and key in tech:return 'PA%02d'%tech[key]
 for term,t in dict(interior=27,character=28,consistency=33,story=30,voice=36,music=37,audio=37,video=31,veo=35,image=22,promptlandia=10,rag=13,retrieval=13,function_call=12,mcp=12,agent=39,risk=9,coding=17,eval=15,test=20,research=15,prompt=2).items():
  if term in p.lower().split('/',1)[-1]:return 'PA%02d'%t
 return ''
def lic(p):
 if src=='SKILL':return next((s['local_license_paths'] or 'no local licence' for s in skills if p.startswith(s['path'][:-8])),'THIRD_PARTY_NOTICES')
 if src=='ANTH':return 'AmazonBedrock/LICENSE only' if '/AmazonBedrock/' in p else '1P rights not presumed'
 return dict(JAGO='private source/rights.csv',NANO='LICENSE vs README conflict',GEN='LICENSE Apache 2.0, exclude third parties',DAIR='LICENSE.md MIT, exclude third parties')[src]
members=writer('source-member-ledger','source archive_sha256 path sha256 method reviewed_by date disposition reason locator concept target licence alias scope')
units=writer('semantic-unit-ledger','source path file_hash locator symbol span_sha256 method target related_labs disposition canonical_id scope')
high=writer('priority','path symbol locator sha256 module labs')
date=datetime.date.today().isoformat();mseen={};useen={};cnt=collections.Counter();stats=collections.Counter();highs=[]
def emit(loc,sym,b,method):
 h=sha(b);key=(src,h);alias=useen.get(key,'') if len(b)>48 else ''
 useen.setdefault(key,p+'@'+loc)
 flag=next((v for k,v in priority.items() if sym.startswith(k)),None) if p in mods and src=='GEN' else None
 t='PA%02d'%flag if flag else dest
 ll=join(x for k in t.split() for x in labs[k])
 if flag:
  high.writerow([p,sym,loc,h,t,ll]);highs.append([p,sym,loc,t,ll])
 units.writerow([src,p,d,loc,sym[:90],h,method,t,ll,'duplicate_alias' if alias else disp,alias,'targeted' if flag else 'structural'])
 cnt[src,method]+=1
def walk(o,k=''):
 if isinstance(o,(list,dict)):
  for i,v in enumerate(o) if isinstance(o,list) else o.items():walk(v,k+'/'+str(i).replace('~','~0').replace('/','~1'))
 elif isinstance(o,str) and len(o)>1:emit(k,k.split('/')[-1],o.encode(),'json-text')
for r in lock:
 src,p,d,ext=[r[x] for x in ('source_id','member_path','sha256','extension')]
 b=(raw/src/p).read_bytes();assert sha(b)==d
 dest=target(p);alias=mseen.get(d,'');mseen.setdefault(d,p)
 try:s=b.decode('utf-8');assert '\0' not in s
 except (UnicodeError,AssertionError):s=None
 if alias:disp,reason='duplicate_alias','Byte identity with locator in alias column'
 elif src=='JAGO':
  if p.startswith('src/data/'):disp,reason='canonical_preserved','Canonical data retained including private exceptions'
  elif p.startswith('website/'):disp,reason='mapped_existing','Generated baseline with route lock'
  else:disp,reason='context_reference','Implementation, assets or historical QA, no inherited pass'
 elif s is None or src=='NANO':disp,reason='rights_hold','Binary or third-party rights unresolved. Use original classroom exercises only'
 elif p in mods:disp,reason='adapted_attributed','Concept in specified lesson, no repository code in site'
 elif src=='SKILL' and '/SKILL.md' in p:disp,reason='context_reference','Procedure mapped to skill notes. No bundled resources redistributed'
 else:disp,reason='context_reference','Indexed. Target if any is a candidate only, editorial review pending'
 method='binary digest' if s is None else 'utf8+hash'
 lines=b.splitlines(keepends=True)
 def span(i,j,name,mode):emit(f'L{i}-{j}',name,b''.join(lines[i-1:j]),mode)
 if s and not (src=='JAGO' and not p.startswith('src/')):
  try:
   if ext=='.ipynb':
    method='notebook'
    for i,c in enumerate(json.loads(s)['cells']):emit('cell/'+str(i),c.get('cell_type',''),''.join(c.get('source',[])).encode(),'cell')
   elif p.endswith('/test/eap_omni_agent_platform.py'):
    method='Colab export lexical scan, magics not Python'
    for n,line in enumerate(lines,1):
     if line.strip():span(n,n,'cell source','Colab line')
   elif p.endswith('tsconfig.json'):
    method='TypeScript config with comments'
    for i,line in enumerate(lines,1):
     m=re.match(rb'\s*"([\w-]+)"\s*:',line)
     if m:span(i,i,m[1].decode(),'config')
   elif ext=='.py':
    method='AST'
    for node in ast.walk(ast.parse(s)):
     if isinstance(node,(ast.ClassDef,ast.FunctionDef,ast.AsyncFunctionDef)):span(node.lineno,node.end_lineno,node.name,'definition')
     elif isinstance(node,(ast.Assign,ast.AnnAssign)):
      for name in getattr(node,'targets',[getattr(node,'target',None)]):
       if isinstance(name,ast.Name):span(node.lineno,node.end_lineno,name.id,'binding')
     elif isinstance(node,ast.Constant) and isinstance(node.value,str) and len(node.value)>100:span(node.lineno,node.end_lineno,'literal','string')
   elif ext=='.json':method='pointer';walk(json.loads(s))
   elif ext in ('.md','.mdx','.go','.sh','.yaml','.yml','.ts','.tsx','.js','.jsx','.mjs','.toml','.jsonl') and len(lines)>1:
    md=ext.startswith('.m');method='heading/fence' if md else 'declaration index'
    pattern=r'^(#{1,6}\s.*|\x60{3,}.*|~~~.*)' if md else r'^\s*(?:(?:export |async |public |private )*(?:func|function|var|let|const|type|class|interface)\s+[\w$.(]+|[\w-]+\s*:|\[.+?\]|\{")'
    ix=[(i,m.group().strip()) for i,l in enumerate(lines,1) if (m:=re.match(pattern,l.decode('utf-8')))]
    if not ix or ix[0][0]>1:ix.insert(0,(1,'preamble'))
    for j,(i,k) in enumerate(ix):span(i,ix[j+1][0]-1 if j+1<len(ix) else len(lines),k,method)
  except (ValueError,SyntaxError,KeyError) as ex:method='parser exception '+type(ex).__name__;disp='blocked_unreadable';reason='Manual parsing needed, integrity checked'
 if method in ('utf8+hash','binary digest') or 'exception' in method:emit('file','',b,method)
 members.writerow([src,ar[src],p,d,method,'Codex',date,disp,reason,'file',P(p).stem[:80],dest,lic(p),alias,'assisted, no blanket semantic approval'])
 stats[disp]+=1
assert cnt['ANTH','cell']==1078
nano=writer('nano-review','readme line heading creator_links local_roles inferred_prompt_block english_by_image rights original_alternative')
refs=rows(A/'NANO_CASE_INDEX.csv')
for f in (raw/'NANO').glob('*/*.md'):
 lines=f.read_text().splitlines();ix=[i for i,l in enumerate(lines) if l.startswith('### ')]
 for i,j in zip(ix,ix[1:]+[len(lines)]):
  text='\n'.join(lines[i:j]);paths=sorted(set(re.findall(r'images/[^"\'\x60 \n)<>]+?\.(?:jpg|png|webp|jpeg)',text,re.I)))
  roles=[u+'='+('input' if 'input' in u.lower() else 'output' if 'output' in u.lower() else 'unclear') for u in paths]
  matches=[x['id'] for x in refs if (f.name=='README_en.md' and i+1==int(x['readme_en_line'])) or any(u in x['local_image_refs'] for u in paths)]
  nano.writerow([f.name,i+1,lines[i],join(re.findall(r'https?://[^)\s]+',lines[i])),join(roles),bool(re.search(r'\x60{3}[^\x60]{20,}\x60+',text)),join(matches),'hold all, roles inferred from filenames only','PA28 synthetic identity / PA29 diagram' if re.search('portrait|character|diagram|chart',text,re.I) else 'PA22 framing / CMP02 original still'])
(E/'source-coverage.json').write_text(json.dumps(dict(members=len(lock),dispositions=stats,units=sum(cnt.values()),methods={str(k):v for k,v in cnt.items()},priority=len(highs),semantic_complete=False,scope='AST, decoded JSON strings, notebook cells, line-based declaration/heading spans and exact duplicates. No manual validation of every localization, fixture, binary or applicable licence.'),indent=2))
(R/'src/data/priority.json').write_text(json.dumps(highs,indent=1))
print(len(lock),sum(cnt.values()),stats,len(highs))
