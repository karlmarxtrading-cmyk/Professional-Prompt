from browser import *
with browser() as (b,u):
 p=b.new_page(viewport=dict(width=320,height=780))
 for k in ('SX','SX-start','MC','home','find'):
  p.goto(u+common.routes[k]['id']);p.evaluate("document.documentElement.style.fontSize='200%'")
  p.evaluate("document.fonts.ready");p.wait_for_timeout(180)
  print(k,p.evaluate("""()=>[document.documentElement.scrollWidth,[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>321 && !e.closest('pre,.mc-scroll,.table-wrap')).slice(0,8).map(e=>[e.tagName,e.id,e.className,e.clientWidth,Math.floor(e.getBoundingClientRect().right)]),[...document.querySelector('.header-inner').children].map(e=>[e.className,e.clientWidth])]"""))
  p.screenshot(path='zoom-'+k+'.png')

