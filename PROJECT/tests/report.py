"""Review notes and gate decisions for this exact build only. Read-only with respect to website/."""
from validate import *
from collections import Counter,defaultdict
base=R/'evidence/browser';pr=E/'browser';plan=R/'src/plan';public=W/'data/pro'
build=get(E/'build_identity.json')
identity=build['website_sha256']
assert identity=='13bb434d4f3b1e04c1a0581d9d13410484b282f585b7e71985a134ed3242c77b'
from evidence_checks import extend,audit_media
routes=get(W/'data/routes.json');modules=get(public/'modules.json');projects=get(public/'projects.json')
media=get(E/'media-manifest.json');orders=[k for k,o in media['pilot'].items() if o['countable_order']]
results=get(F/'projects.json');reg=get(E/'baseline-regression.json')
q=rows(plan/'ACCEPTANCE_GATES.csv');old=rows(R/'tests/QA_GATES.csv')
b={p.stem:get(p) for p in base.glob('*.json')};t={p.stem:get(p) for p in pr.glob('*.json')}
static=get(R/'evidence/static-results.json')
runs=get(D/'recordings.json')['runs']
learn=get(E/'learners/results.json')
delta=get(E/'revision.json')
def context():
 scope=E/'closure'
 for f in ['pages','portfolio-qa','orders','semantic','six']:
  assert get(scope/(f+'.json'))['website_sha256']==identity
 assert get(scope/'six.json')['members']==5560
 assert len(rows(scope/'member-review.csv'))==5560 and len(rows(scope/'span-crosswalk.csv'))==97140
 assert get(scope/'semantic.json')['localized']['OPEN']==11613
 v3=E/'final-review'
 for doc in ('orders.json','normal-playback.json','locale.json'):
  assert get(v3/doc)['website_sha256']==identity
 assert get(v3/'orders.json')['matched_since_rc2']==39 and len(rows(v3/'work-orders.csv'))==300 and len(rows(v3/'open-orders.csv'))==168
 assert len(rows(v3/'new-matches.csv'))==39 and len(rows(v3/'rights.csv'))==51
 assert get(v3/'locale.json')['after']==10467 and len(rows(v3/'localized-open.csv'))==10467
 assert get(v3/'locale.json')['resolved']==1146
 off=get(v3/'offline-check.json')
 assert off['website_sha256']==identity and off['existing_images']==293 and off['new_images']==34 and off['comparisons']==10523 and not off['flags']
 h=E/'rc4'
 for name in ['accessibility','locale','acquisition','orders','flag-review']:
  assert get(h/(name+'.json'))['website_sha256']==identity
 assert len(rows(h/'open-orders.csv'))==141 and len(rows(h/'new-matches.csv'))==27
 assert get(h/'locale.json')['resolved']==1053 and len(rows(h/'localized-open.csv'))==9414
 a4=get(h/'accessibility.json')
 assert not a4['errors'] and len(a4['checks'])==58 and sum(len(x['focus_names'])for x in a4['checks'])==48
 assert {(x['entry'],x['language']) for x in a4['checks']}=={(x['entry'],l) for x in rows(h/'lessons.csv')for l in ('id','en')}
 perf0=get(scope/'portfolio-qa.json')
 assert len(perf0['seen'])==310 and len(perf0['playback'])==38 and len(perf0['axe'])==34 and not perf0['errors'] and not any(r['violations']for r in perf0['axe'])
 assert len(rows(scope/'work-orders.csv'))==300 and len(rows(scope/'open-orders.csv'))==207
 assert len(rows(scope/'study-rights.csv'))==88 and len(rows(scope/'production-rights.csv'))==46
 assert get(scope/'pages.json')['canonical_pages']==1730 and not get(scope/'pages.json')['broken']
 assert len(rows(scope/'clean-urls.csv'))==1730

 from production_queue import audit
 audit();audit_media(identity,routes,media)
 z2=E/'recovery'
 reviews={v:get(z2/(v+'.json')) for v in ('limits','release-rights','source-review','locale-extra','locale-stats','decisions','accessible','review-signatures')}
 assert all(x['website_sha256']==identity for x in reviews.values())
 for name,hash0 in reviews['review-signatures']['items'].items():assert digest(E/name)==hash0,name
 assert reviews['review-signatures']['reviewer']=='Codex' and (z2/'visual-signoff.md').is_file()
 assert len(reviews['decisions']['opened'])==72 and len(reviews['decisions']['states'])==4 and reviews['decisions']['no_js_locales']==2
 assert reviews['source-review']['english_topics']==134 and reviews['source-review']['localized_unit_queue']==11757
 assert reviews['release-rights']['resolved_local_evidence']==902 and not reviews['release-rights']['unresolved']
 assert reviews['locale-stats']['pages']==1730 and reviews['locale-stats']['keys']==15579
 assert reviews['locale-extra']['field_count']==618 and reviews['locale-extra']['additional_edits']==25 and reviews['locale-extra']['dispositions']==600 and not reviews['locale-extra']['unclassified']
 assert len(reviews['accessible']['checks'])==18 and len(reviews['accessible']['print'])==14 and not reviews['accessible']['errors']
 lim=reviews['limits']
 assert len(lim['profiles'])==2 and all(x['passed'] for x in lim['profiles']) and lim['total_bytes']==build['bytes'] and lim['files']==build['files']
 assert len(lim['pages'])==18 and all(i['preplay_mp4']==0 for i in lim['pages']) and len(lim['mp4'])==90
 assert {f['path']:f['sha256']for f in rows(z2/'deployment-files.csv')}==tree(W)
 verified=get(z2/'verified-legacy.json')
 assert len(verified['files'])==4 and all(v['matched'] and v['observed']==v['expected']for v in verified['files']) and verified['verified_member_rows']==1410
 assert verified['source_manifest']==digest(E.parent/'source/INPUT_SHA256.txt')
 assert len(delta['inputs'])==8 and not delta['removed'] and delta['website_sha256']==identity
 follow=get(E/'learners/contrast-followup.json')['log']
 assert len(follow)==34 and min(x['contrast'] for x in follow)>=4.5 and all(x['passed'] for x in follow)
 commands=get(F/'command-log.json')
 assert commands['website_sha256']==identity and len(commands['runs'])==76 and all(x['code']==0 for x in commands['runs'])
 assert len({x['name'] for x in commands['runs']})==76
 assert reg['checked_public_texts']==2461
 z=E/'parity'
 for key in ('sources','counts','census','labels','actions','controls','touch','keyboard'):
  assert get(z/(key+'.json'))['website_sha256']==identity,key
 data=get(z/'counts.json')
 assert data['blocks']==2088 and data['records']==444 and data['variables']==309 and not data['variable_differences'] and not data['intent_differences']
 assert data['code']==16 and data['extension']==712 and data['counts']['table']==94 and data['counts']['math']==3 and data['matched_answers']==38
 assert len(rows(z/'numerals.csv'))==444 and len(rows(z/'changes.csv'))==464
 assert len(rows(z/'verified-files.csv'))==5560 and len(rows(z/'dair.csv'))==1099
 c=get(z/'controls.json');touch=get(z/'touch.json');labels=get(z/'labels.json')
 assert not c['errors'] and c['totals']['pages']==282 and c['totals']['targets']==15612
 assert not any(c['totals'][k] for k in ['names','absent','unlabeled','noHeader','positiveTabs','motion','overflow'])
 assert len(touch['states'])==c['totals']['risks']==32 and all(r['ok'] for r in touch['states'])
 assert not labels['unresolved'] and len(rows(z/'silent-description.csv'))==148
 census=get(z/'census.json');assert census['pages']==1730 and len(census['button_inventory'])==32 and census['totals']['tables']==338
 actions=get(z/'actions.json');assert len(actions['checks'])==170 and not actions['errors'] and len(actions['dialogs'])==2
 assert sum('copy' in x for x in actions['checks'])==130 and sum('grade' in x for x in actions['checks'])==150 and sum('exercise' in x for x in actions['checks'])==80
 chart=get(E/'teaching/figure-contrast.json')
 assert chart['website_sha256']==identity and len(chart['measurements'])==20 and min(x['contrast'] for x in chart['measurements'])>=4.5
 assert len(learn['tests'])==168 and not learn['errors'] and all(r['passed'] for r in learn['tests'])
 assert len(learn['accessibility'])==24 and all(not r['issues'] for r in learn['accessibility'])
 for loc in ['id','en']:
  for theme in ['light','dark']:
   subset=[x for x in learn['tests'] if x['lang']==loc and x['theme']==theme]
   assert len(subset)==42 and {s for x in subset for s in x['exercises']}=={'VD%03d'%i for i in range(1,163)}
 assert len(runs)==41 and len(rows(E/'response-review.csv'))==82
 for r in rows(E/'response-review.csv'):
  assert r['equal']=='True' and digest(E/r['run'])==r['run_sha'] and digest(E/r['repeat'])==r['repeat_sha']
  assert r['output_sha']==runs[r['key']][r['variant']]['text_sha256']
 assert len(rows(E/'english-corrections.csv'))==99 and len(rows(E/'genmedia-recheck.csv'))==1410
 assert len(rows(E/'nano-assets.csv'))==1295 and len(rows(E/'nano-decisions.csv'))==773
 assert len(rows(E/'notebook-evaluations.csv'))==1078 and len(rows(E/'notebook-review.csv'))==41
 assert len(rows(E/'skill-decisions.csv'))==20 and len(rows(E/'skill-reference-review.csv'))==464
 assert static['results']['ENG02'][0]['detail']['checked_unique_pairs']==5574
 assert static['total_bytes']==build['bytes']==148014708 and build['files']==3136
 assert len(b)==8 and sum(len(d['checks']) for d in b.values())==339
 assert treeID(tree(W))==identity==build['clean_sha256']
 assert not static['errors'] and len(routes)==865 and len(projects)==20 and len(modules)==40
 assert set(orders)==set(k for k in routes if k.startswith('IMG'))=={'IMG001','IMG002','IMG003','IMG133','IMG134'}
 assert len(set(media['pilot'][k]['sha256'] for k in orders))==5 and not any(k.startswith('VID') for k in routes)
 perf=b['performance']['measurements'];assert len(perf['runs'])==3 and 0<perf['median_lcp_ms']<=2500 and perf['median_cls']<=.1 and all(x['transfer']<=600000 for x in perf['runs'])
 assert [r['data']['frames'] for r in t['extras']['checks'] if r['name'].startswith('video-')]==[209,203]
 assert len(q)==40 and len(old)==60
 assert all(not x['lost'] for x in get(F/'anchors.json')) and len(get(F/'anchors.json'))==1040
 assert all(r['passed'] for p in [F/'focus-projects.json',E/'performance/requests.json'] for r in get(p))
 assert all(x['passed'] for d in t.values() for x in d['checks']) and not any(d.get('errors') for d in t.values())
 assert sum(len(d['checks']) for d in t.values())==312
 assert all(x['pass'] for d in b.values() for x in d['checks']) and not any(d.get('external_requests') or d.get('normal_console_errors') for d in b.values())
 assert all(c['pass'] for c in json.loads((F/'legacy-models.json').read_text(encoding='utf-8-sig')))
 assert len(rows(E/'source-member-ledger.csv'))==5560
 assert len(rows(E/'media-rights.csv'))==902
 assert len(rows(E/'priority.csv'))==32
 assert '5560 members' in (F/'verify.txt').read_text()
 dump(E/'performance/home.json',b['performance'])
 dump(E/'deployment/local.json',dict(public='website/',files=build['files'],bytes=build['bytes'],largest=build['largest'],engines=b['engines']['browser_versions'],range=reg['range'],errors404=[x for x in b['engines']['checks'] if x['gate']=='ENG09'],indexing=(W/'robots.txt').read_text(),host_authorized=False,remote_requests='none made to deploy or smoke-test',constraints='3,136 files, largest 6,551,222 bytes. Static root with nested directory indexes, 404 rewrites retaining HTTP status and MP4 partial responses required. See closure/pages.json for a local compatibility and rollback test. Cloudflare Pages is proposed, no account authorized.'))
 table(E/'translation-review.csv',[dict(key=k,path_id=v['id'],path_en=v['en'],id_sha256=digest(W/v['id']),en_sha256=digest(W/v['en']),structure='paired, lang and hreflang checked by tests/static.py',reviewer='Codex automated checks',semantic_review='BLOCKED pending full human language review') for k,v in routes.items()])
