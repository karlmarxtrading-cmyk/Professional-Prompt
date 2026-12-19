"""Only synthetic fixtures in a fresh isolated browser. No reviewer data or claims."""
from review import *
from playwright.sync_api import sync_playwright,expect
import tempfile
start=now()
verified=[];errors=[];audit=[];requests=[]
assert len(routes)==936 and sum(k.startswith('SX') for k in routes)==50
with desk()as host,sync_playwright() as pw:
    threading.Thread(target=host.serve_forever,daemon=True).start()
    base=f'http://127.0.0.1:{host.server_port}/'
    b=pw.chromium.launch()
    api=pw.request.new_context(base_url=base)
    for url in ('/evidence/','/_review/README_OWNER.md','/_review/pair?../','/_review/pair?936','/src/build.py','/_review/%2E%2E/qa/review.py'):
        assert api.get(url).status==404,url
    assert api.get('/_review/',headers={'Host':'elsewhere.invalid'}).status==400
    assert api.post('/_review/').status==501
    for w,t in [(320,'dark'),(1280,'light')]:
        p=b.new_page(viewport={'width':w,'height':850},color_scheme=t)
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.on('request',lambda req:requests.append(req.url)if not req.url.startswith((base,'blob:'))else None)
        assert p.goto(base+'_review/').ok
        expect(p.locator('#text-en')).not_to_be_empty(timeout=25000)
        assert p.locator('#page option').count()==936
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
        assert p.locator('#download').is_disabled()
        p.locator('#find').fill('rec:P098')
        expect(p.locator('#text-en')).to_contain_text('[FILE]',timeout=25000)
        assert p.locator('#id').get_attribute('href')=='/'+routes['rec:P098']['id']
        assert p.locator('#en').get_attribute('href')=='/'+routes['rec:P098']['en']
        p.locator('#locale').press('Enter')
        assert p.locator('html').get_attribute('lang')=='en'
        p.locator('#find').fill('ZZZQQ7788')
        assert p.locator('#id').is_hidden() and p.locator('form button').is_disabled()
        p.locator('#find').fill('PA08')
        expect(p.locator('#text-en')).to_contain_text('Check the boundary',timeout=25000)
        p.locator('#kind').select_option('reader')
        assert 'spoken'in p.locator('#observed').text_content()
        for k in ('reviewer','env','step','actual'):
            p.locator('#'+k).fill('TEST ONLY <script>throw Error()</script>')
        p.locator('#outcome').select_option('unclear')
        p.locator('form button').press('Enter')
        assert p.locator('#download').is_disabled()
        p.locator('#human').press('Space')
        p.locator('form button').press('Enter')
        assert p.locator('#log li').count()==1 and not p.locator('#log script').count()
        with p.expect_download()as dl:p.locator('#download').press('Enter')
        obj=get(dl.value.path())
        assert obj['site']==host.info['site'] and len(obj['notes'])==1 and obj['notes'][0]['key']=='PA08'
        dl.value.delete()
        p.reload()
        expect(p.locator('#text-en')).not_to_be_empty(timeout=25000)
        def restore(data):
            p.locator('#restore').set_input_files(dict(name='test.json',mimeType='application/json',buffer=json.dumps(data).encode()))
            expect(p.locator('#restore')).to_have_value('',timeout=25000)
        restore(dict(obj,site='0'*64));assert not p.locator('#log li').count()
        restore(dict(obj,notes=[dict(obj['notes'][0],human=False)]));assert not p.locator('#log li').count()
        restore(dict(obj,notes=[dict(obj['notes'][0],actual=' ')]));assert not p.locator('#log li').count()
        restore(obj);restore(obj)
        assert p.locator('#log li').count()==1
        p.evaluate(read(R/'tests/vendor/axe.min.js'))
        a=p.evaluate("""async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return {violations:r.violations.map(v=>[v.id,v.impact,v.nodes.map(n=>n.target)]),passes:r.passes.length}}""")
        audit.append(a)
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
        p.close()
        verified.append([w,t])
    b.close();host.shutdown()
result=dict(website_sha256=host.info['site'],started=start,ended=now(),verified=verified,axe=audit,errors=errors,external=requests,desk=tree(R/'review'),server=digest(R/'qa/review.py'),scope='Form, language links, local navigation, required fields, inert import, build mismatch, invalid record, deduplication, 6 private paths, Host, POST. Ephemeral synthetic fixtures only. No human assessment.')
dump(E/'release8/desk-test.json',result)
print(verified,audit,errors,requests)
assert not errors and not requests and not any(x['violations']for x in audit)
