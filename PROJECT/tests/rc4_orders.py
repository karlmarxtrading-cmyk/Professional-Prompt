"""Single reconciliation of all locked briefs, original evidence, copies, timing, media rights and independent samples."""
from validate import *
from html import unescape
H=E/'rc4';V=E/'final-review';O=E.parent/'prior-rc3';stamp=treeID(tree(W))
assert get(E/'build_identity.json')['website_sha256']==stamp
before={x['id']:x for x in rows(O/'final-review/work-orders.csv')}
current={x['id']:x for x in rows(V/'work-orders.csv')}
plan=R/'src/plan';contract={}
for n in ['IMAGE_200_WORK_ORDERS','VIDEO_50_WORK_ORDERS','BEFORE_AFTER_50_CASES']:
 for x in rows(plan/(n+'.csv')):
  k=x.get('id',x.get('case_id'));contract[k]=x.get('brief',x.get('distinct_brief_en'))
assert set(before)==set(current)==set(contract) and len(contract)==300
assert {x['id']for x in rows(H/'routing.csv')}=={x['id']for x in rows(O/'final-review/open-orders.csv')}
for k,r in current.items():
 assert r['status']==before[k]['status'] and r['brief']==before[k]['brief']==contract[k],k
 if r['status']=='MATCH_LOCAL':
  assert r['asset']==before[k]['asset']and r['route_en']==before[k]['route_en'],k
 r.update(previous=before[k]['status'],delta='RECHECKED',website_sha256=stamp,reviewed=now)
reg=get(D/'edition4.json');routes=get(W/'data/routes.json')
qa=get(E/'closure/portfolio-qa.json');offline=get(H/'offline-check.json');normal=get(H/'normal-playback.json')
assert all(x['website_sha256']==stamp for x in [qa,offline,normal])
assert len(normal['checks'])==8 and not normal['errors']
assert all(not r['result']['dropped'] and r['result']['frames']==r['full_decode'] and r['result']['ended']and r['result']['rate']==1 for r in normal['checks'])
assert not qa['errors'] and len(qa['seen'])==310 and len(qa['playback'])==38
assert len(qa['axe'])==34 and not any(v['violations']for v in qa['axe'])
assert len([q for q in qa['enhanced'] if len(q)>2 and q[2]=='cue'])==48
legacy=get(O/'closure/portfolio-qa.json')['seen']
assert len(legacy)==252
for r in legacy:assert r in qa['seen'],r['k']
known={r['k']for r in legacy};rights={x['path']:x for x in rows(E/'media-rights.csv')}
assert len(rights)==902 and len(rows(H/'rights.csv'))==42
for v in rows(H/'rights.csv'):
 assert v==rights[v['path']] and v['status']=='cleared_local' and v['sha256']==digest(W/v['path']) and (R/v['reference']).is_file()
assess=get(H/'case-reviews.json');source=get(H/'sources.json')
assert len(assess)==5
results=[];anchors={};sections={}
editions=(D/'edition4.txt').read_text(encoding='utf8').splitlines()
partial={'VID014':'The box is still shared at the cut. No exclusive end hold by the receiver.', 'VID024':'Dough splits as the hand sweeps past. Styling and action continuity remain unresolved.'}
for line in editions:
 n,sel,*p=line.split('|');vid=n.startswith('V');k='VID'+n[1:] if vid else 'IMG'+n
 entry=k+'C' if k in known else k;anchor='proof-'+entry
 a=reg[k];row=current[k];route=routes['video'if vid else 'image']
 assert len(p)==6 and all(p) and a['selector']==source[k]['selector']==sel
 assert {r['locale']for r in qa['seen']if r['k']==entry and r['source_hash']==a['prompt_hash'] and r['module']==row['module_or_primary']}=={'id','en'}
 for i,lang in enumerate(['id','en']):
  body=unescape((W/route[lang]).read_text(encoding='utf8'))
  f=body.split('id="'+anchor+'"',1)[1].split('<details class="pf-piece"',1)[0];sections[k,lang]=f
  assert all(t in f for t in [a['prompt'],a['original'],a['ref'],a['license'],a['model'],a['credit'],p[i],p[i+2],p[i+4],a['path']]),(k,lang)
 if vid:
  assert {r['locale']for r in qa['playback']if r['k']==entry and abs(a['seconds']-r['duration'])<.08}=={'id','en'}
  assert any(r['key']==k and r['result']['desc']=='observe-'+entry for r in normal['checks'])
 dest={l:route[l]+'#'+anchor for l in ['id','en']};anchors[k]=dest
 delivered=rights[a['path']]['sha256']
 results.append(dict(id=k,entry=entry,source=a['ref'],evidence=a['proof'],original=a['original'],delivered=delivered,observation_id=p[2],observation_en=p[3],exercise_id=p[4],exercise_en=p[5],route_id=dest['id'],route_en=dest['en'],reviewer='Codex internal',utc=now,website_sha256=stamp))
 if before[k]['status']=='MATCH_LOCAL':
  assert 'CMP'+k[-2:] in get(D/'edition4-pairs.json');continue
 row.update(status='PARTIAL' if k in partial else 'MATCH_LOCAL',delta='NEW_PARTIAL'if k in partial else 'NEW_MATCH',reason=partial.get(k,p[3]),asset=a['path'],sha256=delivered,route_id=dest['id'],route_en=dest['en'],observations_id=p[2],observations_en=p[3],prompt_sha256=a['prompt_hash'],original_sha256=a['original'])
