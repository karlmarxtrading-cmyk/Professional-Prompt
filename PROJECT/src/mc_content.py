"""Read only the supported teaching markup. Never evaluate HTML, templates or prompts."""
from pathlib import Path
from html import escape
from functools import lru_cache
import re

ROOT = Path(__file__).parent / 'curriculum'
SOURCE = {'id': next(ROOT.glob('JAGO*.md')), 'en': ROOT / 'English.md'}
PROGRAM = 'PROFESSIONAL VIBE CODING — FROM IDEA TO PRODUCTION'
EXERCISES = [line.split('|') for line in (ROOT / 'practice.txt').read_text(encoding='utf-8').splitlines()]
assert len(EXERCISES) == 20 and all(len(item) == 14 for item in EXERCISES)

def field(ch, key, lang):
    index = {'short':2, 'goal':4, 'question':6, 'a':8, 'b':10, 'why':12}[key]
    return EXERCISES[ch-1][index + (lang == 'en')]

@lru_cache(maxsize=2)
def chapters(lang):
    text = SOURCE[lang].read_text(encoding='utf-8-sig')
    result = [{'title':PROGRAM, 'sections':[['',[]]]}]
    inside = False
    for line in text.splitlines():
        if line.startswith(chr(96)*3):
            inside = not inside
        if not inside:
            m = re.match(r'^## (\d+)\. (.+)$', line)
            if m:
                assert int(m[1]) == len(result)
                result.append({'title':m[2], 'sections':[['',[]]]})
                continue
            if line.startswith('### ') or line.startswith('## '):
                result[-1]['sections'].append([line.lstrip('# '), []])
                continue
            if line.startswith('# ') or line=='---':
                continue
        result[-1]['sections'][-1][1].append(line)
    assert not inside and len(result)==21
    return result

def inline(text):
    s = escape(text)
    s = re.sub(chr(96)+r'([^'+chr(96)+r']+)'+chr(96),r'<code>\1</code>',s)
    s = re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
    s = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<em>\1</em>',s)
    return re.sub(r'https://(?:asvs\.owasp\.org|www\.w3\.org|csrc\.nist\.gov)/[A-Za-z0-9/_.-]*',
                  lambda m:f'<a href="{m[0]}" rel="noreferrer">{m[0]}</a>',s)

def blocks(lines):
    pos=0
    while pos < len(lines):
        s=lines[pos].strip()
        pos+=1
        if not s:
            continue
        if s.startswith(chr(96)*3):
            end=lines.index(chr(96)*3,pos)
            yield ('code',s[3:],'\n'.join(lines[pos:end]))
            pos=end+1
            continue
        if s.startswith('|'):
            table=[s]
            while pos<len(lines) and lines[pos].startswith('|'):
                if not re.fullmatch(r'[| :\-]+',lines[pos]):
                    table.append(lines[pos])
                pos+=1
            cells=[[t.strip() for t in row.strip().strip('|').split('|')] for row in table]
            assert len({len(row) for row in cells})==1,table
            yield ('table',cells[0],cells[1:])
            continue
        patterns=[('ul',r'^- '),('ol',r'^\d+\. '),('quote',r'^> ?')]
        for kind,pattern in patterns:
            if re.match(pattern,s):
                content=[re.sub(pattern,'',s)]
                while pos<len(lines) and re.match(pattern,lines[pos]):
                    content.append(re.sub(pattern,'',lines[pos]))
                    pos+=1
                yield (kind,'',content)
                break
        else:
            q=re.match(r'^\*\*(\d+)\.\*\* (.+)',s)
            if q:
                while not lines[pos].strip():
                    pos+=1
                a=re.match(r'^\*\*(?:Jawaban|Answer):\*\* (.+)',lines[pos])
                assert a
                yield ('question',int(q[1]),[q[2],a[1]])
                pos+=1
            else:
                yield ('p','',s)

def content(ch,lang):
    for title,lines in chapters(lang)[ch]['sections']:
        for block in blocks(lines):
            yield block

def table_items(ch,lang):
    return [r for tag,_,rows in content(ch,lang) if tag=='table' for r in rows]

def verify():
    for ch in range(21):
        a,b=[chapters(l)[ch] for l in SOURCE]
        assert len(a['sections'])==len(b['sections']), ch
        for name in ['table','question','code']:
            counts=[[len(v) if name=='table' else key for t,key,v in content(ch,l) if t==name] for l in SOURCE]
            assert counts[0]==counts[1],(ch,name,counts)
    for l in SOURCE:
        ids=[r[0] for r in table_items(10,l)if re.fullmatch(r'G\d\d',r[0])]
        assert ids==[f'G{i:02}' for i in range(1,51)]
        assert sum(t=='question' for t,_,_ in content(19,l))==20
        assert len(table_items(20,l))==31
    assert [v[:2]for v in table_items(10,'id')[:50]]==[v[:2]for v in table_items(10,'en')[:50]]

if __name__=='__main__':
    verify()
    for i in range(21):
        print(i,chapters('en')[i]['title'],len(chapters('en')[i]['sections']),sum(1 for t,_,_ in content(i,'en')if t=='code'))
