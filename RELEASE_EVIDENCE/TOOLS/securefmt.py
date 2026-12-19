from pre import *
from html import escape as esc
import importlib.util, re
from lxml import html
ROOT=C/'src';L=local=url=link=btn=shell=NAV=pth=None
s=importlib.util.spec_from_file_location('testsys',ROOT/'systems.py')
mod=importlib.util.module_from_spec(s);s.loader.exec_module(mod)
bad=['javascript:void(0)','data:text/plain,hello','file:///a','//example.org','https://a.invalid/ a','https://b.invalid/"><x>','http://example.org','https://a:b@example.org']
for v in bad:
 try:mod.safe(v)
 except ValueError:continue
 raise AssertionError(v)
samples=['<i>literal text</i>','**<script>text</script>**','[a <b>](https://example.org/test)','*<img src="example">*',chr(96)+'<img>'+chr(96),'[unfinished](hello <svg>','<button>literal</button>']
for sample in samples:
 result=html.fragment_fromstring(mod.fmt(sample),create_parent=True)
 assert not result.xpath('.//i|.//img|.//b|.//script|.//button|.//svg')
 if result.xpath('.//a'):assert result.xpath('.//a/@rel')==['noreferrer']
reviewed=[]
for f in (C/'website').glob('**/vibe-coding/systems/**/index.html'):
 d=html.fromstring(f.read_text(encoding='utf8'))
 assert not d.xpath('//script[not(@src)]|//iframe|//*[@onclick or @onload or @onerror]|//script[contains(@src,":")]')
 assert not d.xpath('//a[starts-with(@href,"https://") and not(@rel="noreferrer")]')
 assert not d.xpath('//pre//script|//pre//a|//pre//img')
 reviewed.append(f.relative_to(C/'website').as_posix())
assert len(reviewed)==100
js=(C/'website/js/systems.js').read_text(encoding='utf8')
assert js.count('fetch(')==1 and 'innerHTML'not in js and 'eval('not in js and 'http'not in js
write(E/'CANDIDATE/escaping.json',dict(at=now(),blocked_scheme_tests=bad,escaped_text_tests=samples,external_subresources=0,reviewed=reviewed,integrity=sha(ROOT/'systems.py'),js=sha(C/'website/js/systems.js')))
print(len(reviewed),'OK')

