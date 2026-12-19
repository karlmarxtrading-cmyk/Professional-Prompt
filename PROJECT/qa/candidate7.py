"""Time-bounded acceptance. Only completed, current artifacts can support the gate list.
Concurrent run receipts without a matching site or fresh artifact are never carried over.
"""
from common import *
import statistics,platform
from collections import Counter,defaultdict
from observations import observed
X=E/'release7';F=E/'final';B=E/'revision';O=E/'prior-revision'
utc=now()
site=stamp()
assert site==get(F/'build_identity.json')['website_sha256']==get(F/'build_identity.json')['clean_sha256']
# Generator completed by this time. All checks eligible here were launched after it.
cutoff=datetime.datetime.fromisoformat('2026-12-13T23:21:37+00:00').timestamp()
checked={};incomplete=[];failed={}
def put(p,count,what,cmd):
    name=p.relative_to(R).as_posix()
    checked[name]=dict(website_sha256=site,artifact=name,check=what,measured=count,artifact_sha256=digest(p),command=cmd,observed_utc=datetime.datetime.fromtimestamp(p.stat().st_mtime,datetime.timezone.utc).isoformat())
    return name
def fresh(relative,cmd,check,desc):
    p=E/relative
    try:
        assert p.is_file()and p.stat().st_mtime>=cutoff,'needs fresh report'
        a=get(p)
        if isinstance(a,dict):
            assert a.get('website_sha256',site)==site and a.get('site',site)==site,'earlier or intermediate build'
            assert not(a.get('errors')or a.get('external_requests')or a.get('external')or a.get('normal_console_errors')),'review errors'
        value=check(a)
        assert value,'assertions incomplete'
        return put(p,int(value),desc,cmd)
    except Exception as err:
        incomplete.append(dict(artifact=relative,command=cmd,reason=str(err)[:130] or 'assertion not met'))
        return None
def doc(path,desc):
    return put(E/path,1,desc,'Review original text, hash and scope')
def check_rows(path,key,n,cmd):
    return fresh(path,cmd,lambda a:len(a[key])==n and n,key)
def check_browser(path,cmd,field='pass'):
    return fresh(path,cmd,lambda a:all(i[field] for i in a['checks'])and len(a['checks']),'Browser assertions')
