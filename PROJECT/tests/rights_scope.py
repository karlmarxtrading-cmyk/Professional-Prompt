"""Release exposure register. Maintain the distinction between source-use evidence and consent to publish."""
from validate import *
z=E/'recovery';Q=E/'acquisition'
reg=rows(E/'media-rights.csv')
master={x['path']:x for x in rows(Q/'rights.csv')}
ind=get(Q/'independent-check.json')
# Independent source snapshot belongs to RC4. Verify that exact register, then independently rehash every delivered item below.
baseline=E.parent/'rc4/evidence/final'
assert ind['website_sha256']==get(baseline/'build_identity.json')['website_sha256']==get(E.parent/'release/baseline.json')['website_sha256']
assert digest(Q/'independent-check.json')==digest(baseline/'acquisition/independent-check.json')
assert {x['path']:x['sha256'] for x in reg}=={x['path']:x['sha256'] for x in rows(baseline/'media-rights.csv')}
current=treeID(tree(W))
assert current==get(E/'build_identity.json')['website_sha256']
assert len(reg)==len({r['path']for r in reg})==809+51+42
distinct=set();checked=[];missing=[]
for r in reg:
 p=r['path'];f=W/p
 assert f.stat().st_size==int(r['bytes']) and digest(f)==r['sha256'] and r['status']=='cleared_local' and r['basis']
 ref=r['reference'].split(' · ')[0].strip()
 if ref.startswith('exec-'):
  orig=next(q for q in get(D/'pilot.json') if q['receipt']==ref)
  ref='evidence/media/originals/'+orig['key']+'.png'
  assert (R/ref).is_file() and digest(R/ref)==orig['sha256']
 proof=digest(R/ref) if (R/ref).is_file() else ''
 if not proof:missing.append(ref)
 if p.startswith('archive/'):assert master[p]['sha256']==r['sha256'] and master[p]['basis']==r['basis']
 role=r['role'];voice='No audio component';music='No audio component';portrait='No individual release inferred'
 if role=='brand':risk='Owner-supplied identity. Request an express brand and publishing decision.'
 elif role=='font':risk='Keep font licence with redistributed files. Do not infer permission for the Jago name.'
 elif p.startswith('edition4/'):
  risk='Preserve source credit, licence, file identity and change notice. Dataset grants do not clear marks, consent, generated people or publicity. See rc4/rights-review.csv.'
  if role=='study_video':voice=music='No audio stream. Both source and released derivative checked in rc4/derivatives.json.'
 elif p.startswith('field/'):
  risk='CC0 or CC BY as individually registered. Preserve creator, prompt, input panel, source and licence. Synthetic faces are not identity releases. No approval for publicity.'
  if role=='study_video':voice=music='No audio stream as checked in final-review/derivatives.json'
 elif role=='generated_video' or p.startswith('archive/V'):
  risk='Synthetic characters. Check likeness, cultural context and poster use before external distribution.'
  portrait='No individual releases. Dataset declaration does not establish likeness consent.'
  if role=='generated_video':voice=music='No audio stream in source, see acquisition/video-probe.json and tests/verify_selection.py'
 elif role in ['listening_mix','narration_excerpt']or p.startswith('sound/'):
  risk='Retain source, licence, derivative and attribution notes. Check voice-use context with the owner.'
  voice='Gibransyah, recorded narration, CC BY 3.0. No endorsement or voice-cloning rights inferred.'
  music='See sound/sources.json for recording and composition' if role=='listening_mix' else 'No separate musical work in narration or text track'
 elif role in ['screen_recording','screenshot','caption'] or p.startswith('assets/media/screen-'):
  risk='First-party demo or text derivative. Keep capture, project and audio cue provenance.'
  if role=='screen_recording':voice='Interface only, no narration';music='Two original cue tones'
 elif p.startswith('archive/G'):risk='Keep individual prompt and output attribution and derivative notice with CC BY material.'
 elif p.startswith('archive/'):risk='Check named styles, trademarks and recognizability per use. Dataset terms do not clear other interests.'
 else:risk='Review the specific image and its brief before using it as an endorsement or advertisement.'
 checked.append({**r,'resolved_path':ref,'reference_sha256':proof,'voice_check':voice,'music_check':music,'likeness_check':portrait,'publication_review':risk,'public_authorization':'WITHHELD','reviewed_utc':now})
 distinct.add(r['sha256'])
assert len([r for r in checked if r['role']=='generated_video'])==74
assert not missing,missing
table(z/'release-rights.csv',checked)
summary=dict(website_sha256=current,original_custody_sha256=ind['website_sha256'],time=now,items=len(checked),unique_hashes=len(distinct),resolved_local_evidence=sum(bool(r['reference_sha256'])for r in checked),unresolved=sorted(set(missing)),public_authorized=0,by_role=dict(collections.Counter(x['role']for x in checked)),scope='Local study. An attribution record cannot grant permission for publicity, voice, brand or indexing. No item was published.')
dump(z/'release-rights.json',summary)
print(summary)
