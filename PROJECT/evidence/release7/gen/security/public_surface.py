"""Offline positive checks on trusted first-party build files and learner project ZIP packages.
No network, no browser automation, no extraction, no execution of the inspected JavaScript.
Usage: python -B public_surface.py PATH_TO_WEBSITE --output CHECKS.json
"""
from collections import Counter, defaultdict
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import parse_qs, unquote, urljoin, urlsplit
from zipfile import ZipFile
import argparse
import csv
import json
import re
import stat

parser = argparse.ArgumentParser()
parser.add_argument("website", type=Path)
parser.add_argument("--output", type=Path, default=Path(__file__).with_name("static-check.json"))
opts = parser.parse_args()
public = opts.website.resolve()
project_root = public.parent / 'projects'
baseline_members = public.parent / 'evidence/revision/members.csv'
stats = Counter()
findings = []
seen_ids = defaultdict(set)
asset_hashes = {}
source_digests = set()
resource_refs = []
targets = []
policies = Counter()
external_origins = Counter()
runtime = {}
checks = Counter()

def note(condition, rule, name):
    checks[rule] += 1
    if not condition:
        findings.append(dict(rule=rule, file=name))

def digest(b):
    return sha256(b).hexdigest()

def policy(text):
    result = {}
    for token in text.split(';'):
        pair = token.strip().lower().split()
        if pair:
            result[pair[0]] = ' '.join(pair[1:])
    return result

if baseline_members.is_file():
    with baseline_members.open(encoding='utf-8-sig',newline='') as f:
        for record in csv.DictReader(f):
            source_digests.add(record['sha256'])

files = {}
for p in public.rglob('*'):
    name = p.relative_to(public).as_posix()
    if p.is_symlink():
        note(False, 'symlink_in_web_root', name)
        continue
    if p.is_file():
        files[name] = p

headers = (public / '_headers').read_text(encoding='utf-8-sig')
rules = {line.split(':',1)[0].strip().lower():line.split(':',1)[1].strip().lower()
         for line in headers.splitlines() if ':' in line}
headers_required = {
    'referrer-policy':'no-referrer',
    'x-frame-options':'deny',
    'x-content-type-options':'nosniff',
}
for k,v in headers_required.items():
    note(rules.get(k) == v, 'header_'+k, '_headers')
note("noindex" in rules.get('x-robots-tag',''), 'noindex_declared', '_headers')
note(all((k+'=()') in rules.get('permissions-policy','') for k in ('camera','microphone','geolocation','payment')), 'permissions_policy', '_headers')
minimum = {"default-src":"'self'", "script-src":"'self'", "style-src":"'self'",
           "font-src":"'self'", "media-src":"'self'", "img-src":"'self'",
           "connect-src":"'self'", "object-src":"'none'", "frame-src":"'none'",
           "form-action":"'none'"}
declared = policy(rules.get('content-security-policy',''))
note(declared.get('frame-ancestors') == "'none'", 'frame_ancestors', '_headers')
note(declared.get('base-uri') in ("'none'", "'self'"), 'base_uri', '_headers')
for key,expected in minimum.items():
    note(declared.get(key) == expected, 'server_csp_'+key, '_headers')
robots = (public / 'robots.txt').read_text(encoding='utf-8-sig')
note(bool(re.search(r'(?im)^Disallow:\s*/\s*$',robots)), 'robots_disallow', 'robots.txt')

# Only report rule names and relative file names, never candidate values.
private_name = re.compile(r'(?i)(?:^|/)(?:\.git|\.env(?:\..*)?|evidence|node_modules|__pycache__|private|secrets?|raw|source|src|qa|tests?)(?:/|$)|\.(?:pyc?|key|pem|p12|pfx|sql|db|bak|log|map|csv)$')
sensitive = {
    'local_device_path':re.compile(r"(?i)file:///|[a-z]:[\\/](?:users|windows)[\\/]|/mnt/data/|/(?:Users|home)/[\w.-]+/"),
    'signed_cloud_query':re.compile(r"(?i)gs://|[?&](?:X-Goog-Credential|X-Goog-Signature|access_token|X-Amz-Signature)="),
    'credential_shape':re.compile(r"(?:ghp_[a-zA-Z0-9]{25,}|AIza[0-9A-Za-z0-9_-]{28,}|sk-[a-zA-Z0-9_-]{28,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|\bBearer\s+[a-zA-Z0-9._-]{16,})"),
    'personal_email_shape':re.compile(r"[\w.+-]{2,}@[\w.-]{2,}\.[a-zA-Z]{2,}"),
    'private_evidence_path':re.compile(r"(?i)\bevidence/(?:private|revision|qa)/|\braw/(?:GEN|DAIR|SKILL|NANO)/"),
}
js_patterns = {
    'dynamic_html_or_code':re.compile(r"\b(?:innerHTML|outerHTML|insertAdjacentHTML|srcdoc|eval|new\s+Function|document\.write(?:ln)?)\b"),
    'third_party_transport':re.compile(r"\b(?:WebSocket|XMLHttpRequest|EventSource|sendBeacon|postMessage|serviceWorker|importScripts)\b"),
    'remote_script_literal':re.compile(r"""(?:fetch\s*\(|(?:\.src|\.href)\s*=)\s*["'\x60]https?://""", re.I),
}
css_remote = re.compile(r"""(?i)(?:@import\s*|url\(\s*)["']?(?:https?:)?//""")
allowed_download = re.compile(r"downloads/VC(?:0[1-9]|1\d|20)\.zip$")
local = "https://offline.invalid/"