baseline=get(X/'intake.json')
scope=get(F/'source-coverage.json')
nr=get(X/'nonreg.json')
op=get(X/'operational.json')
smoke=get(Y/'clean-install.json')
for a in [scope,nr,op]:assert a['website_sha256']==site
assert baseline['hashes']==8122 and baseline['crc'] and len(rows(X/'brief-check.csv'))==38
assert smoke['crc']=='OK'and smoke['rebuild_hash']==site and len(smoke['smoke']['visited'])==58 and not smoke['smoke']['errors']
assert scope['member_queue_out']==scope['locale_queue_out']==0 and scope['raw_members']==5560 and scope['structural_spans']==97140 and not scope['unmatched_targets']
assert nr['files']==3180 and nr['routes']==886 and not nr['other_language_anchors']and nr['preserved_ids']==27450
assert len(op['decoded'])==93 and len(op['valid_ranges'])==180 and len(op['captions'])==8
hashes=get(F/'website-hashes.json')
assert root_hash(hashes)==site
assert len(rows(F/'source-member-ledger.csv'))==5560 and len(rows(F/'locale-review.csv'))==11757
assert len(rows(X/'concept-application.csv'))==118 and len(rows(F/'translation-review.csv'))==1772
inv=doc('release7/intake.json','Original hashes and CRC')
source=fresh('final/source-coverage.json','qa/source_release.py raw',lambda a:a['raw_members'],'Review decisions and source reconciliation')
units=put(F/'semantic-unit-ledger.csv',97140,'Source hashes, spans and scope','qa/spans.py raw and qa/source_release.py raw')
files=put(F/'source-member-ledger.csv',5560,'Member-level reasons and exact aliases','qa/source_release.py raw')
locales=put(F/'locale-review.csv',11757,'Localized decisions','qa/source_release.py raw')
legacy=fresh('final/baseline-regression.json','tests/validate.py',lambda a:a['routes']==1040 and a['chapters']==25 and a['text_hashes']==444 and a['glossary']==97 and a['legacy_labs']==14 and not a['private_matches'] and not a['secret_pattern_matches'] and 1040,'Chapter, glossary, prompts, labs, private records')
compile_site=fresh('final/build_identity.json','src/build.py then tests/validate.py',lambda a:a['files']==3180 and 3180,'Deterministic rebuild')
reg=fresh('release7/nonreg.json','qa/nonreg7.py FINAL_REVISI.zip',lambda a:a['media_unchanged']==902 and a['added_exercise_pages']==56 and a['preserved_ids'],'Path, text and anchor continuity')
delivery=fresh('release/clean-install.json','qa/trial.py',lambda a:a['rebuild_files'],'Extracted rebuild and 58 browser visits')
servers=fresh('release7/operational.json','qa/operational7.py <ffprobe> <ffmpeg>',lambda a:a['rejected_private_root']and len(a['not_found'])==11 and 93,'FFmpeg full decode, MIME, Range, VTT and 404')
sec=fresh('release7/gen/security/static-final.json','evidence/release7/gen/security/public_surface.py website',lambda a:not a['findings']and all(hashes[k]==h for k,h in a['runtime_js_sha256'].items())and a['stats']['total_web_files'],'Script, ZIP, CSP and URL surface')
storage=[fresh('release7/gen/security/after'+tag+'.json','storage_check.py website --engine '+engine,lambda a:len(a['results'])==60 and all(t['ok'] for t in a['results'])and not(a['pageErrors']or a['blockedRequestReasons']or a['overlay'])and all(hashes[k]==h for k,h in a['runtime_js_sha256'].items())and 60,'Storage, VC04 and transfer '+engine)for tag,engine in [('','chromium'),('-firefox','firefox'),('-webkit','webkit')]]
assert all(storage)
assert reg and inv and source and units and files and locales and legacy and compile_site and delivery and servers and sec
direct=defaultdict(list)
inputs=['static-results.json']+['browser/'+k+'.json'for k in ['interaction','journeys','layout','axe','contrast-zoom','engines','copy-integrity','performance']]
for rel in inputs:
    cmd='tests/'+('static.py' if rel.startswith('static')else 'interaction.py' if rel.endswith('/interaction.json')else 'copy-integrity.py'if 'copy-integrity'in rel else 'contrast-zoom.py' if 'contrast-zoom'in rel else 'browser.py '+Path(rel).stem)
    p=E/rel
    if not p.is_file()or p.stat().st_mtime<cutoff:continue
    a=get(p)
    if a.get('normal_console_errors')or a.get('external_requests'):continue
    entries=a.get('results',{})
    if rel!='static-results.json':
        entries=defaultdict(list)
        for t in a['checks']:entries[t['gate']].append(t)
    for k,aa in entries.items():
        if all(t['pass'] for t in aa):
            direct[k].append(put(p,sum(len(gg)for gg in entries.values()),'Original gate assertions',cmd))
        else:failed[k]=str([t['case'] for t in aa if not t['pass']])[:220]
