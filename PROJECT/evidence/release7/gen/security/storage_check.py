"""Benign local regression suite. Fulfill all website requests directly from approved build files.
Usage: python -B storage_check.py PATH_TO_WEBSITE --output CHECKS.json [--overlay PROPOSED_JS_DIR]
No server or network connection is required. Use only with the trusted first-party build.
"""
import argparse
import hashlib
import json
import mimetypes
import os
from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright

args = argparse.ArgumentParser()
args.add_argument('website', type=Path)
args.add_argument('--output', type=Path, default=Path(__file__).with_name('storage-check.json'))
args.add_argument('--overlay', type=Path)
args.add_argument('--engine', choices=('chromium', 'firefox', 'webkit'), default='chromium')
opt = args.parse_args()
root = opt.website.resolve()
# Intercept every page request without starting any local HTTP process.
origin = 'http://127.0.0.1:18531'
policy = (root / '_headers').read_text(encoding='utf-8')
csp = next(x.split(':', 1)[1].strip() for x in policy.splitlines() if x.strip().lower().startswith('content-security-policy:'))
changes = {'js/' + f: opt.overlay.resolve() / f for f in ('app.js','theme.js','demos.js')} if opt.overlay else {}
routes = json.loads((root / 'data/routes.json').read_text(encoding='utf-8-sig'))
errors, refused, results = [], [], []
script_hashes = {}
config = dict(mode='intercepted first-party static files', engine=opt.engine, overlay=bool(changes))

def route_assets(route, request):
    uri = urlsplit(request.url)
    if uri.scheme + '://' + uri.netloc != origin or request.method != 'GET':
        refused.append('non-local or non-GET')
        route.abort()
        return
    name = unquote(uri.path).lstrip('/')
    f = changes.get(name)
    if f is None:
        f = (root / name).resolve()
        if not f.is_relative_to(root):
            refused.append('outside public root')
            route.abort()
            return
    if not f.is_file():
        if name != 'favicon.ico':
            refused.append('missing asset')
        route.fulfill(status=404, body='')
        return
    body = f.read_bytes()
    mime = {'.js':'text/javascript', '.css':'text/css', '.html':'text/html', '.woff2':'font/woff2'}.get(f.suffix)
    if f.suffix == '.js':
        script_hashes[name] = hashlib.sha256(body).hexdigest()
    content_type = mime or mimetypes.guess_type(name)[0] or 'application/octet-stream'
    route.fulfill(status=200, content_type=content_type, headers={'Content-Security-Policy':csp,'X-Content-Type-Options':'nosniff'}, body=body)

def observe(label, passed):
    results.append({'case':label, 'ok':bool(passed)})

def visit(page, key, locale='en'):
    page.goto(origin + '/' + routes[key][locale], wait_until='load')

def bind(page):
    page.on('pageerror', lambda e: errors.append(e.name))
    page.set_default_timeout(30000)
    return page