def review():
 projects_qa=[]
 for k,p in projects.items():
  target=R/'projects'/k
  shots=sorted('evidence/final/browser/'+x.name for x in pr.glob(k+'-*.jpg'))
  demos=[r for r in t['demos']['checks'] if r['key']==k];focus=[r for r in get(F/'focus-projects.json') if r['key']==k];copies=[r for r in t['copy']['checks'] if r['key']==k]
  assert len(demos)==4 and len(focus)==len(copies)==2 and len(shots)==4 and results[k]['passed']
  assert p['sha256']==digest(W/('downloads/'+k+'.zip'))==results[k]['sha256']
  with zipfile.ZipFile(W/('downloads/'+k+'.zip')) as z:
   assert set(z.namelist())==set(tree(target))
   assert {'PRD.md','README.md','brainstorming.md','EXECUTE.md','QA.md','test.py','CHANGELOG.md'}<=set(z.namelist())
   assert all(z.read(f)==(target/f).read_bytes() for f in z.namelist())
  projects_qa.append(dict(key=k,goal=p['aim'],routes=routes[k],archive='website/downloads/'+k+'.zip',screenshots=shots,isolated=results[k],acceptance='src/project_test.py probe branch '+k[2:],demos=demos,focus=focus,copy_and_download=copies,files=tree(target),review='Codex mobile ID dark screenshot and test review. No live services or independent user testing.'))
 dump(F/'project-qa.json',projects_qa)
 pending={r['corresponding_case_id']:r for r in rows(E/'production-queue.csv') if r['corresponding_case_id']}
 cases=[]
 for spec in rows(plan/'BEFORE_AFTER_50_CASES.csv'):
  c=spec['case_id'];n=int(c[3:]);k=spec['primary_work_order']
  result=dict(**spec,pair_present=False,comparable=False,reviewer='Codex internal',review_date=now,build=identity,limitation='No actual pair available')
  if n<=3:
   a,z=[media['pilot'][j] for j in (k+'-before',k)]
   equal=(a['width'],a['height'])==(z['width'],z['height'])
   assert a['sha256']!=z['sha256'] and z['args']['prompt'].startswith(a['args']['prompt']) and a['provider']==z['provider']
   def still(row):return {f:row[f] for f in ('path','sha256','width','height','review','args','provider','input','model_version_seed','receipt')}
   result.update(pair_present=True,comparable=equal,route=routes[k],before=still(a),after=still(z),controls='Same prompt prefix, same tool, automatic settings, opaque background, no image input. No version or seed exposed.',delta=z['args']['prompt'][len(a['args']['prompt']):].strip(),rubric=['intent','absence of distracting artifacts','clarity','brief-specific criterion'],scale='0 absent, 1 major defect, 2 partial, 3 minor defect, 4 meets observed criterion. Single-pair qualitative assessment.',criterion=['full silhouette and upper margin','usable left copy area','isolated wood/enamel join'][n-1],scores_a=[[3,3,4,3],[3,3,3,1],[1,3,3,1]][n-1],scores_b=[[3,3,4,4],[3,3,4,4],[4,3,4,4]][n-1],limitation=['Framing comparable. Angle approaches profile. Knob and attachment details vary.','Same 3:2 framing. The wall gives space for copy. Leaf shadows and an extra basket can compete for attention.','Same 3:2 framing. Brass rivet and wood pores visible. Full product identity unproven.'][n-1],method='Inspect both saved PNGs at equal display width. Compare the criterion before the score. A new generation can differ.')
  if n>=41:
   p=projects[k];folder=R/'projects'/k
   def version(prefix):
    files={f:digest(folder/f) for f in [prefix+'index.html',prefix+'en.html','demo.js','style.css']}
    return dict(entry='projects/'+k+'/'+prefix+'index.html',files=files,hash=treeID(files))
   a,z=version('before-'),version('')
   assert a['hash']!=z['hash'] and a['files']['before-index.html']!=z['files']['index.html']
   assert results[k]['draft'] is False and results[k]['revision'] is True
   result.update(pair_present=True,comparable=True,route=routes[k],before=a,after=z,weak=p['weak'],revised=p['prompt'],defect=p['problem'],criterion=p['aim'],controls='Same Playwright probe, Chromium, 390 × 820 and isolated contexts. Same CSS and script use the document version selector.',delta='projects/'+k+'/CHANGELOG.md',rubric='Boolean acceptance of the named behaviour and boundaries in src/project_test.py. A rejected, B accepted.',measured=results[k],method='python -B -X utf8 projects/'+k+'/test.py',limitation='Deliberate instructional implementations, not independent prompt-to-code model runs.')
  if c in pending:
   assert pending[c]['id']==k and not result['pair_present']
   result.update(proposed_only=pending[c],limitation='No verified controlled pair matched to this brief. A single result is insufficient. See rc4/work-orders.csv for individual evidence.')
   if c=='CMP18':
    a=get(D/'curated.json')['S017']['assets'][0];b0=get(D/'commission.json')['018-B']
    assert a['settings']==b0['settings'] and a['original']!=b0['original'] and a['model']==b0['model']
    result['legacy_diagnostic']=dict(pair_present=True,comparable=False,before=a,after=b0,route={l:p+'#proof-IMG018'for l,p in routes['image'].items()},scores_a=[2,2,2,0],scores_b=[2,1,2,1],rubric=['ad intent','shape integrity','clarity','straw and red background'],scale='0 absent, 1 partial, 2 clear. Internal visual observations.',controls=get(E/'closure/candidate-check.json')['CMP18'],delta='Straw and red backdrop requested together. Straw appeared and backdrop remained grey. Rerun A with each change alone to isolate effects.',limitation='Real pair. The two requested changes are confounded and experimental intent is unavailable. Exclude from controlled quota.')
  if c in {'CMP21','CMP24','CMP25'} or c in get(D/'edition4-pairs.json'):
   y=next(d for d in get(E/'final-review/case-reviews.json')+get(E/'rc4/case-reviews.json') if d['id']==c)
   assert not result['pair_present'] and y['primary']==k and y['baseline']['original']!=y['revision']['original']
   assert y['baseline']['settings']==y['revision']['settings'] and y['seconds']>0
   route=next(v for v in rows(E/'rc4/work-orders.csv')if v['id']==c)
   assert route['status']=='MATCH_LOCAL' and route['delta']==('NEW_MATCH' if c in get(D/'edition4-pairs.json')else 'RECHECKED')
   result.pop('proposed_only',None)
   result.update(pair_present=True,comparable=True,before=y['baseline'],after=y['revision'],criterion=y['review'],controls=y['revision']['settings'],delta=y['changed'],method='Internal retrospective observation. Paired by user hash, seed, dimensions, steps, sampler and cfg. Distinct, chronological outputs with one additional instruction. Experimenter intent unrecorded.',rubric=['task fit','form integrity','legibility','editorial constraint'],scores_a=y['scores'][0],scores_b=y['scores'][1],scale=y['scale'],limitation=y['scope'],route={l:route['route_'+l] for l in ('en','id')})
  cases.append(result)
 assert sum(x['pair_present'] for x in cases)==21 and sum(x['comparable'] for x in cases)==21
 extend(cases,identity,routes)
 dump(E/'case-results.json',cases)
 from teacher_review import audit as review_curriculum
 studied=review_curriculum(identity)
 mlist=[]
 for k,o in modules.items():
  assert all(o[f]['id'] and o[f]['en'] for f in ('goal','prompt','weak','why','transfer','sample','title'))
  assert all('#' not in u and (W/u).is_file() for u in routes[k].values())
  assert all(all(s in (W/u).read_text() for s in ('id="exact"','id="guided"','id="transfer"','jp-grade')) for u in routes[k].values())
  mlist.append(dict(key=k,title=o['title']['id'],goal=o['goal']['id'],prompt_id=o['prompt_id'],lab=' '.join(o['lab']),project=' '.join(o['project']),chapter=o['chapter'],route_id=routes[k]['id'],route_en=routes[k]['en'],sample_origin='Editorial answer key and two captured English model text replies archived from the prior release, no external action',response_a=runs[k]['weak']['text_sha256'],response_b=runs[k]['prompt']['text_sha256'],annotation_id=runs[k]['note']['id'],annotation_en=runs[k]['note']['en'],runs='transcripts/'+k+'-weak.json | transcripts/'+k+'-prompt.json',review='Codex internal rubric review. No independent teacher or student attestation.',**studied[k]))
 table(E/'module-review.csv',mlist)
 labs=[]
 for spec in rows(plan/'PROFESSIONAL_LABS_20.csv'):
  k=spec['lab_id'];checks=[r for r in t['labs']['checks'] if r['key']==k];assert len(checks)==4
  labs.append(dict(**spec,route_id=routes[k]['id'],route_en=routes[k]['en'],passed_runs=len(checks),scope='Interaction, negative input, expected answer, export and reset',limits={17:'No shots matching the scripted storyboard',18:'Sample player in lab is a screen capture. Actual silent motion pairs in cinema.',19:'Lab uses timing tones. PA36 and PA37 add a licensed reading and controlled mixes.'}.get(int(k[-2:]),'Human curriculum review pending')))
 table(E/'lab-review.csv',labs)
 return cases