base='release/'
journeys=check_rows(base+'journeys.json','visited',348,'qa/journeys.py full')
interact=check_rows(base+'interactions.json','log',80,'qa/interactions.py')
readability=check_rows(base+'readability.json','checks',210,'qa/readability.py')
env=check_rows(base+'environment.json','ax',16,'qa/environment.py')
oldex=check_rows('revision/checks.json','states',336,'qa/checkpoints_test.py cross')
nav=check_rows('revision/navigation.json','states',42,'qa/atlas_navigation.py')
newex=fresh('release7/fieldwork.json','qa/fieldwork_test.py',lambda a:len(a['tests'])==752 and len(a['changes'])==94 and len(a['without_js'])==6 and not any(r[-1]for r in a['checks'])and 752,'Bilingual disclosures, AX and language')
portfolio=fresh('final/closure/portfolio-qa.json','tests/portfolio_test.py',lambda a:len(a['seen'])==310 and len(a['playback'])==38 and not any(t['violations']for t in a['axe']) and 310,'Portfolio')
pages=check_rows('final/curated-browser/pages.json','checks',484,'tests/curated_browser.py pages')
teach=check_rows('final/teaching/results.json','checks',160,'tests/teaching.py')
learn=check_rows('final/learners/results.json','tests',168,'tests/learners.py')
ax=check_rows('final/recovery/accessible.json','checks',18,'tests/accessible_review.py')
keyboard=fresh('final/parity/keyboard.json','tests/keyboard_trace.py',lambda a:all(x['count']==x['reached'] and not x['unseen']and not x['unconfirmed'] for x in a['states'])and len(a['states']),'Tab reachability')
touch=fresh('final/parity/touch.json','tests/touch_review.py',lambda a:all(x['ok']for x in a['states'])and len(a['states']),'Touch targets')
parity=fresh('final/parity/counts.json','tests/parity.py',lambda a:not a['variable_differences']and not a['intent_differences']and a['records']==444 and 444,'Bilingual structure')
demos,labs,extrap,procopy,projourneys=[check_browser('final/browser/'+k+'.json','tests/pro.py '+k if k!='extras'else 'tests/extras.py','passed')for k in ('demos','labs','extras','copy','journeys')]
projects=fresh('final/tests/projects.json','tests/projects.py',lambda a:len(a)==20 and all(t['passed']for t in (a.values()if isinstance(a,dict)else a))and 20,'Standalone project ZIPs')
atlas=fresh('release7/atlas.json','qa/atlas7.py revision/website',lambda a:len(a['samples'])==48 and 48,'Cold and repeat Atlas observations')
latency=fresh('final/performance/requests.json','tests/latency.py',lambda a:all(s['passed']and not any('.mp4'in x for x in s['initial'])for s in a)and len(a),'No premature MP4 requests')
frames=fresh('revision/frames.json','qa/frames7.py <ffprobe>',lambda a:a['count']==90 and all(t['ended']and not t['dropped']and t['frames']==t['decoded']for t in a['isolated'])and 90,'Frame counts and isolated playback')
paired=fresh('release7/paired-retest.json','qa/replay7.py',lambda a:len(a['playback'])==74 and all(t['ended']and not t['error']and not t['dropped']and not t['initial_requests_mp4']for t in a['playback'])and 74,'Retry affected pairs')
field,rc4=[fresh('final/'+d+'/normal-playback.json','tests/'+cmd,lambda a:all(t['result']['ended'] and not t['result']['dropped']and not t['result']['error']and t['result']['frames']==t['full_decode']for t in a['checks']) and len(a['checks']),'Playback normal speed') for d,cmd in [('final-review','field_player.py'),('rc4','rc4_player.py')]]
extra=check_rows('release/engines.json','checks',36,'qa/engines.py')
assert len(rows(B/'guide-cells.csv'))==429 and len(rows(B/'genmedia.csv'))==61 and len(rows(B/'lecture.csv'))==50
archive=fresh('revision/archives.json','qa/archive_check.py recovered-inputs',lambda a:sum(r['crc_and_hash']for r in a['archives'])==5560 and 5560,'CRC six archives')
assert archive
assert digest(D/'curriculum/OWNER_RELEASE_REQUEST.txt')==get(Y/'baseline.json')['request_sha256']
assert 'Tiga gerbang kuantitas lama harus dicatat' in read(D/'curriculum/OWNER_RELEASE_REQUEST.txt')
print('Stage',utc,len(checked),'incomplete',incomplete,'failed',failed,flush=True)
def direct_evidence(k):
    return direct.get(k) or [None]
def route(path):
    return 'evidence/'+path
