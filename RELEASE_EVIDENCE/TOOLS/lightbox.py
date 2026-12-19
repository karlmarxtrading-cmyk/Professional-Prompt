from browser import *
m=read(out/'views.json')
assert len(m['findings'])==2 and not m['errors']
err=[];entries=[]
with browser() as (b,u):
 for k,l,info in m['findings']:
  assert k=='case'and info['broken']==[''] and all(info['checks'])
  p=b.new_page(viewport=dict(width=320,height=850));audit(p,err)
  assert p.goto(u+common.routes[k][l]).ok
  assert p.locator('dialog:not([open]) img#lightbox-img:not([src])').count()==1
  count=p.locator('[data-lightbox]').count();assert count>0
  for i in range(count):
   a=p.locator('[data-lightbox]').nth(i);a.click();p.wait_for_selector('#lightbox[open]')
   assert p.eval_on_selector('#lightbox-img','async n=>{await n.decode();return !!n.naturalWidth && !!n.alt}')
   entries.append([k,l,i,p.get_attribute('#lightbox-img','src')]);p.keyboard.press('Escape')
   p.wait_for_selector('#lightbox',state='hidden');assert a.evaluate("e=>e===document.activeElement")
  p.close()
write(out/'lightbox.json',dict(at=now(),trigger='empty URL is an uninitialized closed dialog',decoded=entries,errors=err))
assert not err;print('OK',len(entries))

