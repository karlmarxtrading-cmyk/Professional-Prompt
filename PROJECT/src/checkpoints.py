"""Single-source, paired lesson checks. Source paths are identifiers, never executed."""
from pathlib import Path
from html import escape
from functools import lru_cache

ORIGINS = {
    'DAIR':'DAIR.AI · Prompt Engineering Guide',
    'GEN':'GenMedia Creative Studio',
    'NANO':'Awesome Nano Banana Images',
    'ANTH':'Anthropic · Prompt Engineering Interactive Tutorial',
    'SKILL':'Agent Skills'
}

@lru_cache(maxsize=1)
def checkpoints():
    path=Path(__file__).parent/'curriculum'/'checkpoints.txt'
    data={}
    for row in path.read_text(encoding='utf-8').splitlines():
        values=row.split('|')
        if len(values)!=9 or not all(x.strip() for x in values):
            raise ValueError('Incomplete course checkpoint')
        key,source,member,ti,te,qi,qe,ai,ae=values
        if key in data or source not in ORIGINS or '..' in member.split('/'):
            raise ValueError(key)
        data[key]=(source,member,(ti,te),(qi,qe),(ai,ae))
    return data

def challenge(key,localize):
    item=checkpoints().get(key)
    if not item:
        return ''
    origin,member,title,question,answer=item
    def text(pair):
        return escape(localize(*pair))
    label=text(('Uji keputusan','Decision check'))
    cue=text(('Bandingkan jawaban','Compare your answer'))
    credit=text(('Latihan tertulis orisinal. Rujukan konsep','Original written exercise. Concept source'))
    return (
        f'<section class="fold" id="check-{key}" aria-labelledby="check-title-{key}">'
        f'<h3 id="check-title-{key}">{label} · {text(title)}</h3>'
        f'<p>{text(question)}</p>'
        f'<details class="fold inline-details"><summary>{cue}<span class="sr-only"> · {text(title)}</span></summary>'
        f'<p>{text(answer)}</p>'
        f'<small>{credit} · {escape(ORIGINS[origin])} · <bdi>{escape(member.split("/")[-1])}</bdi></small>'
        '</details></section>')