def scenarios(page, settings):
    # Valid same-tab transfer with Unicode and punctuation retained as literal text.
    visit(page, 'builder')
    mode = page.locator('#composer-mode')
    mode.select_option('image')
    first = page.locator('[data-composer="image"] textarea').first
    marker = 'Kopi <utama> & teh $& — 普通'
    first.fill(marker)
    page.locator('[data-locale="id"]').click()
    page.wait_for_url('**/' + routes['builder']['id'])
    observe('valid EN to ID builder mode', mode.input_value() == 'image')
    observe('valid EN to ID field preserved as text', first.input_value() == marker)
    observe('one-use transfer and no draft in URL', page.evaluate("sessionStorage.getItem('jp.language-transfer')") is None and '?' not in page.url)
    page.locator('[data-locale="en"]').click()
    page.wait_for_url('**/' + routes['builder']['en'])
    # An explicit second switch creates another one-use transfer of the active draft.
    observe('explicit return switch preserves work', mode.input_value() == 'image' and first.input_value() == marker)
    observe('second transfer consumed', page.evaluate("sessionStorage.getItem('jp.language-transfer')") is None)
    visit(page, 'builder')
    observe('ordinary navigation without a switch does not restore text', first.input_value() == '')
    for label, payload in (
        ('invalid mode', {'mode':'unknown'}),
        ('missing timestamp', {'noTime':True}),
        ('future timestamp', {'offset':120000}),
        ('expired timestamp', {'offset':-120000}),
        ('non-numeric timestamp', {'time':'yesterday'}),
        ('missing fields', {'fields':None}),
        ('fractional index', {'fields':[[0.5,'a']]}),
        ('negative index', {'fields':[[-1,'a']]}),
        ('out-of-bounds index', {'fields':[[44444,'a']]}),
        ('duplicate index', {'fields':[[0,'a'],[0,'b']]}),
        ('invalid field type', {'fields':[[0,128]]}),
        ('partly valid transfer', {'fields':[[0,'first'],None]}),
        ('different page', {'page':'library'}),
        ('different destination language', {'to':'id'}),
    ):
        page.evaluate("""extra=>{
            const t={page:'builder',to:'en',time:Date.now()+(extra.offset||0),mode:'video',fields:[[0,'temporary']],...extra};
            if(extra.noTime)delete t.time;
            sessionStorage.setItem('jp.language-transfer',JSON.stringify(t));
        }""", payload)
        visit(page, 'builder')
        observe('ignore ' + label, mode.input_value() == 'text' and page.locator('[data-composer]:not([hidden])').count() == 1 and page.locator('[data-builder-field]').first.input_value() == '')
        observe('consume ' + label, page.evaluate("sessionStorage.getItem('jp.language-transfer')") is None)
    page.evaluate("sessionStorage.setItem('jp.language-transfer','{')")
    visit(page, 'builder')
    observe('invalid JSON consumed safely', mode.input_value() == 'text' and page.evaluate("sessionStorage.getItem('jp.language-transfer')") is None)
    # One page remains loaded while changing settings in another tab.
    visit(page, 'VC04')
    visit(settings, 'about')
    settings.locator('#theme').select_option('dark')
    settings.locator('#use-store').uncheck()
    page.locator('[data-fav="VC04"]').click()
    observe('second tab respects opt-out immediately', page.evaluate("localStorage.getItem('jp.fav.VC04')") is None)
    observe('session bookmark retained', page.locator('[data-fav="VC04"]').get_attribute('aria-pressed') == 'true')
    visit(page, 'builder')
    observe('old saved theme ignored during opt-out', page.locator('#theme').input_value() == 'system')
    mode.select_option('image')
    first.fill(marker)
    page.locator('[data-locale="id"]').click()
    page.wait_for_url('**/' + routes['builder']['id'])
    observe('opt-out prevents draft transfer', mode.input_value() == 'text' and first.input_value() == '')
    settings.locator('#use-store').check()
    visit(page, 'VC04')
    page.locator('[data-fav="VC04"]').click()
    observe('saving resumes after opt-in', page.evaluate("localStorage.getItem('jp.fav.VC04')") == '1')
    # Malformed rows must not render and merely visiting must not rewrite user records.
    demo = page.locator('[data-demo="VC04"][data-version="b"]')
    for label, raw in (('invalid JSON','{'),('empty name','[["  ","2026-01-01"]]'),
                       ('impossible date','[["Read","2026-02-30"]]'),('non-date','[["Read","soon"]]'),
                       ('invalid field type','[["Read",42]]'),('incorrect row arity','[["Read"]]')):
        page.evaluate("s=>localStorage.setItem('jp.VC04',s)", raw)
        visit(page, 'VC04')
        observe('agenda rejects ' + label, demo.locator('.d-row').count() == 0)
        observe('read does not overwrite ' + label, page.evaluate("localStorage.getItem('jp.VC04')") == raw)
    demo.locator('input[type="text"]').fill(marker)
    demo.locator('input[type="date"]').fill('2028-02-29')
    demo.get_by_role('button',name='Save task').click()
    visit(page, 'VC04')
    observe('valid leap date and literal text survive reload', demo.locator('.d-row').count() == 1 and demo.locator('.d-row span').first.text_content() == marker and demo.locator('.d-row strong').first.text_content() == '2028-02-29')
    demo.get_by_role('button',name='Edit').first.click()
    demo.locator('input[type="date"]').fill('2028-03-01')
    demo.get_by_role('button',name='Save task').click()
    observe('edit preserves row identity', demo.locator('.d-row').count() == 1 and demo.locator('.d-row strong').first.text_content() == '2028-03-01')
    demo.get_by_role('button',name='Delete').first.click()
    visit(page, 'VC04')
    observe('delete persists', demo.locator('.d-row').count() == 0)
    # The clear button must affect this application only.
    settings.evaluate("""()=>{localStorage.setItem('other.setting','keep');sessionStorage.setItem('other.session','keep');sessionStorage.setItem('jp.language-transfer','draft')}""")
    settings.once('dialog', lambda d:d.accept())
    with settings.expect_navigation(wait_until='load'):
        settings.locator('#clear-store').click()
    observe('clear removes class state', settings.evaluate("Object.keys(localStorage).every(k=>!k.startsWith('jp.')) && sessionStorage.getItem('jp.language-transfer')===null"))
    observe('unrelated keys preserved', settings.evaluate("localStorage.getItem('other.setting')==='keep' && sessionStorage.getItem('other.session')==='keep'"))
    # Simulate a browser where writes fail without changing any real user profile.
    settings.add_init_script("""Object.defineProperty(Storage.prototype,'setItem',{value(){throw new DOMException('No persistence','QuotaExceededError')}})""")
    visit(settings, 'VC04')
    settings.locator('[data-fav="VC04"]').click()
    observe('storage-unavailable fallback', settings.locator('[data-fav="VC04"]').get_attribute('aria-pressed') == 'true' and settings.evaluate("localStorage.getItem('jp.fav.VC04')") is None)

try:
    with sync_playwright() as pw:
        defaults = {}
        if opt.engine == 'chromium' and os.environ.get('CHROMIUM_BIN'):
            defaults['executable_path'] = os.environ['CHROMIUM_BIN']
        browser = getattr(pw, opt.engine).launch(headless=True, **defaults)
        config['browserVersion'] = browser.version
        context = browser.new_context(service_workers='block', color_scheme='light')
        context.route('**/*',route_assets)
        scenarios(bind(context.new_page()),bind(context.new_page()))
        context.close()
        browser.close()
        observe('uncaught page errors absent', not errors)
        observe('out-of-scope requests absent', not refused)
except Exception as exc:
    observe('suite interrupted: '+type(exc).__name__,False)
    raise
finally:
    output={**config,'runtime_js_sha256':script_hashes,'results':results,'pageErrors':errors,'blockedRequestReasons':refused}
    opt.output.write_text(json.dumps(output,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(len(results), 'observations', [r['case'] for r in results if not r['ok']])
if not results or any(not x['ok'] for x in results):
    raise SystemExit(1)
