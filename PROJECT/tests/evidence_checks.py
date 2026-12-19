"""Check the acquisition and review trail without contacting the original data providers."""
from validate import *
Q=E/'acquisition';CB=E/'curated-browser'
def audit_media(identity,routes,media):
 curated=get(D/'curated.json');assets={v['key']:v for c in curated.values() for v in c['assets']}
 independent=get(Q/'independent-check.json')
 assert independent['website_sha256']==identity
 assert len(curated)==242 and len(assets)==316 and all(k in routes for k in curated)
 assert collections.Counter(k[0] for k in curated)=={'S':158,'V':37,'D':37,'G':10}
 assert len(rows(Q/'members.csv'))==1191 and len(rows(Q/'gpt.csv'))==100 and len(rows(Q/'ofox.csv'))==478
 assert sum(i['members'] for i in get(Q/'supplemental-inputs.json'))==1191
 assert len(rows(E/'genmedia-symbols.csv'))==61 and len(rows(E/'priority-outcomes.csv'))==32
 assert len(rows(Q/'comparisons.csv'))==74 and len(rows(Q/'work-register.csv'))==len(assets)
 assert {i['key'] for i in rows(Q/'work-register.csv') if i['counts_new_quota']=='True'}==set(independent['new_counted_keys'])
 assert all(r['status']=='cleared_local' and digest(W/r['path'])==r['sha256'] for r in rows(E/'media-rights.csv'))
 assert {r['path'] for r in rows(Q/'rights.csv')}=={'archive/'+p for p in tree(W/'archive')}
 source={m['key']:m for m in get(Q/'custody.json')}
 for x in rows(Q/'originals.csv'):assert digest(R/x['file'])==x['sha256']==assets[x['key']]['original']
 for x in get(Q/'video-probe.json'):
  s=x['ffprobe']['streams'];assert len(s)==1 and s[0]['codec_name']=='h264' and int(s[0]['nb_frames'])==41
  assert len(set(x['frame_sha']))==41 and x['lfs']==assets[x['key']]['sha'] and x['record']['refined_prompt']==assets[x['key']]['prompt']
 for k,c in curated.items():
  for a in c['assets']:
   if k[0] in 'DS':assert source[a['key']]['row']['prompt']==a['prompt']
   if k[0]!='G':assert sha(a['prompt'].encode())==a['prompt_hash']
   assert digest(W/a['path'])==a['sha']
  if k[0]=='D':assert c['assets'][0]['settings']==c['assets'][1]['settings']
 assert len({x['original'] for x in assets.values()})==316
 quota=[k for k in assets if k.startswith(('S','V')) or k[0]=='D' and k[-1]=='B']
 assert set(quota)==set(independent['new_counted_keys']) and len({assets[k]['prompt_hash'] for k in quota})==269
 pilot,pages,video,replay=[get(CB/(n+'.json')) for n in ['pilot','pages','video','replay']]
 assert all(not t['external'] and not t['errors'] and t['website_sha256']==identity for t in [pilot,pages,video,replay])
 assert len(pages['checks'])==484 and len(pages['axe'])==18 and not any(x['issues'] for x in pages['axe'])
 assert {(u['key'],u['language']) for u in pages['checks']}=={(k,l) for k in curated for l in ('id','en')}
 assert all(x['preload_mp4_count']==0 and len(x['decoded'])==len(x['copy_hashes']) for x in pages['checks'])
 assert len(pages['journeys'])==16 and len(pilot['playback'])==4
 assert {x['key'] for x in video['playback']}=={k for k in assets if k[0]=='V'}=={x['key'] for x in video['range_tests']}
 assert media['archive_generated_video']==len(video['playback'])==74 and media['generated_video']==media['field_generated_video']+media['rc4_generated_video']+len(video['playback'])==88
 assert all(x['ended'] and x['frames']>=41 and x['initial_requests_mp4']==0 for x in video['playback'])
 rerun={x['key'][:3] for x in video['playback'] if x['dropped'] or x['frames']!=41}
 assert {x['key'] for x in replay['playback']}=={k+i for k in rerun for i in 'AB'}
 assert all(x['ended'] and x['frames']==41 and not x['dropped'] for x in replay['playback'])
 review=get(E/'project-review/results.json')
 assert review['website_sha256']==identity and len(review['checks'])==40 and not review['errors']
 assert all(r['passed'] and digest(E/'project-review'/r['image'])==r['sha'] for r in review['checks'])
 assert (E/'project-review/review.md').is_file()
 assert sum(v['enabled'] for v in get(F/'focus-projects.json'))==134
 assert media['generated_video']>=50 and sum(k[0]!='V' for k in quota)+sum(m['countable_order'] for m in media['pilot'].values())>=200
 studies=rows(E/'closure/study-rights.csv')
 added=[r for r in studies if r['source_key'].startswith('IMG')]
 assert len(added)==46 and len(set([r['prompt_sha256']for r in added]+[assets[k]['prompt_hash']for k in quota]))==315
 assert not {m['original_sha256']for m in added}&{a['original']for a in assets.values()}
 v=E/'final-review';settled=get(v/'orders.json');field=get(D/'fieldwork.json')
 assert settled['website_sha256']==identity and settled['remaining']==168 and media['field_generated_video']==6
 entries=[x for k,x in field.items()if not k.startswith('CMP')]
 assert len(entries)==len({m['original']for m in entries})==len({(m['prompt_hash'],m.get('input_sha256',''))for m in entries})==38
 assert not {m['original']for m in entries}&({m['original_sha256']for m in added}|{a['original']for a in assets.values()})
 replays=get(v/'normal-playback.json')
 assert not replays['errors']and len(replays['checks'])==6 and replays['website_sha256']==identity
 assert all(r['result']['frames']==r['full_decode'] and r['result']['ended'] and r['result']['dropped']==0 and r['result']['rate']==1 for r in replays['checks'])
 h=E/'rc4'
 settled=get(h/'orders.json');current=rows(h/'lessons.csv')
 offline=get(h/'offline-check.json');normal=get(h/'normal-playback.json')
 assert all(i['website_sha256']==identity for i in (settled,offline,normal))
 assert settled['matched_since_rc3']==27 and settled['remaining']==141 and len(rows(h/'work-orders.csv'))==300
 assert len(current)==29 and len({x['original'] for x in current})==29
 assert sum(i['id'].startswith('IMG')for i in current)==21 and media['rc4_generated_video']==8
 assert len(normal['checks'])==8 and not normal['errors']
 assert sum(r['result']['frames'] for r in normal['checks'])==587
 assert all(r['result']['rate']==1 and r['result']['ended'] and not r['result']['dropped'] and r['result']['frames']==r['full_decode'] for r in normal['checks'])
 assert offline['old_verified']==860 and offline['new_verified']==42 and offline['visual_comparisons']==20821
 assert len(offline['flags'])==len(get(h/'flag-review.json')['flags'])==8
 original=offline['distinct_originals']
 assert len({x['original'] for x in original})==34 and len({x['web'] for x in original})==34
 assert not {x['original']for x in original}&({a['original']for a in assets.values()}|{m['original_sha256']for m in added}|{m['original']for m in entries})
 assert all(digest(W/x['path'])==x['web'] and (R/x['proof']).is_file()for x in original)
 assert len(rows(h/'rights.csv'))==42 and len(rows(h/'rights-review.csv'))==34
 assert len(rows(h/'routing.csv'))==168 and len(rows(h/'reviewed-routing.csv'))==168
 assert len(rows(h/'trial-ledger.csv'))==get(h/'acquisition.json')['total_trials']==227
 summary=dict(website_sha256=identity,original_assignments=settled['current'],images=dict(pilots=5,solo=158,controlled_second_outputs=37,additional_study_outputs=46,rc3_study_outputs=32,rc4_study_outputs=21,counted=299,excluded_from_count=dict(pilot_drafts=3,archive_comparators=37,reference_only=10,rc3_new_baselines=2,rc3_input_panels=5,rc4_new_baselines=5)),video=dict(generated=88,archive=74,additional=14,paired_briefs=37,silent=88,screen_captures_excluded=2),comparisons=dict(original=21,archive_image=37,archive_motion=37),unfulfilled_specific_original_assignments=dict(IMG=78,VID=34,CMP=29),scope='Study collection counts include diagnostics not credited to individual IDs. Controlled comparisons use actual paired outputs and the disclosed retrospective rubric.',distinct_prior_prompt_hashes_counted=315,rc3_distinct_input_prompt_pairs=len(entries),rc4_studies=len(current),public_release=False)
 dump(Q/'totals.json',summary)