owner=D/'curriculum/OWNER_RELEASE_REQUEST.txt'
contract={r['id']:r for r in rows(X/'contract.csv')}
before={r['id']:r for r in rows(O/'ACCEPTANCE_GATES_REGISTER.csv')}
assert before.keys()==contract.keys() and len(before)==100
assert Counter(t['status']for t in before.values())['PASS']==85
assert len(rows(B/'guide-cells.csv'))==429
changed={'NEW-MED01':(200,122),'NEW-MED02':(50,16),'NEW-PED03':(50,21)}
sup='SUPERSEDED BY PRODUCT OWNER DECISION'
assert {k for k,r in before.items()if r['status']==sup}==changed.keys()
table(X/'owner-decisions.csv',[dict(id=k,old_target=n,local_matches=c,decision=sup,request_sha256=digest(owner),original='src/curriculum/OWNER_RELEASE_REQUEST.txt',site=site)for k,(n,c)in changed.items()])
holders={'NEW-I18N01':'886 pasang rute tersedia. Pemilik belum memberikan hasil pemeriksaan makna oleh editor manusia.','NEW-A11Y01':'Pengujian keyboard, nama dan axe dilakukan. Sesi pembaca layar dengan ucapan aktual belum terkonfirmasi.','MED03':'Bukti penggunaan lokal diperiksa untuk 902 berkas. Izin publikasi seluruh aset belum diberikan.','NEW-MED04':'Tinjauan atribusi, suara, musik dan sosok tidak memberikan izin publikasi komersial. Persetujuan per aset diperlukan.'}
for prefix in ['','NEW-']:
    for j,msg in enumerate(['Belum ada host, domain atau otorisasi penerapan. Batas pekerjaan lokal.','Tidak ada persetujuan penerbitan merek dan indeks. Situs disetel noindex.','HTTPS, MIME, Range dan 404 publik belum dapat diuji tanpa penerapan yang diizinkan. Hasil lokal tercatat.'],1):
        holders[prefix+'PUB0'+str(j)]=msg
assert {k for k,r in before.items()if r['status']=='BLOCKED'}==set(holders)|{'NEW-SRC02','NEW-SRC04'}
a=get(E/'browser/axe.json')['measurements']['axe']
assert not [t for r in a for t in r[-1]['violations']]
reader=get(X/'reader-events.json')
dump(X/'reader-attempts.json',dict(website_sha256=site,utc=utc,pilot_build=reader['website_sha256'],events=len(reader['events']),reader='Windows Narrator installed, NVDA not found',attempts=['Browser control lost the window handle.','Native app access timed out. A Narrator launch request did not return a usable session.','Focus logging in a browser pilot produced no speech proof.'],speech=None,manual_confirmation=False,status='BLOCKED'))
fw=get(X/'fieldwork.json')
assert newex and oldex and nav and fw['website_sha256']==site
dump(F/'accessibility.json',dict(website_sha256=site,utc=utc,base_axe=len(a),fieldwork_axe=len(fw['checks']),reported_serious_critical=0,incomplete_base_rules=sum(len(rec[-1]['incomplete'])for rec in a),keyboard_states=len(get(F/'parity/keyboard.json')['states']),manual_screen_reader='BLOCKED',limitations='Axe and AX samples only. See reader-attempts.json.'))
dump(F/'deployment/local.json',dict(website_sha256=site,utc=utc,loopback=get(Y/'environment.json')['http'],private_root_rejected=op['rejected_private_root'],valid_ranges=len(op['valid_ranges']),errors_404=op['not_found'],public_requests=0,public='HOLD'))
table(X/'fieldwork-language.csv',[dict(exercise=t['key'],ID=routes[t['target']]['id']+'#'+t['key'],EN=routes[t['target']]['en']+'#'+t['key'],Indonesian=' / '.join(t['id']),English=' / '.join(t['en']),attribution=t['credit'],human='NOT RUN')for t in get(D/'curriculum/fieldwork.json')])
rights=rows(F/'recovery/release-rights.csv')
assert len(rights)==902 and all(hashes[t['path']]==t['sha256']and t['reference_sha256']and t['voice_check']and t['music_check']and t['likeness_check']and t['public_authorization']=='WITHHELD'for t in rights)
for t in rights:
    t['website_sha256']=site
    t['reviewed_utc']=utc
    t['candidate_check']='Media digest matched, attribution and scope rechecked against local register, publication withheld.'
