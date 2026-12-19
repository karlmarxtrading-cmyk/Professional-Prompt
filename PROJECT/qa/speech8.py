"""Reconcile a completed, supervised Narrator session with current browser results.
This script checks evidence consistency. It has no audio input and cannot assess speech.
"""
from common import *
J=E/'release8';F=E/'final';X=E/'release7'
site=stamp()
assert site==get(F/'build_identity.json')['website_sha256']
def bound(p):
    t=get(p)
    assert t['website_sha256']==site and not t.get('errors'),p
    return t
sample=bound(J/'reader-listening.json')
trace=bound(J/'reader-live-events.json')
assert sample['trace_sha256']==digest(J/'reader-live-events.json')
assert sample['session_utc']==[trace['started'],trace['ended']]
assert trace['version'] in sample['browser']
assert sample['route']==get(W/'data/routes.json')['PA08']['en'].lstrip('/')+'#fieldwork-B13'
events=trace['events']
obs=sample['observations']
assert [t['event_index']for t in obs]==[3,4,7,8]
assert all(t['assessment']=='MATCH'for t in obs[:3]) and obs[3]['assessment']=='INCONCLUSIVE_SPEECH_END'
assert [t['input']for t in obs]==[a[0]for a in sample['input_offsets_ms']]
assert sample['sample']['pcm_duration_seconds']>0
for row in obs:
    t=events[row['event_index']]
    assert t['time']==row['dom_utc']and t['lang']=='en'and t['anchor']=='fieldwork-B13'
    assert t['kind']==row['dom_event']and t['state']==row['dom_state']
assert events[3]['kind']=='focusin'and events[3]['name'].startswith('Compare your answer')
assert events[4]['kind']=='toggle'and events[4]['state']and events[4]['name'].startswith(events[3]['name'])
assert events[7]['kind']=='focusin'and events[7]['name']=='Check the boundary before asking for a proof'
assert events[8]['kind']=='toggle'and not events[8]['state']
assert 'disclosure triangle' in obs[2]['heard']and 'expanded' in obs[2]['heard']
log=get(J/'process-log.json')
assert log['website_sha256']==site and not log['nonzero']
done={c['name']for c in log['finished'] if c['code']==0}
def browser(k):
    p=E/'browser'/(k+'.json')
    name={'interaction':'interaction.py','contrast-zoom':'contrast-zoom.py'}.get(k,'browser.py '+k)
    assert name in done
    v=get(p)
    assert not (v.get('normal_console_errors') or v.get('external_requests'))
    assert v['checks']and all(a['pass']for a in v['checks']),k
    return v
a=browser('axe')['measurements']['axe']
assert len(a)>0 and not any(item[-1]['violations']for item in a)
b=bound(J/'access8.json');assert len(b['axe'])==22 and not b['violations']
fw=bound(X/'fieldwork.json');assert len(fw['checks'])==108 and not any(c[-1]for c in fw['checks'])
key=get(F/'parity/keyboard.json')['states']
assert all(x['count']==x['reached'] and not x['unseen'] and not x['unconfirmed'] for x in key)
tests=[]
def add(subject,observation,proof,limit):
    paths=['evidence/'+k for k in proof.split()]
    assert all((R/k).is_file() for k in paths)
    tests.append(dict(criterion=subject,observed=observation,scope=limit,proof=' | '.join(paths),utc=now(),website_sha256=site))
add('Keyboard and focus',str(sum(s['reached']for s in key))+' elements reached in '+str(len(key))+' states','final/parity/keyboard.json browser/interaction.json release8/access8.json','Tab, keyboard activation and mobile menu return on the tested pages')
assert sum(t['gate']=='A11Y02'for t in browser('interaction')['checks'])==28
z=browser('contrast-zoom')['checks']; lay=browser('layout')['checks']
assert sum(t['gate']=='A11Y03'for t in z)==4 and sum(t['gate']=='A11Y04'for t in z)==3
assert sum(t['gate']=='A11Y04'for t in lay)==8
add('Contrast, zoom, reflow','Four overlay contrast combinations, three Firefox zoom and size checks, eight reflow checks','browser/contrast-zoom.json browser/layout.json browser/axe.json','Includes emulation and Firefox pixel preferences. No physical device claim.')
eng=browser('engines')['checks']
assert sum(t['gate']=='A11Y05'for t in eng)==12 and sum('navigation/filter/lab/lightbox/reflow' in t['case'] for t in eng)==12
add('Dialogs and reduced motion','12 focus returns and 12 reduced-motion media query and scroll checks','browser/engines.json','Three engines × two locales × two viewport widths')
add('Structure, labels and media','Labels and heading comparisons, 48 media interactions, 752 exercise states','release8/nonreg.json release8/access8.json release8/panel8.json release7/fieldwork.json final/recovery/accessible.json revision/frames.json','Includes automated checks. Hearing and timing perception not assessed.')
add('Axe','Zero serious or critical results in '+str(len(a))+' base, 108 fieldwork and 22 targeted scans','browser/axe.json release7/fieldwork.json release8/access8.json','Inconclusive rules counted separately in evidence/final/accessibility.json')
add('Screen reader spot tests','Observed two controls with spoken name and context. Parent role and expanded state audible.','release8/reader-live-events.json release8/reader-listening.json','Direct AI listening. EN only. Final collapsed announcement incomplete. No human sign-off.')
table(J/'accessibility-matrix.csv',tests)
print('Evidence reconciled',site,len(tests),len(obs),len(a))
