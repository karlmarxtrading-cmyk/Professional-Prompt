"""Account separately for equivalent cells, translated routes and known rights limits."""
from validate import *
root=P(sys.argv[1]);ledger=rows(E/'source-member-ledger.csv');by_path={r['path']:r for r in ledger}
items=[];cells={};coverage=collections.Counter()
notebooks=sorted((root/'ANTH').rglob('*.ipynb'),key=lambda p:(0 if '1P' in str(p) else 1,str(p)))
for p in notebooks:
 path=p.relative_to(root/'ANTH').as_posix()
 for j,v in enumerate(get(p)['cells']):
  raw=''.join(v['source']);d=sha(raw.encode());loc=path+'#'+str(j);ref=cells.setdefault(d,loc)
  role='source discussion' if v['cell_type']=='markdown' else 'example or exercise'
  if re.search('(?i)evaluat|grader|assert|test_case|correct_answer',raw):role='evaluation'
  elif re.search('(?i)exercise|your turn',raw):role='exercise'
  elif re.search('(?i)solution|answer key|hint',raw):role='feedback'
  elif re.search('(?i)boto3|bedrock|anthropic\\.|\\bpip install',raw):role='provider adapter'
  coverage[role]+=1
  items.append(dict(path=path,cell=j,method='decoded exact cell source',role=role,sha256=d,alias=ref if ref!=loc else '',module=by_path[path]['target'],licence=by_path[path]['licence'],scope='structural tag and exact match only'))
assert len(items)==1078
table(E/'notebooks.csv',items)
translation=[];heads=collections.Counter()
for p in sorted((root/'DAIR').rglob('*.mdx')):
 path=p.relative_to(root/'DAIR').as_posix();parts=path.split('.');en='.'.join(parts[:-2]+['en','mdx']);s=p.read_text(encoding='utf8')
 def marks(text):return len(re.findall('(?m)^#{1,6} ',text)),len(re.findall('(?m)^\\x60{3}',text))//2
 n,f=marks(s);base=(root/'DAIR')/en;match=base.is_file();score=marks(base.read_text()) if match else None
 status='EN source' if path==en else 'no canonical pair' if not match else 'structure differs' if score!=(n,f) else 'same counts, meaning unchecked'
 heads[status]+=1
 translation.append(dict(path=path,canonical=en if match else '',headings=n,fences=f,comparison=status,module=by_path[path]['target'],licence=by_path[path]['licence']))
table(E/'dair-locales.csv',translation)
skills=[]
for r in rows(A/'SKILLS_MAP.csv'):
 path=r['path'];prefix=path[:-8];rel=r['local_license_paths']
 keys=[k for k in by_path if k.startswith(prefix) and k!=path]
 skills.append(dict(path=path,target=by_path[path]['target'],licence=rel or 'unresolved',licence_digest=digest(root/'SKILL'/rel) if rel else '',scope='Apache text at skill level only, no media/fonts copied' if rel else 'concept only',associated_members=len(keys),examples=' | '.join(keys[:6])))
table(E/'skill-scope.csv',skills)
src=rows(A/'GENMEDIA_REVIEW_QUEUE.csv')
for x in src:
 q='genmedia-creative-studio-main/'+x['relative_path']
 assert x['sha256']==by_path[q]['sha256']
table(E/'genmedia-queue.csv',[{k:by_path['genmedia-creative-studio-main/'+x['relative_path']][k] for k in ['path','sha256','target','disposition','scope']} for x in src])
dump(E/'alignment.json',dict(notebooks=len(notebooks),cells=len(items),unique_hashes=len(cells),inferred_roles=coverage,dair=heads,skills=len(skills),skill_third_party_notice_sha=digest(next((root/'SKILL').rglob('THIRD_PARTY_NOTICES.md'))),genmedia_candidates=len(src),nano_heads=collections.Counter(x['readme'] for x in rows(E/'nano-review.csv'))))
print(get(E/'alignment.json'))
