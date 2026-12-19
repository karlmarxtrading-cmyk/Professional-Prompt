"""Verify first-party text experiments and resolve third-party photo metadata without executing source data."""
from validate import *
from collections import Counter
def text_runs():
 dest=E/'transcripts';info=get(dest/'runtime.json')
 mods={f'PA{i:02}':m for i,m in enumerate(get(D/'academy.json'),1)}
 labels=[v.split('|') for v in (D/'observations.txt').read_text(encoding='utf8').splitlines()]
 notes={k:dict(zip(('id','en'),r,strict=True)) for k,r in zip(mods,labels,strict=True)}
 notes['LABP04']=dict(id='Kedua percobaan memberi +. Bandingkan dengan aturan kelas untuk ulasan yang mencampurkan pujian dan cacat. Penambahan contoh pada percobaan ini tidak memperbaiki hasil.',en='Both trials gave +. Check the class rule for praise mixed with a defect. The additional examples did not fix this particular answer.')
 public={};index=[]
 for k,note in notes.items():
  record={'note':note}
  for key in ('weak','prompt'):
   f=k+'-'+key+'.json';a=get(dest/f);b=get(E/'replay'/f)
   for r in (a,b):
    assert r['key']==k and r['variant']==key and r['question_sha256']==sha(r['question'].encode()) and r['text_sha256']==sha(r['text'].encode()) and r['weights']==info['weights']
    assert r['finish'] in ['stop','length'] and r['text'].strip() and len(r['tokens_out'])<=96
    if k in mods:assert r['question']==mods[k][key]['en']
   assert a['tokens_in']==b['tokens_in']
   same=a['tokens_out']==b['tokens_out'] and a['text']==b['text']
   record[key]={name:a[name] for name in ('question','text','text_sha256','finish','end')}
   record[key]['repeat']=same
   index.append(dict(key=k,variant=key,input_sha=a['question_sha256'],output_sha=a['text_sha256'],run='transcripts/'+f,run_sha=digest(dest/f),repeat='replay/'+f,repeat_sha=digest(E/'replay'/f),equal=same,finish=a['finish'],reviewer='Codex internal',observation=note['en']))
  public[k]=record
 assert len(index)==82
 assert len({v['input_sha'] for v in index})==82
 assert all(public['LABP04'][v]['text'].strip()=='+' for v in ('weak','prompt'))
 assert len([v for v in index if v['finish']=='length'])==2
 table(E/'response-review.csv',index)
 dump(D/'recordings.json',dict(metadata={k:info[k] for k in ['model','backend','version','parameters','weights','tokenLimit','system','quantization']},runs=public))
 print('runs',len(index),'same',sum(v['equal'] for v in index),'cut',sum(v['finish']=='length' for v in index))
def nano(root):
 source=root/'NANO/Awesome-Nano-Banana-images-main'
 drills=[s.split('|') for s in (D/'visual-drills.txt').read_text(encoding='utf8').splitlines()]
 assert len(drills)==162 and all(len(r)==3 and 22<=int(r[0])<=30 for r in drills)
 for n in (1,2):assert len({r[n] for r in drills})==162
 original=rows(A/'NANO_CASE_INDEX.csv');assert len(original)==141
 old=rows(E/'nano-review.csv')
 n=141;items=[];links=[];allources=[];seen=set()
 for v in old:
  k=v['english_by_image']
  if not k:
   n+=1;assert v['readme']=='README.md';idx=n
  else:idx=int(k[-3:])
  x='VD%03d'%idx;pn,local,english=drills[idx-1]
  filename=v['readme'];start=int(v['line']);doc=(source/filename).read_text(encoding='utf-8-sig')
  remain=doc.splitlines()[start-1:];assert remain[0].strip()==v['heading'].strip()
  j=next((i for i,line in enumerate(remain[1:],1) if re.match('^##+ ',line)),len(remain))
  body='\n'.join(remain[:j]);alldata=body.splitlines()
  if filename=='README_en.md':
   target=original[idx-1]
   assert target['id']==k and int(target['readme_en_line'])==start
   seen.add(k)
  localpaths=[s.split('=')[0] for s in v['local_roles'].split(' ') if s]
  alt={};remote=[]
  for tag in re.findall(r'<img\b[^>]*>',body,re.I):
   fields={a:b for a,b in re.findall(r'(src|alt)=["\x27]([^"\x27]*)["\x27]',tag)}
   u=fields.get('src','').removeprefix('./')
   if u.startswith('http'):remote.append(u)
   else:alt[u]=fields.get('alt','')
  urls=list(dict.fromkeys(re.findall(r'https?://[^\s<>)"\]]+',body)))
  for p in localpaths:
   text=alt.get(p,'');val=text.lower()
   role='claimed output' if 'output' in val else 'claimed input' if 'input' in val or 'reference' in val else 'unverified illustration'
   f=source/p
   assert f.resolve().is_relative_to(source.resolve())
   links.append(dict(drill=x,source=filename,line=start,asset=p,provided_alt=text,role_from_source=role if filename=='README_en.md' else 'refer to paired English record or hold',file_sha256=digest(f) if f.is_file() else '',decision='HOLD',reason='Attribution and local bytes do not demonstrate third-party licences or prompt lineage'))
  code=re.findall(r'\x60\x60\x60[^\n]*\n(.*?)\x60\x60\x60',body,re.S)
  items.append(dict(source=filename,line=start,end=start+j-1,heading=v['heading'],span_sha256=sha(body.encode()),credit_and_links=v['creator_links'] or 'Text credit in heading only. Invalid link held.',embedded_links=' '.join(urls),remote_media=' '.join(remote),assets=' '.join(localpaths),prompt_check='fenced content, parameters unverified' if any(y.strip() for y in code) else 'unconfirmed or no fenced prompt',english_id=k,drill=x,target='PA'+pn,original_alternative_id=local,original_alternative_en=english,disposition='rights_hold',reviewer='Codex topic mapping + parsed section',checked=now))
  v['original_alternative']='PA'+pn+'#'+x
  v['rights']='HOLD. See nano-decisions.csv and nano-assets.csv. Filename hints alone do not establish a role.'
 assert n==162 and len(seen)==141 and len(items)==773 and all(r['assets'] for r in items)
 table(E/'nano-review.csv',old);table(E/'nano-assets.csv',links);table(E/'nano-decisions.csv',items)
 doc=dict(review_date=now,reviewer='Codex internal',sections=len(items),english=len(seen),other_topics=n-len(seen),asset_mentions=len(links),missing_local=sum(not a['file_sha256'] for a in links),source_roles=Counter(a['role_from_source'] for a in links if a['source']=='README_en.md'),published_third_party_assets=0,license_sha=digest(source/'LICENSE'),readme_sha=digest(source/'README_en.md'),license_conflict='CC BY 4.0 badge, Apache License 2.0 file. Individual third-party permissions and authentic output lineage not established. All examples and media withheld.',policy='Keep the whole source collection off the public site. No examples or picture assets republished. Alternatives VD001–162 are original teaching tasks, not generated outputs. Cross-language grouping based on common image paths is not semantic equivalence. No external links followed.',drills=162)
 dump(E/'nano-summary.json',doc)
 print(doc)
if __name__=='__main__':
 if len(sys.argv)>1:nano(P(sys.argv[1]))
 else:text_runs()