def extend(cases,identity,routes):
 controlled={r['case']:r for r in rows(Q/'comparisons.csv')}
 for k,c in get(D/'curated.json').items():
  if k not in controlled:continue
  v=k[0]=='V';a,b=c['assets'];item=controlled[k]
  assert a['prompt_hash']!=b['prompt_hash'] and a['original']!=b['original']
  result=dict(case_id=k,primary_work_order='Acquired '+k,original_assignment=False,domain='video' if v else 'image',pair_present=True,comparable=True,reviewer='Codex internal visual review',review_date=now,build=identity,route=routes[k],intent=c['title'],before=a,after=b,delta=c.get('change',b.get('pipeline')),controls=item['fixed'],rubric=['action','continuity','framing','location cues'] if v else ['subject','shape integrity','readability','target fit'],scale='0 absent, 1 major issue, 2 partial, 3 minor issue, 4 clear',scores=c['scores'],review=c['note'],limitation='Silent, unconfirmed per-clip seed, paired prompts with multiple changes. No cultural or causal inference.' if v else 'Retrospective matched comparison. Order is pedagogical. Exact checkpoint and execution order unknown.',replicate='Inspect originals via acquisition/work-register.csv. Compare at equal size, score individually, check exact prompt strings and settings. Use frames 1,11,21,31,41 on motion pairs. No new generation implied.')
  cases.append(result)
 assert len(cases)==124 and sum(x['comparable'] for x in cases)==95 and sum(x['comparable'] for x in cases if x['case_id'][0]!='V')==58
