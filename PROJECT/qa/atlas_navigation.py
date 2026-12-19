"""Language switching with active fragment, visible name, direction and native disclosure state."""
from common import *
from playwright.sync_api import sync_playwright
from checkpoints import checkpoints
B=E/'revision';errors=[];states=[]
with serving()as base,sync_playwright()as pw:
    browser=pw.chromium.launch()
    c=browser.new_context(viewport={'width':360,'height':800},reduced_motion='reduce')
    p=c.new_page()
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('request',lambda r:errors.append(r.url)if not r.url.startswith(base)else None)
    p.set_default_timeout(6000)
    for k,(src,member,t,q,a) in checkpoints().items():
        for lang,other in [('id','en'),('en','id')]:
            path=routes['methods'][lang];fragment='#check-'+k
            desired=base+routes['methods'][other]
            start=base+path+'?sample=1'+fragment
            if p.url!=start:
                result=p.goto(start)
                assert (result is None and p.url==start) or (result and result.ok)
            assert p.url==start
            assert p.locator('link[hreflang="'+other+'"]').evaluate('e=>e.href')==desired
            switch=p.locator('a[data-locale="'+other+'"]')
            expected=desired+'?sample=1'+fragment
            assert switch.evaluate('e=>e.href')==expected
            switch.click()
            p.wait_for_url(expected)
            assert p.locator('html').get_attribute('lang')==other
            field=p.locator(fragment)
            choice=field.locator('summary')
            assert t[other=='en']in field.locator('h3').inner_text()
            cdp=c.new_cdp_session(p)
            try:
                cdp.send('Accessibility.enable')
                node=cdp.send('DOM.querySelector',{'nodeId':cdp.send('DOM.getDocument')['root']['nodeId'],'selector':fragment+' summary'})['nodeId']
                def ax():
                    data=cdp.send('Accessibility.getPartialAXTree',{'nodeId':node,'fetchRelatives':False})['nodes'][0]
                    assert not data['ignored']
                    props={q['name']:q['value']['value']for q in data['properties']if 'value'in q['value']}
                    return dict(role=data['role']['value'],name=data['name']['value'],expanded=props['expanded'])
                choice.focus();before=ax()
                choice.press('Space')
                assert field.locator('details p').is_visible()
                after=ax()
                assert not before['expanded']and after['expanded']and t[other=='en']in after['name']
                choice.press('Enter')
                assert not field.locator('details p').is_visible() and choice.evaluate('e=>document.activeElement===e')
                states.append(dict(source=lang,destination=other,query='sample=1',anchor=fragment,closed=before,opened=after))
            finally:
                cdp.detach()
    c.close();browser.close()
dump(B/'navigation.json',dict(utc=now(),website_sha256=stamp(),states=states,errors=errors,scope='Chromium accessibility tree with real keyboard and locale controls. No human screen reader session.'))
assert not errors and len(states)==42
print('Locale and AX transitions',len(states))
