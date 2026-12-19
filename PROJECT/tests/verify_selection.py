"""Independently compare the selected records to the pinned source tables. Local files only."""
from validate import *
import zlib,itertools
L=P('localmedia');Q=E/'acquisition'
sys.path.insert(0,str(L/'deps'))
import duckdb,yaml
cards=get(D/'curated.json');custody={v['key']:v for v in get(Q/'custody.json')};sel=get(Q/'selection.json')
db=duckdb.connect();db.execute("set threads=2;set memory_limit='500MB';set temp_directory='localmedia/tmp'")
db.execute("create view dd as select * from 'localmedia/metadata.parquet'")
assert db.execute("select count(*) from dd").fetchone()[0]==2000000
for f in sel['dataset_metadata']:assert digest(L/f['file'])==f['sha256']
dd={v['row']['image_name']:k for k,v in custody.items() if 'row' in v};assert len(dd)==232
m=db.execute("""select image_name, prompt, seed, step, cfg, sampler, width, height, part_id, epoch(timestamp)::bigint as unix_s, hash(user_name) bucket from dd where image_name in (select unnest(?))""",[list(dd)])
cols=[i[0] for i in m.description];joined={dd[r[0]]:dict(zip(cols,r)) for r in m.fetchall()}
assert len(joined)==232
vb={m['key']:m for m in get(Q/'video-probe.json')}
lines=(L/'multi.jsonl').read_text(encoding='utf-8-sig').splitlines()
video={m['video_id']:m for m in map(json.loads,lines)}
assert len(video)==len(lines)==972
gpt=P('incoming/awesome-gpt4o-images-main/cases')
log=[];comparisons=[];full=[];accepted=[]
for key,c in cards.items():
 knd=c['kind'];vv=c['assets']
 assert all(c[f][l] and c[f]['id']!=c[f]['en'] for l in ['en','id'] for f in ['note','title'])
 for i,a in enumerate(vv):
  k=a['key'];local=W/a['path']
  assert digest(local)==a['sha']
  if knd in 'SD':
   row=custody[k]['row'];assert all(v==row[f] for f,v in joined[k].items() if f!='bucket') and a['prompt']==row['prompt']
   assert all(v==row[f] for f,v in a['settings'].items())
   loc=custody[k]['source']+'#'+row['image_name'];receipt=custody[k]['acquired']
   time=datetime.datetime.fromtimestamp(row['unix_s'],datetime.timezone.utc).isoformat() if row['unix_s'] else 'unavailable'
   assert digest(R/'evidence/media/curated'/(k+'.png'))==a['original']
   qa='object boundaries, lighting or framing and observed model defects. No third-party mark or identifiable likeness selected during screening'
  elif knd=='V':
   b=vb[k];r=b['record'];assert r==video[r['video_id']] and a['prompt']==r['refined_prompt'] and b['lfs']==a['sha']
   assert len(set(b['frame_sha']))==41 and b['poster_digest']==digest(W/a['poster'])
   loc=b['source'];receipt=b['downloaded'];time='not exposed'
   qa='5 frames reviewed. Synthetic people, no voice or music. No intentional real-person identification. No individual releases supplied. Hold public likeness use'
  else:
   folder=gpt/str(int(k[1:]));meta=yaml.safe_load((folder/'case.yml').read_text(encoding='utf8'));credit=yaml.safe_load((folder/'ATTRIBUTION.yml').read_text(encoding='utf8'))
   assert json.loads(json.dumps(credit,default=str))==custody[k]['attribution'] and credit['license']=='CC-BY-4.0' and digest(folder/custody[k]['image_file'])==a['original']
   assert sha(meta['prompt'].encode())==a['prompt_hash']
   loc=a['ref'];receipt=credit['date'];time='case date only'
   qa='Reference only. Original prompt linked by locator and hash, editorial summary displayed. Image attribution and licence per ATTRIBUTION.yml'
  qual=knd=='S' or (knd=='D' and i==1) or knd=='V'
  if qual:accepted.append(k)
  full.append(a['original'])
  log.append(dict(key=k,lesson=key,counts_new_quota=qual,model=a['model'],model_version='No further checkpoint exposed',input_hash=a['prompt_hash'],path=a['path'],source=loc,original_sha256=a['original'],display_sha256=a['sha'],author=a['credit'],rights=a['license'],proof='acquisition/proof/'+a['proof'],time_in_source=time,acquisition_or_case_date=receipt,reviewer='Codex',reviewed_utc=now,review_method=qa,note_id=c['note']['id'],note_en=c['note']['en'],usage='cleared_local',public_approval='unresolved'))
 if knd in ('D','V'):
  a,b=vv;assert a['original']!=b['original'] and a['prompt']!=b['prompt']
  if knd=='D':
   u,v=joined[key+'A'],joined[key+'B'];assert all(u[q]==v[q] for q in ['seed','sampler','step','cfg','width','height','bucket'])
   fixed='same source user bucket, seed, sampler ID, steps, CFG and size. One contiguous token change ignoring case and punctuation'
  else:
   u,v=[vb[key+i]['record'] for i in 'AB']
   assert all(u[q]==v[q] for q in ['original_prompt','person','action','location','culture','is_cross_culture']) and u['pipeline']=='base' and v['pipeline']!='base'
   fixed='same original prompt, subject descriptor, action, location, resolution, fps, duration and model family. Source reports fixed pipeline configuration. Multiple attributes can change'
  comparisons.append(dict(case=key,role='matching settings' if knd=='D' else 'paired refinement',fixed=fixed,score_A=' '.join(map(str,c['scores'][0])),score_B=' '.join(map(str,c['scores'][1])),evidence_id=c['note']['id'],evidence_en=c['note']['en']))
assert len(set(full))==len(full)==316
assert len(set(x['input_hash'] for x in log if x['counts_new_quota']))==len(accepted)==269
assert len({x['note_id'] for x in log})==len({x['note_en'] for x in log})==242
enc=get(Q/'encoded.json')
near=[dict(a=a['key'],b=b['key'],distance=d) for a,b in itertools.combinations(enc,2) if (d:=sum(u!=v for u,v in zip(a['dhash'],b['dhash'])))<=6]
assert not any(z['a'] in accepted and z['b'] in accepted for z in near)
table(Q/'work-register.csv',log);table(Q/'comparisons.csv',comparisons)
dump(Q/'independent-check.json',dict(website_sha256=treeID(tree(W)),source_sha=sel['dataset_metadata'],original_hashes=len(full),new_counted_keys=accepted,unique_prompts_counted=len(accepted),near_stills_dhash_max_6=near,distinct_review_pairs=len(cards),verified_dd=len(joined),verified_mp4=len(vb),verified_gpt=10,utc=now))
print('Checked',len(full),len(accepted),len(comparisons),near)
