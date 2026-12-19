"""Reconcile RC2 evidence on this build, then the reviewed additions. Report one status for each contract ID."""
from validate import *
from html import unescape
C=E/'closure';V=E/'final-review';old=E.parent/'prior-rc2/closure';stamp=treeID(tree(W))
assert get(E/'build_identity.json')['website_sha256']==stamp==get(C/'orders.json')['website_sha256']
prev={r['id']:r for r in rows(old/'work-orders.csv')}
current={r['id']:r for r in rows(C/'work-orders.csv')}
assert len(prev)==len(current)==300 and all(r['status']==prev[k]['status'] for k,r in current.items())
used=set(x['original']for x in get(D/'commission.json').values())|{x['original']for c in get(D/'curated.json').values()for x in c['assets']}
reg=get(D/'fieldwork.json');clips=get(V/'derivatives.json')
cases=get(V/'case-reviews.json');regs={x['path']:x for x in rows(E/'media-rights.csv')}
rights=rows(V/'rights.csv');routes=get(W/'data/routes.json');cust=get(V/'sources.json')
qa=get(C/'portfolio-qa.json');assert stamp==qa['website_sha256']and not qa['errors']and len(qa['seen'])==310 and len([x for x in qa['seen']if not x['k'].endswith('C') and (x['k'] not in get(D/'edition4.json') or x['k']in {r['k']for r in get(E.parent/'prior-rc3/closure/portfolio-qa.json')['seen']})])==252
assert len(reg)==len(cust)==41 and len(qa['playback'])==38 and len(qa['axe'])==34 and not any(v['violations']for v in qa['axe'])
for v in rights:
 p=W/v['path'];assert regs[v['path']]==v and v['status']=='cleared_local'and v['sha256']==digest(p) and (R/v['reference']).is_file()
for k,x in reg.items():
 source=E.parent/'media/field'/cust[k].get('original',k+'.png')
 if k=='CMP21A':
  source=E.parent/'media/curated/D14A.png'
  assert x['path']=='archive/D14A.webp'and x['original']in used
 else:
  assert x['original']not in used
  used.add(x['original'])
 assert digest(source)==x['original']==cust[k]['sha256'] and x['prompt_hash']==sha(x['prompt'].encode())
 assert digest(W/x['path'])==regs[x['path']]['sha256']
 if 'input' in x:
  assert digest(E.parent/'media/field'/(k+'-input.png'))==x['input_sha256']==cust[k]['input_sha256']
 if k.startswith('VID'):
  trace=next(v for v in clips if v['path']==x['path'])
  assert trace['frame_count']>=121 and trace['unique_gray_samples']==trace['frame_count']
  assert {a['locale'] for a in qa['playback']if a['k']==k and abs(x['seconds']-a['duration'])<.08}=={'id','en'}
for k,row in current.items():
 row.update(previous=prev[k]['status'],delta='RECHECKED',brief_source='src/plan/',observations_id='',observations_en='',prompt_sha256='',original_sha256='',case_pair='',reviewed=now,reviewer='Codex internal')
legacy={r['k']for r in get(old/'portfolio-qa.json')['seen']}
records=[]
for l in (D/'fieldwork.txt').read_text(encoding='utf8').splitlines():
 n,sel,*p=l.split('|')
 k='VID'+n[1:] if n.startswith('V')else 'IMG'+n
 key=k+('B' if k in legacy else '')
 row=current[k];a=reg[k];route=routes['video'if k.startswith('V')else 'image'];anchor='proof-'+key
 assert {r['locale'] for r in qa['seen']if r['k']==key and r['source_hash']==a['prompt_hash']and r['module']==row['module_or_primary']}=={'id','en'}
 for i,lang in enumerate(['id','en']):
  page=unescape((W/route[lang]).read_text(encoding='utf8'));frag=page.split('id="'+anchor+'"',1)[1].split('<details class="pf-piece"',1)[0]
  assert all(s in frag for s in [a['prompt'],a['original'],a['ref'],a['license'],a['credit'],p[i],p[i+2],p[i+4],a['path']]),key
  if 'input' in a:assert all(s in frag for s in [a['input_prompt'],a['input_sha256'],a['input']])
 records.append(dict(id=k,entry=key,original=a['original'],delivered=regs[a['path']]['sha256'],observation_id=p[2],observation_en=p[3],exercise_id=p[4],exercise_en=p[5],source=a['ref'],evidence=a['proof'],reviewer='Codex internal',utc=now,website_sha256=stamp))
 if row['previous']=='MATCH_LOCAL':
  assert k in ['IMG024','IMG025']
  continue
 row.update(status='MATCH_LOCAL',delta='NEW_MATCH',reason=p[3],asset=a['path'],sha256=regs[a['path']]['sha256'],route_id=route['id']+'#'+anchor,route_en=route['en']+'#'+anchor,observations_id=p[2],observations_en=p[3],prompt_sha256=a['prompt_hash'],original_sha256=a['original'])
