"""Time-bounded acceptance. Only completed, current artifacts can support the gate list.
Concurrent run receipts without a matching site or fresh artifact are never carried over.
"""
from common import *
import statistics,platform
from collections import Counter,defaultdict
from observations import observed
X=E/'release7';F=E/'final';B=E/'revision';O=E/'candidate-history';J=E/'release8'
utc=now()
site=stamp()
assert site==get(F/'build_identity.json')['website_sha256']==get(F/'build_identity.json')['clean_sha256']
# Generator completed by this time. All checks eligible here were launched after it.
cutoff=datetime.datetime.fromisoformat('2026-12-14T06:40:42+00:00').timestamp()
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
baseline=get(J/'baseline.json')
scope=get(F/'source-coverage.json')
nr=get(J/'nonreg.json')
op=get(X/'operational.json')
smoke=get(Y/'clean-install.json')
for a in [scope,nr,op]:assert a['website_sha256']==site
assert baseline['manifest_verified']==9214 and baseline['crc_verified_on_extraction']==9215 and baseline['sha256']==nr['baseline'] and len(rows(X/'brief-check.csv'))==38
assert smoke['crc']=='OK'and smoke['rebuild_hash']==site and len(smoke['smoke']['visited'])==58 and not smoke['smoke']['errors']
assert scope['member_queue_out']==scope['locale_queue_out']==0 and scope['raw_members']==5560 and scope['structural_spans']==97140 and not scope['unmatched_targets']
assert nr['files']==3180 and nr['routes']==886 and not nr['other_language_anchors']and nr['preserved_ids']==27600
assert len(op['decoded'])==93 and len(op['valid_ranges'])==180 and len(op['captions'])==8
hashes=get(F/'website-hashes.json')
assert root_hash(hashes)==site
assert len(rows(F/'source-member-ledger.csv'))==5560 and len(rows(F/'locale-review.csv'))==11757
assert len(rows(X/'concept-application.csv'))==118 and len(rows(F/'translation-review.csv'))==1772
inv=doc('release8/baseline.json','Original hashes and CRC')
source=fresh('final/source-coverage.json','qa/source_release.py raw',lambda a:a['raw_members'],'Review decisions and source reconciliation')
units=put(F/'semantic-unit-ledger.csv',97140,'Source hashes, spans and scope','qa/spans.py raw and qa/source_release.py raw')
files=put(F/'source-member-ledger.csv',5560,'Member-level reasons and exact aliases','qa/source_release.py raw')
locales=put(F/'locale-review.csv',11757,'Localized decisions','qa/source_release.py raw')
legacy=fresh('final/baseline-regression.json','tests/validate.py',lambda a:a['routes']==1040 and a['chapters']==25 and a['text_hashes']==444 and a['glossary']==97 and a['legacy_labs']==14 and not a['private_matches'] and not a['secret_pattern_matches'] and 1040,'Chapter, glossary, prompts, labs, private records')
compile_site=fresh('final/build_identity.json','src/build.py then tests/validate.py',lambda a:a['files']==3180 and 3180,'Deterministic rebuild')
reg=fresh('release8/nonreg.json','qa/nonreg8.py RELEASE_CANDIDATE.zip',lambda a:a['media_unchanged']==902 and a['retained_exercise_pages']==56 and a['preserved_ids'],'Path, text and anchor continuity')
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
atlas=fresh('release8/atlas.json','qa/atlas8.py emergency/website',lambda a:len(a['samples'])==48 and 48,'Cold and repeat Atlas observations')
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
assert Counter(t['status']for t in before.values())['PASS']==87
assert len(rows(B/'guide-cells.csv'))==429
changed={'NEW-MED01':(200,122),'NEW-MED02':(50,16),'NEW-PED03':(50,21)}
sup='SUPERSEDED BY PRODUCT OWNER DECISION'
assert {k for k,r in before.items()if r['status']==sup}==changed.keys()
table(J/'owner-decisions.csv',[dict(id=k,old_target=n,local_matches=c,decision=sup,request_sha256=digest(owner),original='src/curriculum/OWNER_RELEASE_REQUEST.txt',site=site)for k,(n,c)in changed.items()])
holders={'NEW-I18N01':'886 pasang rute dan 1.780 opsi versi terverifikasi. Belum ada hasil pemeriksaan makna oleh editor manusia.','MED03':'Bukti penggunaan lokal diperiksa untuk 902 berkas. Izin publikasi seluruh aset belum diberikan.','NEW-MED04':'Tinjauan atribusi, suara, musik dan sosok tidak memberikan izin publikasi komersial. Persetujuan per aset diperlukan.'}
for prefix in ['','NEW-']:
    for j,msg in enumerate(['Belum ada host, domain atau otorisasi penerapan. Batas pekerjaan lokal.','Tidak ada persetujuan penerbitan merek dan indeks. Situs disetel noindex.','HTTPS, MIME, Range dan 404 publik belum dapat diuji tanpa penerapan yang diizinkan. Hasil lokal tercatat.'],1):
        holders[prefix+'PUB0'+str(j)]=msg
