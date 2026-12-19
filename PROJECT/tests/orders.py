"""Match against locked PLAN rows. Keep model outcomes separate from publication consent and optional custom drafts."""
from validate import *
from html import unescape
C=E/'closure';Q=E/'acquisition';plan=R/'src/plan'
stamp=treeID(tree(W));routes=get(W/'data/routes.json');index={r['path']:r for r in rows(E/'media-rights.csv')}
assert get(E/'build_identity.json')['website_sha256']==stamp
last=E.parent/'prior-verified'
before=rows(last/'blockers.csv')
old=set(x['id']for x in before if re.fullmatch(r'(?:IMG|VID)\d{3}|CMP\d{2}',x['id']))
assert collections.Counter(k[:3]for k in old)==dict(IMG=195,VID=50,CMP=37)
pilots={k:v for k,v in get(E/'media-manifest.json')['pilot'].items() if v['countable_order']}
legacy={x['key']:x for o in get(D/'curated.json').values()for x in o['assets']}
archive={r['key']:r for r in rows(Q/'work-register.csv')};reg=legacy.copy();reg.update(get(D/'commission.json'))
traces=get(C/'custody.json');probes={r['key']:r for r in get(Q/'video-probe.json')}
studies={}
for line in (D/'portfolio.txt').read_text(encoding='utf8').splitlines():
 n,v,*lessons=line.split('|');k='VID'+n[1:] if n.startswith('V')else 'IMG'+n
 studies[k]=(reg[v],lessons)
assert len(studies)==88 and set(studies)<=old
# Negative findings survive inclusion as teaching material.
partial={
'IMG037':'The page teaches shape recognition but the ladder and frame are cropped. Require a complete printable outline.',
'IMG041':'Design direction is clear but no controlled view of a previous room was supplied to verify a redesign.',
'IMG056':'Lantern visible but insufficient evidence of illumination on the path.',
'IMG078':'A neon game scene is visible. Distinct cel shading is ambiguous and the requested robot is not identifiable.',
'IMG079':'Vector-like edges only. A raster panda does not demonstrate an editable vector character.',
'IMG080':'Sequential layout yes, sustained character and action continuity insufficient.',
'IMG087':'Bird silhouette clear. Not a portrait with a verified fictional human subject for the portrait series.',
'IMG124':'Near and middle waves visible. Haze makes sustained sharp focus across the whole scene uncertain.',
'IMG130':'High camera angle present but the cup overlaps the face and the second handle-like form undermines product geometry.',
'IMG172':'Green transmission and highlights. A glass frog could also denote a living species. Clear glass material cannot be confirmed.',
'IMG176':'Irregular stone joints visible. Relief alone does not confirm a rough surface.',
'IMG184':'Close-up with nose in frame. Does not isolate an extreme detail.',
'VID004':'Guitar in use. Cropping removes the lifestyle setting and there is no product-ad context.'}
reasons={'editing':'Missing a licensed source and a corresponding constrained edit of that same source.','multireference':'A single result cannot establish transfer from multiple preserved inputs.','data-visual':'No tied data, faithful labels and verified chart output as one set.','image-to-video':'Missing a preserved matching initial frame and recorded conditioning chain.','editing-audio':'Archive clips are silent. No matching generated soundtrack and timed result.','quality-control':'No controlled correction and retest for this particular motion defect.','education':'No matching accurate teaching sequence and reviewed result.','business':'No relevant narrative, action and accurate process representation in the licensed pool.','portrait':'No sufficiently matched subject, framing and safe likeness record for this portrait.','social':'No matched platform layout and legible content for the intended placement.','camera-motion':'No unambiguous matching camera path in the reviewed sequence.','continuity':'The available shots do not demonstrate this specific continuity relationship.'}
out=[];rights=[];used=set();special={'IMG004':'None of the inspected product cutouts retained an isolated complete object on clean white.','IMG006':'The selected robot lacked an open box.','IMG008':'Packaging text and branding were not sufficiently reliable.','IMG013':'A coloured contact sheet did not establish a brand palette system.','IMG032':'Decorative geometry without a verifiable construction sequence.','IMG051':'','IMG091':'Watermark and inadequate use evidence.','IMG098':'The synthetic label is visibly garbled.','IMG120':'The refrigerator render lacked a feature-card layout.','IMG144':'A landscape with no readable annotation.','IMG171':'The metal cube did not show convincing brush direction.'}
plans=[rows(plan/(n+'.csv')) for n in ['IMAGE_200_WORK_ORDERS','VIDEO_50_WORK_ORDERS','BEFORE_AFTER_50_CASES']]
for a in plans[0]+plans[1]:
 k=a['id'];m=a['module'];v=k.startswith('V');brief=a['distinct_brief_en']
 reason=special.get(k,reasons.get(a['category'],'No eligible match across subject, format, legibility and documented controls.'))
 row=dict(id=k,brief=brief,module_or_primary=m,previous='OPEN' if k in old else 'MATCH_LOCAL',status='OPEN',reason=reason,asset='',sha256='',route_id='',route_en='',website_sha256=stamp)
 if k in pilots:
  pilot=pilots[k];path='assets/media/images/'+k+'.webp'
  assert digest(R/pilot['path'])==pilot['sha256'] and digest(W/path)==index[path]['sha256']
  assert all(pilot['args']['prompt'] in unescape((W/routes[k][l]).read_text(encoding='utf8'))for l in ['en','id'])
  row.update(status='MATCH_LOCAL',asset=path,sha256=digest(W/path),reason=pilot['review'],route_id=routes[k]['id'],route_en=routes[k]['en'])
  used.add(pilot['sha256'])
 elif k in studies:
  x,p=studies[k];oc=x['key'];u=x['path'];file=W/u;oldrow=archive.get(oc)
  assert x['original'] not in used and bool(x['prompt'].strip()) and x['prompt_hash']==sha(x['prompt'].encode())
  used.add(x['original'])
  assert index[u]['status']=='cleared_local' and digest(file)==index[u]['sha256'] and (R/index[u]['reference']).is_file()
  if oldrow:
   assert oldrow['counts_new_quota']=='True' and oldrow['original_sha256']==x['original'] and oldrow['display_sha256']==digest(file)
   location=oldrow['source'];time=oldrow['time_in_source'];acq=oldrow['acquisition_or_case_date']
  else:
   receipt=traces[k];location=receipt['source'];time=datetime.datetime.fromtimestamp(receipt['row']['unix_s'],datetime.timezone.utc).isoformat();acq=receipt['acquired']
   assert digest(E.parent/'media/commission'/(k+'.png'))==x['original']
  if v:
   probe=probes[oc];ff=probe['ffprobe'];assert len(ff['streams'])==1 and ff['streams'][0]['codec_name']=='h264' and probe['lfs']==digest(file)
   assert (W/x['poster']).is_file()
  site=routes['video' if v else 'image'];anchor='proof-'+k
  for j,l in enumerate(['id','en']):
   doc=unescape((W/site[l]).read_text(encoding='utf8'))
   frag=doc.split('id="'+anchor+'"',1)[1].split('<details class="pf-piece"',1)[0]
   assert all(q in frag for q in [p[j],p[2+j],p[4+j],x['prompt'],x['original'],'data-module="'+m+'"'])
   assert 'workbench' in doc and k in doc and ('portfolio.js' in doc)
   assert 'proof-' in (W/routes[m][l]).read_text(encoding='utf8')
  row.update(status='PARTIAL' if k in partial else 'MATCH_LOCAL',asset=u,sha256=digest(file),reason=partial.get(k,p[3]),route_id=site['id']+'#'+anchor,route_en=site['en']+'#'+anchor)
  rights.append(dict(id=k,source_key=oc,brief=brief,match=row['status'],provider=x['credit'],model=x['model'],further_version='not exposed',input='text only per dataset schema',source=location,member=x['file'],time_as_recorded=time,receipt=acq,prompt=x['prompt'],prompt_sha256=x['prompt_hash'],parameters=json.dumps(x.get('settings',x.get('pipeline'))),dimensions=str(x['width'])+'x'+str(x['height']),duration_sec=ff['format']['duration']if v else '',sound='silent'if v else '',poster=x.get('poster','')if v else '',original_sha256=x['original'],displayed=u,displayed_sha256=digest(file),terms=x['license'],evidence=index[u]['reference'],derivative='unchanged MP4' if v else 'WebP, full size',attribution=x['credit'],third_party='No separate likeness clearance. Do not imply real identity or location.' if v else 'Educational study only. No trademark, publicity or endorsement approval inferred. Treat generated lettering as unreliable.',reviewer='Codex internal visual inspection',utc=now,public_permission='WITHHELD',observation_id=p[2],observation_en=p[3],exercise_id=p[4],exercise_en=p[5],website_sha256=stamp))
 out.append(row)