def report(sealed=False):
 context();cases=review()
 checks=defaultdict(list);path=defaultdict(list);cmd=defaultdict(list)
 for gate,items in static['results'].items():
  checks[gate].extend((x['pass'],x['check']) for x in items);path[gate].append('evidence/static-results.json');cmd[gate].append('python -B -X utf8 tests/static.py')
 for name,data in b.items():
  for row in data['checks']:
   gate=row['gate'];checks[gate].append((row['pass'],row['case']))
   path[gate].append('evidence/browser/'+name+'.json')
   cmd[gate].append('python -B -X utf8 tests/'+(name+'.py' if name in ('copy-integrity','interaction','contrast-zoom') else 'browser.py '+name))
 d={}
 def put(k,status,actual,proof,command):
  links=[s if s.startswith(('evidence/','tests-root/','src/','website/','README')) else 'evidence/final/'+s for s in proof.split()]
  links=[s.replace('tests-root/','tests/') for s in links]
  for f in links:assert (R/f).exists(),(k,f)
  d[k]=[status,actual,' | '.join(dict.fromkeys(links)),command]
 for k,items in checks.items():
  n=sum(y for y,_ in items)
  put(k,'PASS' if n==len(items) else 'FAIL',str(n)+'/'+str(len(items))+' checks. '+items[0][1]+(' (additional rows in log)' if len(items)>1 else ''),' '.join(path[k]),' | '.join(dict.fromkeys(cmd[k])))
 def hold(k,why):
  d[k][0]='BLOCKED';d[k][1]+='. '+why
 assert d['SRC01'][0]=='PASS'
 put('SRC01','PASS','4/4 complete SHA-256 matches. Three directly read. Reconstructed the branch ZIP wrapper from a pinned upstream commit, verified the entire archive hash, CRC and 1,410 file hashes.','evidence/static-results.json evidence/source/INPUT_SHA256.txt recovery/verified-legacy.json recovery/source-comparison.csv tests-root/lineage_inputs.py','python -B -X utf8 tests/lineage_inputs.py <premium> <book> <library> <pinned-zip> | python -B -X utf8 tests/static.py')
 parity='python -B -X utf8 tests/parity.py | python -B -X utf8 tests/content_review.py | Codex review of mapped examples'
 evidence='parity/review.md parity/counts.json parity/blocks.csv parity/changes.csv evidence/source/block-ledger.csv'
 assert all(d[x][0]=='PASS' for x in ('SRC05','LOC03','LOC06','A11Y05'))
 put('SRC05','PASS','2,088 indexed source blocks matched unique anchors and destinations in both languages. 38 questions with answers, 94 tables and three MathML expressions checked. Chapter title and library copy redirects reviewed against the frozen release.',evidence,parity)
 put('LOC03','PASS','444 bilingual record pairs and rendered copy variants checked against their source, including protected class adaptations. Reviewed headings and guidance. Corrected P094 and P105. Supplementary archive prompts retain exact originals with localized lessons.',evidence+' parity/copies.csv parity/extended.csv evidence/browser/copy-integrity.json',parity+' | python -B -X utf8 tests/copy-integrity.py')
 put('LOC06','PASS','309 variables, 16 program blocks and three MathML expressions checked. Output language and format checks on all 444 records with numeric differences reviewed. Restored explicit HTML in P098. Full-site prose review remains separate.',evidence+' parity/intent.csv parity/numerals.csv parity/executable.csv tests-root/locked_translation.py',parity)
 assert d['SRC07'][0]=='PASS'
 put('SRC07','PASS','1,410 file digests and lengths matched. All dispositions and reasons present, including 186 original candidates. Extended queue of 559 cross-referenced. No inference of complete semantic adoption.','genmedia-recheck.csv evidence/source/genmedia-survey.csv evidence/static-results.json priority.csv','python -B -X utf8 tests/survey_recheck.py raw | python -B -X utf8 tests/static.py')
 assert d['LOC04'][0]=='PASS'
 put('LOC04','PASS','Internal interface review in both locales. 15,579 keys on 1,730 pages. 618 field captions, 600 flagged or shared entries classified, 18 accessibility states and 14 print views. Verified fallback, offline index error and localized 404. Human course review remains separate.','evidence/static-results.json recovery/locale-review.md recovery/locale-stats.json recovery/locale-extra.json recovery/locale-dispositions.csv recovery/field-usage.csv recovery/accessible.json recovery/decisions.json recovery/review-signatures.json','python -B -X utf8 tests/locale_scan.py | python -B -X utf8 tests/locale_extra.py | python -B -X utf8 tests/accessible_review.py | Codex interface review')
 logic='python -B -X utf8 tests/control_review.py | python -B -X utf8 tests/touch_review.py | python -B -X utf8 tests/actions.py | python -B -X utf8 tests/content_review.py'
 ui='parity/controls.json parity/touch.json parity/actions.json parity/interface.md parity/labels.json parity/census.json'
 z=E/'parity';tab=get(z/'keyboard.json');use=get(z/'keyboard-work.json');scope=get(z/'keyboard-scope.json')
 assert all(r['website_sha256']==identity for r in (tab,use,scope)) and not tab['errors'] and not use['errors']
 assert scope['tested']==scope['total']==64 and not scope['missing'] and len(tab['states'])==282
 assert sum(t['reached'] for t in tab['states'])==15680 and all(t['reached']==t['count'] and not t['unconfirmed'] for t in tab['states'])
 assert len(use['states'])==12 and all(t['passed'] for t in use['states'])
 put('A11Y02','PASS','All 64 static control signatures represented. Tab reached and showed focus on all 15,680 enabled targets in 282 expanded views. Twelve keyboard journeys including dialog return, retry, video pause and caption download. Internal visual log. Does not cover every possible transient state.','parity/keyboard-scope.csv parity/keyboard.json parity/keyboard-work.json parity/interface.md tests/focus-projects.json','python -B -X utf8 tests/keyboard_trace.py | python -B -X utf8 tests/keyboard_scope.py | python -B -X utf8 tests/keyboard_work.py | Codex keyboard review')
 put('A11Y05','PASS','Touch hit checks and spacing rechecks on 32 candidates, 282 route states with reduced motion, 12 dialog Escape and focus tests, explicit close buttons and 130 localized live copy notices. Internal inspection, no assistive technology certification.',ui+' evidence/browser/engines.json',logic+' | python -B -X utf8 tests/browser.py engines')
 for k in ('LOC03','LOC04','LOC06'):
  d[k][2]+=' | evidence/final/english-corrections.csv';d[k][3]+=' | python -B -X utf8 tests/survey_recheck.py raw'
 hold('MED03','Verified local provenance. Public rights approval outstanding.')
 d['MED03'][2]+=' | evidence/final/recovery/release-rights.csv'
 val='python -B -X utf8 tests/validate.py'
 pro='python -B -X utf8 tests/pro.py '
 ex='python -B -X utf8 tests/extras.py'
 qa='python -B -X utf8 tests/projects.py'
 cont='python -B -X utf8 tests/continuity.py raw/JAGO'
 rev='Codex review of listed artifacts'
 board='node tests/comparison.cjs | node tests/boards.cjs | '+rev
 put('VIS01','PASS','11 brand files match. Shared header, type and editorial palette retained.','baseline-regression.json design-review.md',val+' | '+board)
 put('VIS02','PASS','10 current/reference comparisons across 5 widths and 2 locales.','design design-review.md',board)
 put('VIS06','PASS','Manual visual rubric signed by Codex as internal reviewer. Reviewed brand continuity, headings, focused disclosure, variable fields, gallery, comparison, practice and error routes on the named screenshots. Not an owner or independent human signoff.','design-review.md recovery/visual-signoff.md recovery/review-signatures.json recovery/views recovery/visual-0.jpg recovery/visual-1.jpg recovery/visual-2.jpg',rev+' | python -B -X utf8 tests/decisions.py')
 put('FUN15','PASS','Inventory of 32 static button families on 1,730 pages matched implementation and browser flows. Checked 170 pages with editable exports, 444 catalogue copies, 484 gallery studies and all local anchors. No service enrolment or generation promised. Excludes availability of external references.',ui+' evidence/browser/journeys.json browser/journeys.json browser/extras.json curated-browser/pages.json evidence/static-results.json tests/command-log.json',logic+' | '+pro+'journeys | '+ex)
 put('ENG01','PASS','Clean build matches every one of 3,136 files.','build_identity.json website-hashes.json',val)
 for k in ('ENG11','NEW-TECH04'):
  put(k,'PASS' if sealed else 'BLOCKED','Closed candidate re-read. Manifest, archive paths, CRC, site and evidence digests enforced again on final output by packaging command.' if sealed else 'Seal pending.','tests-root/archive.py build_identity.json tests/packaging.json','python -B -X utf8 tests/archive.py --seal')
 for i,note in enumerate(['Owner domain, host and deployment approval absent.','Public rights, brand and indexing decision absent.','Public HTTPS, 404 and Range checks cannot run without an authorized deployment.'],1):
  for k in ('PUB0'+str(i),'NEW-PUB0'+str(i)):put(k,'BLOCKED',note,'deployment/local.json README_DEPLOY.md','Authorization review. No external deployment or live probe.')
 def new(k,s,a,p,c=rev):put('NEW-'+k,{'P':'PASS','B':'BLOCKED','F':'FAIL'}[s],a,p,c)
 si='python -B -X utf8 tests/source_review.py raw | python -B -X utf8 tests/align.py raw'
 new('SRC01','P','All six source ZIP SHA-256 values and 5,560 member paths, sizes, hashes and CRCs verified against locked inputs. Education and GenMedia ZIP wrappers recovered. All 38 listed guidance files verified separately. Outer instruction ZIP is historical evidence.','closure/six.json closure/member-bytes.csv closure/guidance.csv revision.json inputs.json tests/INPUT_SHA256.txt parity/verified-files.csv','python -B -X utf8 tests/six.py brief recovered-inputs raw')
 new('SRC02','B','5,560 file records and 97,140 structural units. 536 exact file aliases. Semantic coverage unresolved beyond selected mappings.','closure/member-review.csv closure/span-crosswalk.csv closure/semantic.json source-coverage.json source-member-ledger.csv semantic-unit-ledger.csv recovery/member-comparison.csv recovery/source-review.json',si)
 new('SRC03','P','32/32 named source spans rehashed and linked to actual module, lab and study. Verified bilingual routes, both-theme lab and module evidence and separate case tests. Reopened 559 files and mapped 61 candidate symbol occurrences from 27 paths. This gate covers named priorities. Complete semantic coverage remains open under NEW-SRC02.','priority-outcomes.csv genmedia-symbols.csv priority.csv genmedia-queue.csv baseline-regression.json learners/results.json browser/labs.json curated-browser/pages.json tests/projects.json','python -B -X utf8 tests/genmedia_links.py | '+val)
 new('SRC04','B','134 English topic decisions and 36 interactive atlas exercises. 264 exact file aliases. Located counterparts for all 965 other files including 115 Arabic paths and 12 course announcements. 11,757 distinct forms rehashed. 144 narrow initial dispositions plus 1,146 verified pointers, navigation, labels and availability notices. 1,053 further heading digests reviewed by topic. 9,414 unresolved.','rc4/localized.csv rc4/locale.json final-review/localized.csv final-review/locale.json alignment.json recovery/localized-pages.csv recovery/topic-review.csv recovery/localized-queue.csv closure/localized-units.csv closure/semantic.json recovery/source-review.json recovery/decisions.json dair-locales.csv parity/sources.json parity/dair.csv parity/dair-units.csv parity/review.md','python -B -X utf8 tests/source_delta.py raw')
 new('SRC05','P','41 notebooks and 1,078 cells evaluated by static parsing, chapter and exercise role, provider-specific differences and target mapping. 316 distinct source hashes plus 762 exact aliases. No source execution or claim of human sign-off.','notebook-review.json notebook-review.csv notebook-evaluations.csv notebooks.csv','python -B -X utf8 tests/notebook_review.py raw | '+rev)
 new('SRC06','P','20 skill definitions and all 444 associated files reviewed by procedure, reference family, static locators and rights. Two definitions without local licence held for text reuse. 45 embedded components excluded. Internal supplied-file review only.','skill-review.json skill-scope.csv skill-decisions.csv skill-reference-review.csv skill-component-holds.csv','python -B -X utf8 tests/skill_review.py raw | '+rev)
 new('SRC07','P','141 English Nano sections plus 21 additional topics, 773 localized spans and 1,295 asset references. Nano assets held. 162 original bilingual exercises verified across two themes.','nano-summary.json nano-review.csv nano-decisions.csv nano-assets.csv learners/results.json media-rights.csv','python -B -X utf8 tests/lineage.py raw | python -B -X utf8 tests/learners.py | '+rev)
 new('BASE01','P','25 chapters, 444 source locks, 14 legacy labs, 5 previous modes plus 2, 97 terms. 8 canonical data files identical.','baseline-regression.json evidence/static-results.json tests/legacy-models.json',val+' | node tests/model-tests.cjs')
 new('BASE02','P','1,040 routes and 15,356 original HTML IDs retained. 865 pairs in current build.','tests/anchors.json baseline-regression.json evidence/static-results.json',cont+' | '+val)
 new('BASE03','P','GM099 private text hash retained. 0 private matches in 2,461 public texts including downloads.','baseline-regression.json evidence/static-results.json evidence/browser/copy-integrity.json',val+' | python -B -X utf8 tests/copy-integrity.py')
 new('DES01','P','Brand lock 11/11. Sampled visual continuity on desktop and mobile.','baseline-regression.json design-review.md',val+' | '+board)
 new('DES02','P','34 template samples at eight widths in two languages and two themes. Additional visual review of all 40 ID mobile project and lab screens.','design-review.md design evidence/browser/layout.json browser/demos.json browser/labs.json','python -B -X utf8 tests/browser.py layout | '+board)
 new('UX01','P','Six home destinations exercised across four mobile and desktop language configurations. Direct links to the image gallery and screening room.','browser/journeys.json curated-browser/pages.json',pro+'journeys')
 new('UX02','P','310 bilingual study states with copy, edit and reset checks plus five pilot pages per locale. New gallery output, comparison, prompt copy payloads and note exports verified separately.','closure/portfolio-qa.json browser/copy.json browser/journeys.json curated-browser/pages.json',pro+'copy | '+pro+'journeys | python -B -X utf8 tests/curated_browser.py pages')
 new('UX03','P','Filters, no result, bookmarks and progress tested along with denied access and corrupt state.','browser/journeys.json browser/extras.json evidence/browser/journeys.json',pro+'journeys | '+ex)
 new('UX04','P','7 modes in both locales. Blank, identical and distinct fields, invalid video duration and 3 export formats tested.','browser/extras.json',ex)
 new('PED01','P','Internal itemized review of 40 lessons. Each has two archived text replies, a guided task and new transfer task, delayed answers, specific feedback, rubric, veto, reflection and evidence export. 160 module states, 52 instrument trials and 12 audio plays. Assesses instruction and input tests. PA32 has no matched kettle video outputs. PA36 uses a licensed listening excerpt. No independent teacher signoff.', 'module-review.csv teaching/review.md teaching/results.json teaching/pilot.json sound/probe.json sound/sources.json response-review.csv learners/results.json transcripts replay website/data/pro/modules.json','python -B -X utf8 tests/teaching.py | python -B -X utf8 tests/teacher_review.py | python -B -X utf8 tests/audio_course.py | Codex item review')
 new('PED02','P','20 interactive labs, 80/80 local checks with negative case, reference answer, reset and download. LABP04 and LABP10 have additional verified text outputs. Remaining teaching asset gaps listed separately.','lab-review.csv browser/labs.json learners/results.json',pro+'labs | python -B -X utf8 tests/learners.py')
 study='python -B -X utf8 tests/curated_browser.py ';check_media=val+' | '+study+'pages | python -B -X utf8 tests/verify_selection.py'
 new('PED03','F','21 of 50 commissioned pairs verified. Three pilot, ten code and eight archival trials with recorded controls. A separate new CMP18 experiment changes one phrase. The earlier two-variable example remains excluded. The 74 supplemental archive pairs do not replace specific missing experiments.','rc4/work-orders.csv rc4/case-reviews.json rc4/lessons.csv final-review/case-reviews.json case-results.json tests/projects.json media-manifest.json acquisition/comparisons.csv closure/candidate-check.json',check_media+' | python -B -X utf8 tests/orders.py | python -B -X utf8 tests/settle.py | python -B -X utf8 tests/rc4_orders.py')
 new('MED01','F','122 of 200 individual briefs match locally. The broader study collection contains 299 outputs. 78 assignments still need evidence. No public release.','rc4/work-orders.csv rc4/rights.csv rc4/lessons.csv rc4/sources.json rc4/orders.json closure/study-rights.csv final-review/rights.csv final-review/sources.json final-review/lessons.csv closure/derivatives.json closure/candidate-check.json media-manifest.json acquisition/totals.json',check_media+' | python -B -X utf8 tests/orders.py | python -B -X utf8 tests/settle.py | python -B -X utf8 tests/rc4_orders.py')
 new('MED02','F','16 of 50 individual briefs match locally. 88 silent videos play. 34 remaining briefs including two incomplete exercises. Generation timestamps and model versions not always provided. No public release.','rc4/work-orders.csv rc4/rights.csv rc4/lessons.csv rc4/sources.json rc4/orders.json closure/study-rights.csv final-review/rights.csv final-review/sources.json final-review/lessons.csv acquisition/video-probe.json curated-browser/video.json curated-browser/replay.json',check_media+' | python -B -X utf8 tests/orders.py | python -B -X utf8 tests/settle.py | python -B -X utf8 tests/rc4_orders.py')
 new('MED03','P','Original versus displayed checksums and derivative roles checked. No posters, screen recordings, summary-only references, historic retries or extra comparison drafts in the image or video quotas.','rc4/offline-check.json rc4/flag-review.json rc4/derivatives.json final-review/offline-check.json final-review/derivatives.json media-manifest.json acquisition/work-register.csv acquisition/totals.json acquisition/rights.csv',val)
 new('MED04','B','902 asset rows reviewed for local learning. Public brand, consent and licensing signoff missing.','rc4/rights-review.csv rc4/rights.csv rc4/prompt-screen.json closure/study-rights.csv final-review/rights.csv final-review/sources.json final-review/lessons.csv media-rights.csv recovery/release-rights.csv recovery/release-rights.json media-manifest.json evidence/source/rights.csv',val+' | '+rev)
 new('MED05','P','88 silent H.264 clips with controls and posters. All played to end, Range matched, no MP4 before interaction. Accelerated playback showed timing and frame-counter anomalies. See first run and normal-speed evidence for each affected pair. VC12 tutorials contain timing tones and three cues each.','rc4/normal-playback.json rc4/derivatives.json final-review/normal-playback.json final-review/derivatives.json closure/portfolio-qa.json tests/streams browser/extras.json performance/requests.json acquisition/video-probe.json curated-browser/video.json curated-browser/pages.json curated-browser/replay.json',study+'video | '+study+'replay | '+ex+' | python -B -X utf8 tests/probe.py | '+cont)
 new('CODE01','P','20/20 ZIPs matched local sources. All revisions passed in isolation and all 80 hosted cases passed.','tests/project-qa.json tests/projects.json browser/demos.json browser/copy.json',qa+' | '+pro+'demos | '+pro+'copy')
 new('CODE02','P','20 isolated projects, 80 hosted runs, 40 added edge and error probes, all 134 enabled initial controls reached by Tab. No secret patterns in scanned downloads. Codex reviewed the individual rendered states and logged observations by project. Keyboard actions are automated. No independent human attestation.','tests/project-qa.json tests/focus-projects.json baseline-regression.json project-review/review.md project-review/results.json project-review/first-run.json project-review',pro+'demos | '+cont+' | '+qa+' | python -B -X utf8 tests/boundaries.py | '+rev)
 new('I18N01','B','865 pairs with hreflang. 99 prior corrections plus 20 English exercise blocks and 25 further classroom corrections, metadata revisions and a format correction to P098. 29 added media exercises checked internally in both languages. Human semantic review pending.','rc4/lessons.csv translation-review.csv english-corrections.csv evidence/static-results.json','python -B -X utf8 tests/static.py | python -B -X utf8 tests/survey_recheck.py raw')
 new('I18N02','P','444 original or authorized adaptations and translated payloads checked. 130 additional exact-copy checks. Windows clipboard readback normalizes CRLF.','evidence/browser/copy-integrity.json browser/copy.json','python -B -X utf8 tests/copy-integrity.py | '+pro+'copy')
 new('A11Y01','B','136 axe samples, 18 archive gallery samples, 34 studio checks, 34 workshop states and 24 open comparison panels with no reported violations. Measured 34 initially obscured targets and 20 SVG text positions. Zoom, contrast and keyboard exercised. 18 general Chromium accessibility tree states plus 58 new localized study states with named editors and 48 timed controls. No manual screen reader test.','rc4/accessibility.json closure/portfolio-qa.json recovery/accessible.json evidence/browser/axe.json teaching/figure-contrast.json teaching/results.json learners/results.json learners/contrast-followup.json evidence/browser/contrast-zoom.json evidence/browser/interaction.json tests/focus-projects.json','python -B -X utf8 tests/browser.py axe | python -B -X utf8 tests/learners.py | python -B -X utf8 tests/contrast_open.py | python -B -X utf8 tests/contrast-zoom.py | '+cont)
 new('A11Y02','P','Reviewed text alternatives, 632 card images with linked names, two viewer images populated on open, 338 tables with headers, 148 silent video placements with referenced descriptions, 18 recording placements with two caption tracks and six audio placements with timed transcripts. Includes manual inspection by media type. Screen reader check remains NEW-A11Y01.',ui+' parity/media.csv parity/silent-description.csv teaching/results.json sound/probe.json acquisition/video-probe.json browser/extras.json',logic+' | python -B -X utf8 tests/teaching.py | '+ex)
 cold=b['performance']['measurements'];measure=' / '.join(str(r['lcp']) for r in cold['runs'])
 new('PERF01','P',f"Cold mobile LCP {measure} ms, median {cold['median_lcp_ms']} ms, median CLS {cold['median_cls']}, max transfer {max(r['transfer'] for r in cold['runs'])} bytes.",'performance/home.json performance/interaction.json','python -B -X utf8 tests/browser.py performance | python -B -X utf8 tests/latency.py')
 new('PERF02','P','18 fresh sessions plus 16 tour traces and 484 bilingual study checks. No pre-play MP4 request. 90 MP4 served whole and at two byte ranges. 148,014,708 bytes in 3,136 files fit the two documented static output profiles. This is a local size check only. Cloudflare Pages is the proposed host. Deployment is not authorized.','performance/requests.json deployment/local.json curated-browser/pages.json curated-browser/video.json recovery/limits.json recovery/deployment-files.csv README_DEPLOY.md',cont+' | '+val+' | '+study+'pages | python -B -X utf8 tests/package_limits.py')
 new('SEC01','P','No private or credential pattern matches. Local CSP, markup as literal, no external requests in normal test flows. Limited to test corpus.','baseline-regression.json browser/extras.json evidence/static-results.json evidence/browser/engines.json',val+' | '+ex+' | python -B -X utf8 tests/static.py')
 new('TECH01','P','Local Pages emulation tested separately. Identical clean rebuild. 5,574 local target and fragment combinations and 252 srcset references. No missing targets or duplicate IDs.','closure/pages.json build_identity.json evidence/static-results.json baseline-regression.json',val+' | python -B -X utf8 tests/static.py')
 new('TECH02','P','56 representative checks plus extended mobile journeys in Chromium, Firefox and WebKit on Windows.','evidence/browser/engines.json browser/extras.json','python -B -X utf8 tests/browser.py engines | '+ex)
 new('TECH03','P','Static public tree contains student downloads. No private originals, input archives, notebook or evidence exposed by tested server.','baseline-regression.json website-hashes.json deployment/local.json',val)
 gates=[]
 def oldclass(k):return 'publication' if k.startswith('PUB') else 'product' if k.startswith(('SRC','MED','LOC','VIS')) else 'technical'
 for k,category,criterion in [(r['id'],oldclass(r['id']),r['criterion']) for r in old]+[(r['gate_id'],r['class'],r['mandatory_criterion']) for r in q]:
  status,actual,proof,command=d[k]
  gates.append({'id':k,'class':category,'expected':criterion,'actual':actual,'status':status,'command':command,'evidence':proof,'timestamp':now,'environment':build['environment']+' | '+build['python'].split()[0]+' | Node '+build['node']+' | local loopback','website_sha256':identity,'reviewer':'Codex, internal evidence review'})
 assert len(gates)==len(d)==100
 assert set(d)==set(delta['previous_status'])
 table(E/'gate-changes.csv',[dict(id=r['id'],previous=delta['previous_status'][r['id']],current=r['status'],changed=delta['previous_status'][r['id']]!=r['status'],evidence=r['evidence']) for r in gates])
 table(E/'gate-results.csv',gates);dump(E/'gate-results.json',gates)
 blocks=[]
 def block(k,group,reason,needed):blocks.append(dict(id=k,group=group,reason=reason,required=needed))
 for r in gates:
  if r['status']!='PASS':block(r['id'],r['class'],r['actual'],r['expected'])
 assignments={r['id']:r for r in rows(E/'rc4/work-orders.csv')}
 for name in ('IMAGE_200_WORK_ORDERS','VIDEO_50_WORK_ORDERS'):
  for r in rows(plan/(name+'.csv')):
   if assignments[r['id']]['status']!='MATCH_LOCAL':block(r['id'],r['module'],assignments[r['id']]['reason'],r['distinct_brief_en']+' / see rc4/open-orders.csv and original plan.')
 for r in cases:
  if not r['comparable']:block(r['case_id'],r['primary_work_order'],r['limitation'],r['controlled_comparison'])
 block('PA32-output','media experiment','Both input conditions checked. No matched kettle video renders.','Do not infer a causal difference between video modes from a contract test.')
 block('PA36-script','media production','Licensed excerpt is a listening task. The separate class brief has no recording of the exact requested line.','Record only with permission if commissioning this separate script.')
 for r in rows(E/'lab-review.csv'):
  if not r['limits'].startswith('Human'):block(r['lab_id'],'source example',r['limits'],r['working_interaction_and_evidence'])
 table(E/'blockers.csv',blocks)
 stats={group:dict(Counter(r['status'] for r in gates if group=='all' or r['class']==group)) for group in ['technical','product','publication','all']}
 print(stats)
 dump(E/'decision.json',dict(timestamp=now,build=identity,counts=stats,decisions={k:'HOLD' for k in stats},status_time='timestamp records review date in UTC. Raw run times where embedded in individual reports.',baseline_classes='P0 legacy source, media, translation and design mapped to product. PUB mapped to publication. Other legacy P0 mapped to technical. No change to individual priority.'))
 return stats
if __name__=='__main__':report()