assert {k for k,r in before.items()if r['status']=='BLOCKED'}==set(holders)|{'NEW-A11Y01'}
a=get(E/'browser/axe.json')['measurements']['axe']
assert not [t for r in a for t in r[-1]['violations']]
reader=get(J/'reader-events.json')
# The unsuccessful Narrator session belongs to the first build. Keep its identity.
early=J/'first-build/evidence/final'
assert reader['website_sha256']==get(early/'build_identity.json')['website_sha256']!=site
previous_hashes=get(early/'website-hashes.json')
delta=sorted(k for k,h in hashes.items() if previous_hashes[k]!=h)
assert set(delta)=={'js/portfolio.js',*[routes[k][l]for k in ('image','video')for l in ('id','en')]}
dump(J/'patch-scope.json',dict(utc=utc,website_sha256=site,earlier=reader['website_sha256'],changed=delta,first_attempt='first-archive-attempt.json',reader='Earlier attempt inconclusive. Actual new-build Narrator session recorded separately in reader-listening.json and reader-live-events.json.'))
assert any(e['anchor']=='fieldwork-B13' and e['kind']=='toggle' and e['state'] for e in reader['events'])
attempt=get(J/'reader-attempts.json')
assert attempt['website_sha256']==reader['website_sha256'] and not attempt['manual_confirmation']
access=fresh('release8/access8.json','qa/access8.py',lambda a:len(a['proof'])==48 and len(a['axe'])==22 and not a['violations'] and 48,'Mobile focus, languages, G33, B13, announcements and headings')
loc=fresh('release8/locale8.json','qa/locale8.py',lambda a:a['pages']==1772 and a['variants']==1780 and a['labels']>0 and a['drafts']>0 and 1772,'Labels, languages, prompt variants, metadata')
desk=fresh('release8/desk-test.json','qa/review_test.py',lambda a:len(a['verified'])==2 and a['desk']==tree(R/'review')and a['server']==digest(R/'qa/review.py')and all(not t['violations'] for t in a['axe'])and 2,'Local review utility')
assert access and loc and desk
race=fresh('release8/race-after.json','qa/race8.py after',lambda a:len(a['results'])==48 and all(t['mounted']and not t.get('media_error')for t in a['results'])and 48,'Immediate keyboard activation after opening VID004C')
panel=fresh('release8/panel8.json','qa/panel8.py',lambda a:len(a['results'])==48 and len({(r['engine'],r['lang'],r['id'])for r in a['results']})==48 and all(r['focus']and r['after']==r['mounted']==r['editors']==1 and r['cues']==3 and r['position'][0]and not r['position'][3]and abs(r['position'][1]/2-r['position'][2])<.08 for r in a['results'])and 48,'Same-task play, duplicate activation and seek to midpoint in three engines, both languages')
native=fresh('release8/seek8.json','qa/seek8.py emergency/website',lambda a:a['before']==nr['before'] and len(a['results'])==8 and all(r['within_80ms'] for r in a['results']if r['build']=='revision')and 8,'Four alternating WebKit comparisons after VID032 ended')
assert panel and native
assert race and sum(not r['mounted']for r in get(J/'race-diagnostic.json')['results'])==9
fw=get(X/'fieldwork.json')
assert newex and oldex and nav and fw['website_sha256']==site
# The review is a direct, qualitative AI listening test. The script only checks the evidence.
spoken=fresh('release8/reader-listening.json','Direct listening · Windows Narrator and Microsoft Edge · Tab, Enter, Shift+Tab, Enter',lambda t:t['trace_sha256']==digest(J/'reader-live-events.json')and [r['assessment'] for r in t['observations']]==['MATCH']*3+['INCONCLUSIVE_SPEECH_END'] and 3,'Spoken context, name, role and expanded state in en/PA08')
live=fresh('release8/reader-live-events.json','qa/reader_live.py edge',lambda t:t['version']=='159.0.4402.55' and len(t['events'])==11 and 11,'Browser trace for the live Narrator session')
matrix=rows(J/'accessibility-matrix.csv')
assert len(matrix)==6 and all(t['website_sha256']==site for t in matrix)
axmap=put(J/'accessibility-matrix.csv',len(matrix),'Reconciliation of applied criteria and limitations','qa/speech8.py')
assert live and spoken and axmap
dump(F/'accessibility.json',dict(website_sha256=site,utc=utc,base_axe=len(a),fieldwork_axe=len(fw['checks']),targeted_axe=len(get(J/'access8.json')['axe']),reported_serious_critical=0,incomplete_base_rules=sum(len(rec[-1]['incomplete'])for rec in a),keyboard_states=len(get(F/'parity/keyboard.json')['states']),manual_screen_reader='SPOT TESTS OBSERVED',spoken_sample=spoken,trace=live,matrix=axmap,limitations='Codex AI observed a real English Narrator sample. Partial final utterance. No human certification or Indonesian speech test.'))
dump(F/'deployment/local.json',dict(website_sha256=site,utc=utc,loopback=get(Y/'environment.json')['http'],private_root_rejected=op['rejected_private_root'],valid_ranges=len(op['valid_ranges']),errors_404=op['not_found'],public_requests=0,public='HOLD'))
rights=rows(F/'recovery/release-rights.csv')
assert len(rights)==902 and all(hashes[t['path']]==t['sha256']and t['reference_sha256']and t['voice_check']and t['music_check']and t['likeness_check']and t['public_authorization']=='WITHHELD'for t in rights)
for t in rights:
    t['website_sha256']=site
    t['reviewed_utc']=utc
    t['candidate_check']='Media digest matched, attribution and scope rechecked against local register, publication withheld.'
