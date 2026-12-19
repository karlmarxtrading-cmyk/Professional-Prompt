"""Keyboard-only actions. Browser navigation sets the initial route. No synthetic focus or clicks."""
from validate import *
from playwright.sync_api import sync_playwright
z=E/'parity';routes=get(W/'data/routes.json')
api=server();threading.Thread(target=api.serve_forever,daemon=True).start();states=[];errors=[]
base='http://127.0.0.1:%d/'%api.server_port
def visit(k):p.goto(base+routes[k][lang]);p.evaluate("document.fonts.ready")
def until(s):
 for _ in range(140):
  if p.evaluate(s):return
  p.wait_for_timeout(50)
 raise AssertionError(s)
def active(s):return p.evaluate("s=>document.activeElement.matches(s)",s)
def tab(s):
 for j in range(110):
  if active(s):break
  key('Tab')
 assert active(s),s
 assert p.evaluate("getComputedStyle(document.activeElement).outlineStyle!=='none'"),s
def capture(path):
 p.wait_for_timeout(120)
 p.screenshot(path=z/(path+'-'+lang+'.jpg'),quality=80)
 states.append(dict(key=path,language=lang,active=p.evaluate('document.activeElement.outerHTML.slice(0,160)'),passed=True))
try:
 with sync_playwright()as w:
  b=w.chromium.launch()
  for lang in ('id','en'):
   p=b.new_page(viewport=dict(width=390,height=844),color_scheme='dark'if lang=='en' else 'light',reduced_motion='reduce')
   p.on('pageerror',lambda e:errors.append(str(e)));key=p.keyboard.press;q=p.locator
   visit('home');tab('.menu-toggle');key('Enter')
   assert active('#site-menu a');capture('menu')
   key('Escape');assert active('.menu-toggle') and not q('#site-menu').is_visible()
   visit('case');tab('[data-lightbox]');key('Enter')
   assert active('#close-lightbox');capture('dialog')
   key('Escape');until("document.activeElement.hasAttribute('data-lightbox')")
   visit('library');until("document.querySelector('#results-count').textContent.includes('/')")
   tab('#query');p.keyboard.type('P098')
   until("document.querySelector('#results a').getAttribute('href').includes('p098')")
   tab('#results a');capture('result')
   key('Enter');p.wait_for_url(base+routes['rec:P098'][lang])
   assert 'HTML output' in q('#translation').inner_text()
   visit('PA05')
   tab('.jc-check input');p.keyboard.type('{}');key('Tab');assert active('[data-try]');key('Enter')
   assert q('.jc-check').first.get_attribute('data-outcome')=='review'
   key('Tab');assert active('[data-clear]');key('Enter');assert active('.jc-check input')
   p.keyboard.type('{"seats":2}');key('Tab');key('Enter')
   assert q('.jc-check').first.get_attribute('data-outcome')=='match';capture('feedback')
   visit('PA38');tab('#jc-control');assert q('#jc-vtt').is_disabled()
   key('ArrowLeft');key('ArrowLeft');key('Tab');assert active('#jc-vtt')
   with p.expect_download() as dl:key('Enter')
   assert dl.value.path().read_text(encoding='utf8')==q('#jc-spec').text_content()
   capture('captions')
   visit('V01');tab('#jf-play');key('Enter')
   until('Array.from(document.querySelectorAll("video")).every(e=>e.currentTime>0)')
   tab('#jf-pause');key('Space');assert q('video').evaluate_all('a=>a.length===2&&a.every(e=>e.paused)')
   capture('pause');key('Shift+Tab');assert active('#jf-play')
   p.close()
  b.close()
finally:
 api.shutdown();api.server_close()
 dump(z/'keyboard-work.json',dict(website_sha256=treeID(tree(W)),when=now,states=states,errors=errors))
assert not errors and len(states)==12
print(len(states),errors)