def check_text(name, text, embedded=False):
    for k,r in sensitive.items():
        note(not r.search(text), k, name)
    if name.endswith('.js'):
        for k,r in js_patterns.items():
            note(not r.search(text), k, name)
        if not embedded:
            runtime[name] = digest(text.encode('utf-8'))
            stats['runtime_javascript_files'] += 1
            stats['runtime_fetch_calls'] += len(re.findall(r"\bfetch\s*\(",text))
        else:
            stats['project_scripts_read'] += 1
    if name.endswith('.css'):
        note(not css_remote.search(text), 'remote_css_load', name)

class ReviewPage(HTMLParser):
    def __init__(self, name, embedded_names=None):
        super().__init__(convert_charrefs=True)
        self.name = name
        self.embedded = embedded_names
        self.csp = []
        self.robots = []
        self.script = False
        self.content_before_csp = False

    def handle_starttag(self, tag, attrs):
        a = {k:v or '' for k,v in attrs}
        name = self.name
        if a.get('id'):
            seen_ids[name].add(a['id'])
        if tag == 'meta':
            if a.get('http-equiv','').lower() == 'content-security-policy':
                self.csp.append(policy(a.get('content','')))
            if a.get('name','').lower() == 'robots':
                self.robots.append(a.get('content','').lower())
        if tag in ('script','link','img','audio','source','track','video') and not self.csp:
            self.content_before_csp = True
        if tag == 'script':
            self.script = True
            note(bool(a.get('src')), 'script_source_required', name)
        if tag == 'a' and a.get('target','').lower() == '_blank':
            stats['new_window_links'] += 1
            note('noopener' in a.get('rel','').lower().split(), 'new_window_isolated', name)
        if tag in ('iframe','embed','object','base','style'):
            note(False, 'disallowed_element_'+tag, name)
        if any(k.startswith('on') or k in ('style','srcdoc') for k in a):
            note(False, 'inline_handler_style_or_document', name)
        for key in ('src','href','poster','data-src','action','formaction','xlink:href','data-file'):
            if key not in a or (key == 'data-file' and tag != 'video'):
                continue
            v = a[key].strip()
            if not v or v.startswith('#'):
                continue
            parsed = urlsplit(v)
            if parsed.netloc or parsed.scheme:
                external = tag == 'a' and key == 'href' and parsed.scheme == 'https' and not parsed.username and bool(parsed.hostname)
                note(external, 'outbound_https_anchor_only', name)
                if external:
                    stats['user_initiated_external_links'] += 1
                    external_origins[parsed.hostname] += 1
                continue
            if self.embedded is not None:
                note(unquote(parsed.path) in self.embedded, 'project_local_link', name)
            elif tag != 'a' or key != 'href' or 'download' in a or 'data-lightbox' in a:
                resource_refs.append((name,v))
        if 'srcset' in a:
            for item in a['srcset'].split(','):
                if item.strip():
                    v = item.split()[0]
                    note(not urlsplit(v).scheme and not v.startswith('//'), 'local_srcset', name)
                    if self.embedded is None:
                        resource_refs.append((name,v))

    def handle_endtag(self, tag):
        if tag == 'script':
            self.script = False

    def handle_data(self, data):
        if self.script and data.strip():
            note(False, 'inline_script_data', self.name)

    def inspect(self, text):
        self.feed(text)
        self.close()
        c = self.csp[0] if self.csp else {}
        note(len(self.csp)==1 and not self.content_before_csp, 'csp_declared_before_resources', self.name)
        note(any('noindex' in r for r in self.robots), 'html_noindex', self.name)
        if self.embedded is None:
            stats['website_html_pages'] += 1
            policies[tuple(sorted(c.items()))] += 1
            note(all(c.get(k)==v for k,v in minimum.items()) and c.get('base-uri') in ("'none'", "'self'"), 'meta_csp_local', self.name)
        else:
            stats['downloadable_html_pages'] += 1
            note(c.get('default-src')=="'self'" and c.get('connect-src')=="'none'" and c.get('object-src')=="'none'" and c.get('base-uri')=="'none'", 'downloadable_csp', self.name)