table(R/'MEDIA_RIGHTS_REGISTER.csv',rights)
media=put(R/'MEDIA_RIGHTS_REGISTER.csv',902,'Rights and hash review','qa/candidate8.py')
details=observed({},scope)
for key,txt in details.items():details[key]=txt.replace('27.450','27.600')
facts={'VIS01':[legacy,reg,readability],'VIS02':[readability,newex,reg],'VIS06':[readability,newex,reg],'FUN15':[journeys,portfolio,interact],'ENG11':[delivery,compile_site],
'NEW-SRC01':[archive,inv],'NEW-SRC02':[source,units,files,archive,route('release7/member-closure.csv'),route('release7/gen/anchors.csv'),route('release7/gen/review.csv')],'NEW-SRC03':[source,route('revision/genmedia.csv'),route('release7/concept-application.csv')],'NEW-SRC04':[source,locales,units,route('final/locale-positions.csv'),route('release7/daira/review.csv'),route('release7/dairb/review.csv'),route('release7/dairb/english.csv')],'NEW-SRC05':[source,files,route('revision/guide-cells.csv')],'NEW-SRC06':[source,files,route('final/skill-decisions.csv')],'NEW-SRC07':[source,files,route('rc4/evidence/final/nano-decisions.csv')],
'NEW-BASE01':[legacy,reg],'NEW-BASE02':[legacy,reg],'NEW-BASE03':[legacy,reg,sec],
'NEW-DES01':[legacy,reg,readability],'NEW-DES02':[readability,newex,reg,*direct_evidence('VIS05')],
'NEW-UX01':[journeys,portfolio,reg],'NEW-UX02':[portfolio,interact,journeys],'NEW-UX03':[interact,*storage],'NEW-UX04':[legacy,*storage,*direct_evidence('FUN05')],
'NEW-PED01':[teach,oldex,newex,route('release7/concept-application.csv')],'NEW-PED02':[labs,projects],
'NEW-CODE01':[projects,demos,sec],'NEW-CODE02':[projects,demos,*storage],
'NEW-I18N02':[parity,*direct_evidence('LOC05'),procopy],'NEW-I18N01':[parity,reg,newex,route('final/translation-review.csv')],
'NEW-A11Y01':[keyboard,touch,ax,newex,route('release8/reader-attempts.json')],'NEW-A11Y02':[ax,readability,keyboard,oldex,newex],
'NEW-SEC01':[sec,servers,*storage],'NEW-TECH01':[compile_site,reg,delivery,*direct_evidence('ENG02')],'NEW-TECH02':[oldex,newex,*storage,*direct_evidence('ENG07'),*direct_evidence('ENG08')],'NEW-TECH03':[servers,sec,reg],'NEW-TECH04':[delivery,compile_site],
'NEW-MED03':[media,reg,pages,portfolio],'NEW-MED04':[media,servers],'MED03':[media,servers],'NEW-MED05':[servers,frames,paired,field,rc4,portfolio],
'NEW-PERF01':direct_evidence('ENG05'),'NEW-PERF02':[latency,servers,compile_site,pages]}
facts['NEW-A11Y01']+=[access,desk,race,route('release8/reader-events.json'),route('release8/patch-scope.json')]
facts['NEW-MED05']+=[race,panel,native]
facts['NEW-A11Y01']+=[panel,live,spoken,axmap,route('final/accessibility.json'),*direct_evidence('A11Y01'),*direct_evidence('A11Y02'),*direct_evidence('A11Y03'),*direct_evidence('A11Y04'),*direct_evidence('A11Y05')]
details['NEW-A11Y01']='Uji keyboard, fokus, kontras, zoom, reflow dan gerak terbatas selesai. Axe mencatat 0 serious dan 0 critical. Uji petik langsung Codex AI dengan Narrator dan Edge pada B13 EN mengonfirmasi nama dua kontrol, peran serta status expanded induk. Ucapan terakhir terpotong. Tidak mencakup pengesahan manusia atau ucapan ID.'
facts['NEW-UX02']+=[race]
facts['NEW-I18N01']+=[loc,access,desk,route('release8/language-structure.csv'),route('release8/semantic-notes.csv')]
for key in ('NEW-MED04','MED03'):facts[key]+=[route('release8/rights-trace.csv')]
for key in ('A11Y01','A11Y02','A11Y05','NEW-I18N02'):
    facts[key]=facts.get(key,direct_evidence(key))+[access,loc]