for pair in cases:
 k=pair['id'];row=current[k];a=pair['baseline'];b=pair['revision'];key=pair['primary']+('B' if pair['primary']in legacy else '')
 assert row['module_or_primary']==pair['primary']and row['previous']=='OPEN'and a['original']!=b['original']
 assert all(a[t]==b[t]for t in ['model','settings','width','height'])and pair['seconds']>0 and pair['same_recorded_author_hash']
 assert all(len(g)==4 and all(0<=i<=2 for i in g)for g in pair['scores'])
 route=routes['image'];anchor='proof-'+key
 for i,lang in enumerate(['id','en']):
  frag=unescape((W/route[lang]).read_text(encoding='utf8')).split('id="'+anchor+'"',1)[1].split('<details class="pf-piece"',1)[0]
  assert all(s in frag for s in [k,a['original'],b['original'],a['prompt'],b['prompt'],pair['review'][i]])
 row.update(status='MATCH_LOCAL',delta='NEW_MATCH',case_pair=a['original']+' / '+b['original'],reason=pair['scope'],asset='final-review/case-reviews.json#'+k,sha256=digest(V/'case-reviews.json'),route_id=route['id']+'#'+anchor,route_en=route['en']+'#'+anchor,observations_id=pair['review'][0],observations_en=pair['review'][1])
# Reasons from this review take precedence over earlier candidate notes.
rejected={'IMG004':'A white sneaker on grey and an apple on wood fail the clean white ground requirement.','IMG037':'The line drawing of the unicorn clips its outline. The other activity sheets contain completed fills or cropped line art.','IMG062':'The two cat candidates face forward. Neither supplies a side profile sheet.','IMG066':'A single hamster pose does not establish a pose sheet.','IMG080':'Panel grids show garbled captions and unstable protagonists.','IMG083':'A grayscale profile in front of a bright background does not establish low-key lighting.','IMG084':'A pale backdrop alone does not provide high-key modelling of the face.','IMG094':'The chopping scene distorts tools and does not establish a reliable recipe action.','IMG095':'The cinnamon rolls are on shelves. An identifiable shop window is missing.','IMG108':'One garment floats without a head. The second option has a possible garment label.','IMG110':'The toy example lacks usable seams and pattern markings.','IMG126':'The illustration does not clearly separate rim light from a backlit silhouette.','VID004':'The lemonade example has a visible service mark and unverified background music. The RC2 example lacks a clear setting.','VID019':'The interior light pool expands with a camera push. Lighting animation independent of that camera move remains unproven.','VID021':'Stock-like overlays or an uncleared corner mark on the inspected city clips.','VID022':'Apparent stock watermarks or a corner mark. No unencumbered matching butterfly or daisy clip was selected.','VID027':'The ripple examples belong to a group exhibiting repeated stock-like overlays. No unambiguous rights record for third-party elements.','VID032':'Visible overlays on the firework examples. No clean branded event shot.','VID036':'The second take with identical conditioning shows minimal movement. A distinct, coherent alternate shot is unproven.'}
for k,v in rejected.items():
 assert current[k]['status']!='MATCH_LOCAL',k
 current[k]['reason']=v
final=list(current.values());open0=[r for r in final if r['status']!='MATCH_LOCAL'];added=[r for r in final if r['delta']=='NEW_MATCH']
assert all(x['previous']!='MATCH_LOCAL'for x in open0+added)
assert len({x['id']for x in open0+added})==207 and len(records)==38
stats={g:dict(collections.Counter(r['status']for r in final if r['id'].startswith(g)))for g in ['IMG','VID','CMP']}
assert [stats[g]['MATCH_LOCAL']for g in ['IMG','VID','CMP']]==[106,10,16] and len(open0)==168
assert len({x['sha256']for x in final if x['status']=='MATCH_LOCAL' and x['id'][:3]!='CMP'})==116
table(V/'work-orders.csv',final);table(V/'open-orders.csv',open0);table(V/'new-matches.csv',added);table(V/'lessons.csv',records)
dump(V/'orders.json',dict(website_sha256=stamp,utc=now,previous_open=207,matched_since_rc2=len(added),current=stats,remaining=len(open0),all_orders=len(final),scope='One row per original order. Partial examples, posters, input panels and repeated assets never increase the number of completed briefs. Local internal evaluation only.'))
print(stats,len(added),'additional matches',len(open0),'remaining')
