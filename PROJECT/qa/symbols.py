"""Verify old symbol hashes against actual bytes and add explicit transfer checks."""
from common import *
import re
corpus=Path(sys.argv[1])/'GEN/genmedia-creative-studio-main'
frozen=rows(H/'genmedia-symbols.csv')
checklist=[
('JSON$|URL$|_DB$|_DIR$','PA04','Verify that an output location or endpoint never grants write access. Use only local test inputs.'),
('IMMUTABLE','PA10','Reject a rewrite that changes a locked slot, even if it improves the wording.'),
('MAGAZINE|REWRITER','PA10','Compare the edited brief against the original claims and required terms.'),
('PLACEMENT','PA27','Distinguish an acceptable garment position from a change in garment shape.'),
('MUSIC|AUDIO','PA39','Check duration and transition points independently of music and voice permissions.'),
('STORYBOARD|PLANNER|ASSEMBLER|SCRIPTWRITER|CREATIVE_BASE','PA30','Maintain object position across steps and reject a discontinuity before assembly.'),
('CHECKLIST|IMPROVEMENT','PA10','Freeze mandatory slots and verify that each proposed rewrite addresses a named failure.'),
('SANITIZATION','PA04','Remove sensitive information while preserving the task. Reject a sanitized version that silently changes a required detail.'),
('PAIRWISE','PA35','Swap A and B and check order effects. Inspect the underlying evidence and allow insufficient evidence.'),
('INTENT','PA33','Separate visible intent and reference constraints from visual attractiveness.'),
('REALIZATION','PA35','Require an actual clip and timestamps to assess motion. Withhold the score when only a script is supplied.'),
('EFFECTIVENESS|WEIGHT|JUDGE','PA35','Keep text quality, reference fidelity and observed output separate. A weight is a choice and cannot validate a missing score.'),
('VARIATION|EXTEND_VIDEO|VIDEO_PROMPT','PA33','Specify the one moving attribute and preserve the object across frames.'),
('IMAGE_DESCRIPTION|IMAGE_GENERATION','PA28','Distinguish an observation of the reference from the instruction for a new image.'),
('RUBRIC|DEFAULT_PROMPT|NUM_IMAGES_PROMPTS|PROMPT_TEMPLATE','PA15','Check coverage and item count before aggregation. Include a failed example and record why it failed.')]
out=[]
for item in frozen:
    path=corpus/item['path']
    start,end=map(int,item['locator'][1:].split('-'))
    fragment=''.join(read(path).splitlines(True)[start-1:end])
    assert sha(fragment.encode())==item['span'] and item['symbol']in fragment,(item['symbol'],item['path'])
    key,note=next((k,n)for regex,k,n in checklist if re.search(regex,item['symbol']))
    linked=[]
    for locale in ('id','en'):
        for which in ('module','lab','case'):
            dest=routes[item[which]][locale]
            assert (W/dest.partition('#')[0]).is_file(),dest
            linked.append(dest)
    out.append(dict(**item,member_sha256=digest(path),links=' | '.join(linked),transfer=key,criterion=note))
assert len(out)==61 and len(set(r['path'] for r in out))==27
table(E/'revision/genmedia.csv',out)
print('Rehashed 61 symbol ranges and checked',len(out)*6,'route references')