def check_project(name, path):
    stats['project_zips'] += 1
    note(bool(allowed_download.fullmatch(name)), 'approved_project_zip_only', name)
    folder = project_root / path.stem
    with ZipFile(path) as archive:
        entries = archive.infolist()
        all_names = [i.filename for i in entries]
        note(len(all_names)==len({n.casefold() for n in all_names}), 'unique_project_names', name)
        note(set(all_names)=={p.name for p in folder.glob('*') if p.is_file()}, 'project_source_inventory', name)
        if sum(x.file_size for x in entries)>2000000:
            note(False,'project_size_limit_for_this_audit',name)
            return
        for part in entries:
            k = part.filename
            full = name+'!'+k
            clean = (k==PurePosixPath(k).name and k not in ('','.','..') and '/' not in k and '\\' not in k and ':' not in k
                     and not k.startswith('.') and not stat.S_ISLNK(part.external_attr>>16)
                     and (k.endswith(('.html','.md','.js','.css')) or k=='test.py'))
            note(clean, 'project_safe_member_name', full)
            if not clean:
                continue
            b = archive.read(part)
            stats['zip_members_read_with_crc'] += 1
            note((folder/k).is_file() and (folder/k).read_bytes()==b, 'embedded_matches_project_source', full)
            text = b.decode('utf-8-sig')
            check_text(full, text, True)
            if k.endswith('.html'):
                ReviewPage(full, set(all_names)).inspect(text)

for name,path in sorted(files.items()):
    note(not private_name.search(name), 'private_paths_excluded', name)
    if path.suffix == '.zip':
        check_project(name,path)
        continue
    if path.suffix not in ('.css','.txt','.md','.html','.vtt','.js','.json') and name!='_headers':
        continue
    raw = path.read_bytes()
    asset_hashes[name] = digest(raw)
    stats['text_files_read'] += 1
    text = raw.decode('utf-8-sig')
    check_text(name,text)
    if path.suffix == '.html':
        ReviewPage(name).inspect(text)
    if name.startswith('data/search/') and name.endswith('.json'):
        records = json.loads(text)
        for row in records:
            targets.append((name,row['url']))
    if name=='data/routes.json':
        for mapping in json.loads(text).values():
            for lang in ('id','en'):
                targets.append((name,mapping[lang]))

for origin,v in resource_refs:
    ref = urlsplit(urljoin(local+origin,v))
    key = unquote(ref.path).lstrip('/')
    note(key in files and ref.netloc == 'offline.invalid', 'local_resource_present', origin)
    if key.endswith(('.css','.js')):
        version = parse_qs(ref.query).get('v',[])
        if version:
            note(len(version)==1 and key in asset_hashes and asset_hashes[key].startswith(version[0]), 'asset_version_matches_bytes',origin)
for name,raw in targets:
    target = urlsplit(raw)
    key = unquote(target.path)
    valid = (not target.scheme and not target.netloc and not key.startswith('/') and '\\' not in key and '..' not in PurePosixPath(key).parts and key.endswith('.html') and key in files)
    note(valid, 'data_navigation_local', name)
    if valid and target.fragment:
        note(unquote(target.fragment) in seen_ids[key], 'data_navigation_fragment', name)
stats['total_web_files'] = len(files)
stats['data_navigation_targets'] = len(targets)
stats['resource_references'] = len(resource_refs)
stats['csp_variants'] = len(policies)
stats['distinct_outgoing_anchor_hosts'] = len(external_origins)
stats['baseline_unique_member_hashes'] = len(source_digests)
# Exact matching notices may be intentional license attribution. Disclose paths only.
matches = sorted(k for k,v in asset_hashes.items() if v in source_digests)
note(stats['project_zips']==20,'all_twenty_student_packages','downloads')
summary = dict(scope='Static inspection only. Headers are declarations, not proof of serving. No remote destination, media content, detector guarantee or privacy approval is asserted.',
               stats=dict(stats), runtime_js_sha256=runtime, checks=dict(checks),
               web_text_matches_baseline_sources=matches,
               findings=len(findings), by_rule=dict(Counter(x['rule'] for x in findings)),
               sample=findings[:15])
opts.output.write_text(json.dumps(summary, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
print(json.dumps({k:summary[k] for k in ('stats','web_text_matches_baseline_sources','findings','by_rule','sample')},ensure_ascii=False))
if findings:
    raise SystemExit(1)