facts['VIS02']+=[check_rows('release/visual.json','pairs',28,'qa/visual8.py emergency/website')]
facts['NEW-I18N02']+=[check_browser('browser/copy-integrity.json','tests/copy-integrity.py')]
facts['ENG01']=[delivery,compile_site,reg]
details['ENG01']='Sumber hasil ekstraksi menghasilkan 3.180 berkas identik. Server uji hanya menyajikan keluaran statis.'
facts['NEW-A11Y02']=[ax,servers,readability,portfolio,keyboard,newex,panel]
details['NEW-A11Y02']='Tinjauan kendali media, nama aksesibel, takarir dan batas waktu serta label pada sampel dua bahasa. Ucapan pembaca layar terpisah.'
facts['NEW-TECH02']=[oldex,newex,*storage,panel]
for k in ['ENG06','ENG07','ENG08']:
    facts[k]=[oldex,newex,*storage,panel]
for k in holders:
    if 'PUB'in k:facts[k]=[env,servers,route('final/deployment/local.json')]
for k in changed:facts[k]=['src/curriculum/OWNER_RELEASE_REQUEST.txt',route('release8/owner-decisions.csv')]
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
    links+=['evidence/release8/execution.json','evidence/release/verified-results.csv']
    method=' | '.join(dict.fromkeys(checked[p]['command']for p in links if p in checked)) or 'Rekonsiliasi keputusan dan ruang lingkup'
    decisions.append(dict(id=k,group=t['category'],requirement=t['criterion'],expected=t['criterion'],required_evidence=t['evidence'],status_previous=before[k]['status'],status=status,assessment=description,method=method,reviewer='Codex AI',reviewed_utc=utc,environment=platform.platform()+' · loopback',website_sha256=site,evidence=' | '.join(links)))
assert len(decisions)==100 and len(set(r['id']for r in decisions))==100
for t in decisions:
    for k in t['evidence'].split(' | '):
        if 'execution.json'not in k:assert (R/k).is_file(),k
