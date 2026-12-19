"""Reconcile a historical survey with this intake and verify English corrections in the built HTML."""
from validate import *
def check_source(raw):
 survey=rows(R/'evidence/source/genmedia-survey.csv')
 paths={q['path']:q for q in rows(E/'source-member-ledger.csv') if q['source']=='GEN'}
 queue={q['path']:q for q in rows(E/'genmedia-queue.csv')}
 prior=collections.defaultdict(list)
 for q in rows(E/'priority.csv'):prior[q['path']].append(q)
 names=set();outputs=[]
 for item in survey:
  key='genmedia-creative-studio-main/'+item['path']
  assert key not in names and item['disposition'] and item['reason_or_record_ids']
  names.add(key);path=raw/'GEN'/key
  digest1=digest(path)
  assert digest1==paths[key]['sha256']==item['sha256'] and path.stat().st_size==int(item['bytes'])
  if key in queue:assert digest1==queue[key]['sha256']
  syms=prior.get(key,[])
  targets=sorted({r['module'] for r in syms})
  for label in targets:assert label in get(W/'data/routes.json')
  decision='reviewed priority symbol mapping' if syms else 'historical disposition verified against same bytes'
  outputs.append(dict(path=key,sha256=digest1,legacy_candidate=item['candidate'],survey_disposition=item['disposition'],rationale=item['reason_or_record_ids'],in_extended_review=key in queue,ledger_disposition=paths[key]['disposition'],queue_suggestion=queue.get(key,{}).get('target',''),symbols=' | '.join(r['symbol']+' '+r['locator'] for r in syms),module=' '.join(targets),status=decision,limitation='Scoped to SRC07 survey. A candidate or a byte match does not close NEW-SRC02 or NEW-SRC03.',reviewer='Codex reconciliation',timestamp=now))
 assert names==set(paths) and len(names)==1410
 assert set(prior)<=names and set(queue)<=names and len(queue)==559
 assert sum(r['legacy_candidate']=='True' for r in outputs)==186
 table(E/'genmedia-recheck.csv',outputs)
 print('Verified',len(outputs),len(queue),len(prior))
def check_edits():
 routes=get(W/'data/routes.json');edits=get(D/'english-corrections.json')
 logs=[]
 for k,blocks in get(D/'blocks.json').items():
  if not k.startswith('curriculum:'):continue
  dest=routes['lesson:'+k.split(':')[1]]['en'];text=(W/dest).read_text(encoding='utf8')
  for b in blocks:
   pairs=edits.get(b['anchor'],[])
   if not pairs:continue
   orig=b['content']['en'];expected=orig
   for a,z in pairs:
    assert a in expected;expected=expected.replace(a,z)
    logs.append(dict(page=dest,anchor=b['anchor'],index=b['index'],prior=a,correction=z,source_digest=sha(orig.encode()),checked=now,reviewer='Codex English table and heading review'))
   assert expected in text and orig not in text,b['anchor']
 assert len(edits)==60 and len(logs)==99
 table(E/'english-corrections.csv',logs)
 print('English corrections',len(logs),len(set(r['page'] for r in logs)))
if __name__=='__main__':
 check_edits();check_source(P(sys.argv[1]))