for pair in assess:
 k=pair['id'];pr=pair['primary'];row=current[k];a,b=pair['baseline'],pair['revision']
 assert row['module_or_primary']==pr and row['previous']!='MATCH_LOCAL'
 assert reg[k+'A']==a and reg[pr]==b and a['original']!=b['original']
 assert all(a[t]==b[t]for t in ['settings','width','height','model'])
 assert pair['seconds']>0 and pair['same_recorded_author_hash']
 assert all(len(g)==4 and all(0<=i<=2 for i in g)for g in pair['scores'])
 normalize=lambda v:re.findall(r'\w+',v.lower())
 assert normalize(a['prompt'])==normalize(b['prompt'].lower().replace(pair['changed'],'',1))
 for i,lang in enumerate(['id','en']):
  frag=sections[pr,lang]
  assert all(t in frag for t in [a['prompt'],a['original'],a['path'],k,pair['review'][i]])
 dest=anchors[pr]
 row.update(status='MATCH_LOCAL',delta='NEW_MATCH',case_pair=a['original']+' / '+b['original'],reason=pair['scope'],asset='rc4/case-reviews.json#'+k,sha256=digest(H/'case-reviews.json'),route_id=dest['id'],route_en=dest['en'],observations_id=pair['review'][0],observations_en=pair['review'][1],original_sha256=b['original'],prompt_sha256=b['prompt_hash'])
for k,reason in {
 'IMG004':'Ring on black, chair on grey, apple on wood and headphone on textured grey. No clean white cutout.',
 'IMG006':'A crystal is visible inside an open gift box. A corner mark of unknown origin prevents use.',
 'IMG010':'Potion rows change neck, stopper and scale in addition to hue.',
 'IMG008':'Synthetic cereal packs fail legibility. The jam image serves only the label composition exercise.',
 'IMG033':'An illustrated cross section with unreadable invented scientific labels fails teaching accuracy.',
 'IMG062':'Robot and dragon sheets vary identity or crop views. No consistent profile reference.',
 'IMG066':'Selected hamster prompts produced single poses.',
 'IMG080':'Speech panels introduce corrupt text and inconsistent protagonists.',
 'IMG083':'Light-background portraits or a bright face against dark grey fail to maintain a low-key range.',
 'IMG114':'Generated concert poster misspells the headline and contains no reliable date.',
 'IMG115':'A pre-existing slogan in a phone mockup does not establish authorship of a new quotation.',
 'IMG124':'In-focus tabletop objects sit on one plane. Focus across distinct depth planes remains unconfirmed.',
 'IMG179':'Sample pins show reflections on the metal rim. Gloss on the enamel fill is inconclusive.',
 'VID008':'A camera pan candidate closely matches non-commercial VidProM wording. Excluded.',
 'VID009':'The cafe reveal closely matches a VidProM prompt. A new commercial permission is unverified.',
 'VID023':'Abstract bokeh lacks a continuous material boundary. The lamp and smoke are representational.',
 'VID030':'The barista clip shows stirring but omits both pouring and setting down the cup.',
 'VID031':'The garage trial has unexplained garment marks and no complete sequence explaining the service.',
 'VID035':'The teapot emits steam but a distinct product feature and its operation are unverified.'
}.items():
 assert current[k]['status']!='MATCH_LOCAL'
 current[k]['reason']=reason
done=list(current.values());pending=[x for x in done if x['status']!='MATCH_LOCAL'];add=[x for x in done if x['delta']=='NEW_MATCH']
stats={prefix:dict(collections.Counter(x['status']for x in done if x['id'].startswith(prefix)))for prefix in ['IMG','VID','CMP']}
assert len({x['id']for x in pending+add})==168 and len(results)==29
assert not [x for x in pending if x['previous']=='MATCH_LOCAL']
assert [stats[k]['MATCH_LOCAL']for k in stats]==[122,16,21] and len(add)==27 and len(pending)==141
assert len(set(x['original']for x in results))==29
for name,data in [('work-orders',done),('new-matches',add),('open-orders',pending),('lessons',results)]:table(H/(name+'.csv'),data)
dump(H/'orders.json',dict(website_sha256=stamp,utc=now,previous_open=168,matched_since_rc3=len(add),current=stats,remaining=len(pending),all_orders=len(done),scope='One fixed CSV brief per ID. Draft subjects in direction files remain examples. Not a claim that archived outputs followed custom production prompts. Partial exercises, added controls and posters excluded.'))
print(stats,len(results),len(add),len(pending))