table(Y/'verified-results.csv',list(checked.values()))
dump(J/'execution.json',dict(website_sha256=site,utc=utc,completed_artifacts=list(checked.values()),unconfirmed=incomplete,direct_failures=failed,scope='UTC times of actual output files. Commands are relative to package root. Scripts beside qa/ are in tests/ unless a path is given. Use original input ZIPs, local FFmpeg and FFprobe and Playwright.'))
table(R/'ACCEPTANCE_GATES_REGISTER.csv',decisions)
table(F/'gate-results.csv',decisions)
dump(F/'gate-results.json',decisions)
table(F/'blockers.csv',[r for r in decisions if r['status']=='BLOCKED'])
index={r['id']:r for r in decisions}
totals=Counter(r['status']for r in decisions)
print('RESULT',totals,[(k,t['status'])for k,t in index.items()if t['status']in ('BLOCKED','FAIL')],flush=True)
technical=[r['id'] for r in decisions if r['group']=='technical' or r['id'].startswith(('ENG','A11Y'))]
tech_ok=all(index[k]['status']=='PASS' for k in technical) and not(incomplete or failed)
dump(Y/'decision.json',dict(website_sha256=site,utc=utc,decision='HOLD',engineering='GO LOCAL' if tech_ok else 'HOLD',engineering_scope=technical,predeployment='HOLD',product='HOLD',public_release='HOLD',project=totals))
table(J/'changes.csv',[dict(id=k,before=t['status_previous'],after=t['status'],website_sha256=site)for k,t in index.items()])
answer=[]
for t in rows(J/'investigation.csv'):
    k=t['id'];s=index[k]
    t.update(command=s['method'],expected=s['expected'],actual=s['assessment'],proof=s['evidence'],status=s['status'],utc=utc,website_sha256=site)
    if k.startswith('NEW-SRC'):t.update(action='Perbandingan isi, alasan per item, verifikasi asal dan penerapan dalam modul.',affected='evidence/final/source-member-ledger.csv | evidence/final/locale-review.csv | src/curriculum/fieldwork.json')
    if k=='NEW-I18N01':t.update(action='Koreksi bahasa versi, hasil tunggal dan metadata bahasa. Cocokkan semua versi dan uji meja telaah.',affected='src/build.py | src/static/js/search.js | src/academy.py | src/masterclass.py | review/')
    if k=='NEW-A11Y01':t.update(action='Perbaiki menu, urutan judul dan hubungan pesan validasi. Uji keyboard, axe, fokus dan kendali video. Dengarkan keluaran aktual Narrator di Edge dan cocokkan jejak B13.',affected='src/static/js/app.js | src/static/js/portfolio.js | src/build.py | src/static/css/education.css | review/')
    if 'MED'in k:t.update(action='Cocokkan hash aset dan bukti sumber. Periksa atribusi serta cakupan hak.',affected='MEDIA_RIGHTS_REGISTER.csv | evidence/release8/rights-trace.csv')
    if 'PUB'in k:t.update(action='Uji server lokal, penolakan akses privat, 404, Range dan kebijakan indeks. Tetap lokal.',affected='tests/serve.py | evidence/final/deployment/local.json')
    answer.append(t)
table(J/'resolution.csv',answer)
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
    if t['id']=='G11':t.update(explanation='27.600 ID dan 886 pasangan dipertahankan.')
    if t['id']=='G21' and index['NEW-A11Y01']['status']=='PASS' and index['NEW-A11Y02']['status']=='PASS':
        t.update(status='PASS',explanation='Uji petik Narrator EN aktual, pemeriksaan pengguna keyboard, struktur, media, kontras, zoom, reflow dan axe. Batas bukti pada matriks. Belum ada pengesahan manusia.',project_gates='NEW-A11Y01 NEW-A11Y02')
    if t['id']=='G21' and t['status']!='PASS':
        t.update(explanation='Bukti uji aksesibilitas belum lengkap.')
    if t['status']=='PASS':t['record']='ACCEPTANCE_GATES_REGISTER.csv' if t['id']!='G21' else axmap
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
table(J/'check-results.csv',[dict(path=t['artifact'],sha256=t['artifact_sha256'],website_sha256=site,count=t['measured'],test=t['check'])for t in checked.values()])
print('Tables',len(trace),len(checked),now())