assert len(used)==93 and len(rights)==88
for a in plans[2]:
 k=a['case_id'];j=int(k[3:]);primary=a['primary_work_order'];pilot=k not in old
 assert pilot==(j<=3 or j>40)
 note='See case-results.json for held controls, two versions, scores and limitations.' if pilot else 'No controlled pair matched to '+primary+'. Separate archive pairs do not substitute for this comparison.'
 if k=='CMP18':note='Two outcomes and an internal rubric. Straw and red backdrop changed together. The archive cannot establish an intentionally isolated intervention. Keep the case open.'
 out.append(dict(id=k,brief=a['brief'],module_or_primary=primary,previous='MATCH_LOCAL' if pilot else 'OPEN',status='MATCH_LOCAL' if pilot else 'PARTIAL' if k=='CMP18' else 'OPEN',reason=note,asset='case-results.json#'+k if pilot or j==18 else '',sha256='',route_id='',route_en='',website_sha256=stamp))
assert len(out)==len(set(r['id']for r in out))==300
table(C/'work-orders.csv',out);table(C/'study-rights.csv',rights)
table(C/'open-orders.csv',[x for x in out if x['status']!='MATCH_LOCAL'])
stats={g:dict(collections.Counter(r['status']for r in out if r['id'].startswith(g)))for g in ['IMG','VID','CMP']}
print(stats)
dump(C/'orders.json',dict(website_sha256=stamp,utc=now,previous_open=len(old),current=stats,remaining=sum(r['status']!='MATCH_LOCAL'for r in out),distinct_study_originals=len(used),all_orders=len(out),scope='Matches are local reviews of individual PLAN briefs. Does not imply publication authority, successful reproduction, or completion of a later custom draft. Partial items do not count.'))