table(R/'MEDIA_RIGHTS_REGISTER.csv',rights)
media=put(R/'MEDIA_RIGHTS_REGISTER.csv',902,'Rights and hash review','qa/candidate7.py')
details=observed({},scope)
facts={'VIS01':[legacy,reg,readability],'VIS02':[readability,newex,reg],'VIS06':[readability,newex,reg],'FUN15':[journeys,portfolio,interact],'ENG11':[delivery,compile_site],
'NEW-SRC01':[archive,inv],'NEW-SRC02':[source,units,files,archive,route('release7/member-closure.csv'),route('release7/gen/anchors.csv'),route('release7/gen/review.csv')],'NEW-SRC03':[source,route('revision/genmedia.csv'),route('release7/concept-application.csv')],'NEW-SRC04':[source,locales,units,route('final/locale-positions.csv'),route('release7/daira/review.csv'),route('release7/dairb/review.csv'),route('release7/dairb/english.csv')],'NEW-SRC05':[source,files,route('revision/guide-cells.csv')],'NEW-SRC06':[source,files,route('final/skill-decisions.csv')],'NEW-SRC07':[source,files,route('rc4/evidence/final/nano-decisions.csv')],
'NEW-BASE01':[legacy,reg],'NEW-BASE02':[legacy,reg],'NEW-BASE03':[legacy,reg,sec],
'NEW-DES01':[legacy,reg,readability],'NEW-DES02':[readability,newex,reg,*direct_evidence('VIS05')],
'NEW-UX01':[journeys,portfolio,reg],'NEW-UX02':[portfolio,interact,journeys],'NEW-UX03':[interact,*storage],'NEW-UX04':[legacy,*storage,*direct_evidence('FUN05')],
'NEW-PED01':[teach,oldex,newex,route('release7/concept-application.csv')],'NEW-PED02':[labs,projects],
'NEW-CODE01':[projects,demos,sec],'NEW-CODE02':[projects,demos,*storage],
'NEW-I18N02':[parity,*direct_evidence('LOC05'),procopy],'NEW-I18N01':[parity,reg,newex,route('final/translation-review.csv')],
'NEW-A11Y01':[keyboard,touch,ax,newex,route('release7/reader-attempts.json')],'NEW-A11Y02':[ax,readability,keyboard,oldex,newex],
'NEW-SEC01':[sec,servers,*storage],'NEW-TECH01':[compile_site,reg,delivery,*direct_evidence('ENG02')],'NEW-TECH02':[oldex,newex,*storage,*direct_evidence('ENG07'),*direct_evidence('ENG08')],'NEW-TECH03':[servers,sec,reg],'NEW-TECH04':[delivery,compile_site],
'NEW-MED03':[media,reg,pages,portfolio],'NEW-MED04':[media,servers],'MED03':[media,servers],'NEW-MED05':[servers,frames,paired,field,rc4,portfolio],
'NEW-PERF01':direct_evidence('ENG05'),'NEW-PERF02':[latency,servers,compile_site,pages]}
facts['VIS02']+=[check_rows('release/visual.json','pairs',28,'qa/visual.py working/before/website')]
facts['NEW-I18N02']+=[check_browser('browser/copy-integrity.json','tests/copy-integrity.py')]
facts['ENG01']=[delivery,compile_site,reg]
details['ENG01']='Sumber hasil ekstraksi menghasilkan 3.180 berkas identik. Server uji hanya menyajikan keluaran statis.'
facts['NEW-A11Y02']=[ax,servers,readability,portfolio,keyboard,newex]
details['NEW-A11Y02']='Tinjauan kendali media, nama aksesibel, takarir dan batas waktu serta label pada sampel dua bahasa. Ucapan pembaca layar terpisah.'
facts['NEW-TECH02']=[oldex,newex,*storage]
for k in ['ENG06','ENG07','ENG08']:
    facts[k]=[oldex,newex,*storage]
