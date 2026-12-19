"""Run the complete private DAIR subset validation, offline, with the Python standard library."""
import os
import platform
from datetime import datetime,timezone
from audit import *
from review import export

# The optional refresh regenerates the two decision tables only in this evidence directory.
export('--refresh' not in sys.argv)
import verify
import fixtures
import transfers

def result():
    s=json.loads(read(base/'static-check.json'))
    pages=sorted({route.split('#')[0]for r in verify.support for route in (r['id_route'],r['en_route'])} |
                 {verify.routes[r['target']][loc] for r in verify.decided.values() for loc in ('en','id')})
    assert len(verify.support)==1712 and len(verify.published)==18
    assert len(verify.bindings)==56
    assert len(fixtures.checks)==173 and len(transfers.reports)==18
    assert {r['digest']for r in fixtures.checks} <= verify.queue.keys()
    site_excerpt={route:sha((W/route).read_bytes())for route in pages}
    report=dict(utc=datetime.now(timezone.utc).isoformat(timespec='seconds'),
                platform=platform.system(),python=platform.python_version(),
                command='python -B -X utf8 run.py',scope='DAIR subset verification only. Hashes for pages read in this review do not replace the release-wide manifest.',
                source_queue_sha256=sha((B/'dair-remaining.csv').read_bytes()),
                release_inputs_sha256={'src/curriculum/fieldwork.json':sha((E/'src/curriculum/fieldwork.json').read_bytes()),
                  'website/data/routes.json':sha((W/'data/routes.json').read_bytes())},
                static=s,source_fixture_checks=len(fixtures.checks),
                source_files_with_independent_checks=len({t['source']for t in fixtures.checks}),
                bilingual_answer_reviews=len(transfers.reports),
                checks_sha256={p:sha((base/p).read_bytes())for p in ('fixture-checks.csv','teaching-checks.csv','contract.json','anchor_rules.txt')},
                static_pages_read=len(pages),static_page_hashes=site_excerpt)
    dump(base/'verification-report.json',report)
    print('Checked',len(pages),'rendered pages and all digest bindings.')
if __name__=='__main__':result()