for k in holders:
    if 'PUB'in k:facts[k]=[env,servers,route('final/deployment/local.json')]
for k in changed:facts[k]=['src/curriculum/OWNER_RELEASE_REQUEST.txt',route('release7/owner-decisions.csv')]
for k,t in facts.items():
    if k not in details and k not in holders:details[k]='Pemeriksaan lingkup '+contract[k]['criterion']+' telah dijalankan. Lihat bukti dan versi browser pada setiap berkas.'
decisions=[]
for k,t in contract.items():
    necessary=facts.get(k,direct_evidence(k))
    links=list(dict.fromkeys([r for r in direct.get(k,[])+necessary if r]))
    if k in changed:status=sup
    elif k in holders:status='BLOCKED'
    elif k in failed or (k=='NEW-PERF01'and 'ENG05'in failed):status='FAIL'
    elif None in necessary or not links:status='BLOCKED'
    else:status='PASS'
    if status=='BLOCKED'and k not in holders:
        description='Bukti final belum lengkap saat penyegelan. Periksa daftar pengujian yang belum terkonfirmasi dan hasil mentah. Status sebelumnya tidak diwariskan.'
    elif status=='FAIL':description=failed.get(k,failed.get('ENG05'))
    else:description=holders.get(k,details.get(k,'Lulus seluruh pemeriksaan langsung untuk '+k+'. Lihat rincian setiap asersi pada artefak.'))
    links+=['evidence/release7/execution.json','evidence/release/verified-results.csv']
    method=' | '.join(dict.fromkeys(checked[p]['command']for p in links if p in checked)) or 'Rekonsiliasi keputusan dan ruang lingkup'
    decisions.append(dict(id=k,group=t['category'],requirement=t['criterion'],expected=t['criterion'],required_evidence=t['evidence'],status_previous=before[k]['status'],status=status,assessment=description,method=method,reviewer='Codex AI',reviewed_utc=utc,environment=platform.platform()+' · loopback',website_sha256=site,evidence=' | '.join(links)))
assert len(decisions)==100 and len(set(r['id']for r in decisions))==100
for t in decisions:
    for k in t['evidence'].split(' | '):
        if 'execution.json'not in k:assert (R/k).is_file(),k
table(Y/'verified-results.csv',list(checked.values()))
dump(X/'execution.json',dict(website_sha256=site,utc=utc,completed_artifacts=list(checked.values()),unconfirmed=incomplete,direct_failures=failed,scope='UTC times of actual output files. Commands are relative to package root. Scripts beside qa/ are in tests/ unless a path is given. Use original input ZIPs, local FFmpeg and FFprobe and Playwright.'))
table(R/'ACCEPTANCE_GATES_REGISTER.csv',decisions)
table(F/'gate-results.csv',decisions)
dump(F/'gate-results.json',decisions)
table(F/'blockers.csv',[r for r in decisions if r['status']=='BLOCKED'])
index={r['id']:r for r in decisions}
totals=Counter(r['status']for r in decisions)
print('RESULT',totals,[(k,t['status'])for k,t in index.items()if t['status']in ('BLOCKED','FAIL')],flush=True)
dump(Y/'decision.json',dict(website_sha256=site,utc=utc,decision='HOLD',engineering='HOLD',product='HOLD',public_release='HOLD',project=totals))
table(X/'changes.csv',[dict(id=k,before=t['status_previous'],after=t['status'],website_sha256=site)for k,t in index.items()])
answer=[]
for t in rows(X/'investigation.csv'):
    k=t['id'];s=index[k]
    t.update(command=s['method'],expected=s['expected'],actual=s['assessment'],proof=s['evidence'],status=s['status'],utc=utc,website_sha256=site)
    if k.startswith('NEW-SRC'):t.update(action='Perbandingan isi, alasan per item, verifikasi asal dan penerapan dalam modul.',affected='evidence/final/source-member-ledger.csv | evidence/final/locale-review.csv | src/curriculum/fieldwork.json')
    answer.append(t)
table(X/'resolution.csv',answer)
# Reconcile the companion inventories with the current project, preserving external holds.
quality=rows(O/'QUALITY_GATES.csv')
requirements=['NEW-PED01 NEW-MED03','NEW-MED05','MED03 NEW-MED04','NEW-PED01','NEW-MED03','FUN15','NEW-TECH02','NEW-UX03']
for q,ks in zip(quality,requirements):
    ok=all(index[k]['status']=='PASS' for k in ks.split())
    q['website_sha256']=site
    q['status']='PASS' if ok else 'BLOCKED'
    q['observation']='Bukti proyek '+ks+'. '+('Pemeriksaan internal.'if ok else 'Konfirmasi lanjutan diperlukan.')
    q['evidence']='ACCEPTANCE_GATES_REGISTER.csv'
table(R/'QUALITY_GATES.csv',quality)
audit=rows(O/'PRODUCTION_READINESS_GATES_50.csv')
for t in audit:
    keys=t['project_gates'].split()
    t['website_sha256']=site
    if t['id']=='G01':t.update(project_gates='NEW-SRC02 NEW-SRC04 NEW-I18N01 NEW-MED04 NEW-A11Y01',explanation='Disposisi sumber selesai. Persetujuan produk dan validasi eksternal masih diperlukan.')
    if t['status']=='PASS'and any(index[k]['status']!='PASS'for k in keys):
        t.update(status='BLOCKED',explanation='Bukti kandidat belum lengkap untuk '+t['project_gates'])
    if t['id']=='G22':t.update(explanation='Perlu penerimaan visual pemilik.')
    if t['id']=='G11':t.update(explanation='27.450 ID dan 886 pasangan dipertahankan.')
    if t['id']=='G21':t.update(explanation='Ucapan pembaca layar belum terkonfirmasi.')
    if t['status']=='PASS':t['record']='ACCEPTANCE_GATES_REGISTER.csv'
table(R/'PRODUCTION_READINESS_GATES_50.csv',audit)
trace=[dict(requirement=k,subject=r['requirement'],status=r['status'],mapped=' '.join(t['id']for t in audit if k in t['project_gates'].split())or 'PRD',proof=r['evidence'],website_sha256=site) for k,r in index.items()]
for t in quality:trace.append(dict(requirement=t['id'],subject=t['requirement'],status=t['status'],mapped='Owner scope',proof='QUALITY_GATES.csv',website_sha256=site))
for t in rows(O/'REQUIREMENT_TRACEABILITY_MATRIX.csv'):
    if t['requirement'].startswith(('MC','check-')):
        t.update(website_sha256=site,status='PASS' if oldex and nav and interact and journeys else 'BLOCKED',proof='evidence/release/interactions.json | evidence/revision/checks.json | evidence/revision/navigation.json')
        trace.append(t)
for t in get(D/'curriculum/fieldwork.json'):
    trace.append(dict(requirement=t['key'],subject=t['id'][0]+' / '+t['en'][0],status='PASS'if newex else 'BLOCKED',mapped=t['target'],proof='evidence/release7/fieldwork.json | evidence/release7/concept-application.csv',website_sha256=site))
table(R/'REQUIREMENT_TRACEABILITY_MATRIX.csv',trace)
table(X/'check-results.csv',[dict(path=t['artifact'],sha256=t['artifact_sha256'],website_sha256=site,count=t['measured'],test=t['check'])for t in checked.values()])
print('Tables',len(trace),len(checked),now())
