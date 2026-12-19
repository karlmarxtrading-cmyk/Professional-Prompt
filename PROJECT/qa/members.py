"""File-level disposition of frozen archival input. Never infer semantic completeness from parser success."""
from common import *
P=Path
from checkpoints import checkpoints
from notebook_roles import role
import re,ast,itertools
base=Path(sys.argv[1]).resolve()
B=E/'revision';version=stamp();utc=now()
syntax=get(B/'syntax.json');assert syntax['files']==104
errors=[u for u in syntax['entries']if u['syntax']]
assert len(errors)==1
f=errors[0];assert f['member'].endswith('ffmpeg-core.worker.js')
assert (base/f['corpus']/f['member']).read_bytes().startswith(b'Not found: ')
assert f['sha256'] not in tree(W).values()
programs={(v['corpus'],v['member']):v for v in syntax['entries']}
pages={r['file']:r for r in rows(B/'dair-pages.csv')}
assert len(pages)==1099 and len(rows(B/'lecture.csv'))==50
indexed=rows(B/'members-hashed.csv')
original={(r['source'],r['path']):r for r in rows(H/'source-member-ledger.csv')}
previous={(r['corpus'],r['path']):r for r in rows(Y/'source-members.csv')}
direct={(r['archive'],r['source']):r['id']for r in rows(B/'checkpoints.csv')}
archive={(r['source_id'],r['member_path']):r for r in rows(R/'tests/locks/ALL_FILES_SHA256_AND_TRIAGE.csv')}
spans=get(B/'spans.json');assert spans['site']==version and spans['units']==97140
gen={r['path']:r for r in rows(H/'genmedia-recheck.csv')}
priority=collections.defaultdict(list)
for r in rows(H/'genmedia-symbols.csv'):priority['genmedia-creative-studio-main/'+r['path']].append(r)
assert len(gen)==1410
nano=collections.defaultdict(list)
for r in rows(H/'nano-decisions.csv'):nano[r['source']].append(r)
assert sum(map(len,nano.values()))==773
lessons=checkpoints()
def target(k):
    if k in lessons:return tuple(routes['methods'][l]+'#check-'+k for l in ('id','en'))
    return tuple(routes[k][l]for l in ('id','en'))
def match(pattern,s):return re.search(pattern,s,re.I) is not None
def answer(kind,key,note,decision='context_reference'):
    return kind,key,note,decision
def needs(key,note):
    return 'OPEN',key,note,'unresolved'
def preserved(src,p,old):
    tag=old['disposition']
    disposition=dict(ROUTE_RETAINED='mapped_existing',PRESERVED_BYTES='canonical_preserved',IDENTICAL_FILE='duplicate_alias',MEDIA_HELD='rights_hold',BUILD_METADATA='technical_only',RIGHTS_CONTEXT='context_reference',EMPTY='not_instructional',DEFINITION_REVIEW_LINKED='mapped_existing',REFERENCE_REVIEW_LINKED='context_reference',REGISTER_LINKED='mapped_existing',ARCHIVE_ONLY='not_instructional',EXCLUDED_ASSET='rights_hold',CELL_REVIEW_LINKED='mapped_existing',TOPIC_ONLY='context_reference',ENGLISH_TOPIC_REVIEW_LINKED='context_reference')
    ks=re.findall(r'PA\d\d',original[src,p]['target']+' '+old['reason'])
    key=next((k for k in ks if k in routes),'methods')
    if src=='JAGO'and p.startswith('website/'):
        key=next((k for k,v in routes.items()if p[8:] in v.values()),'library')
    if src=='NANO':key='PA22'
    return tag,key,old['reason'],disposition[tag]
def jago(p,source,s):
    if (R/p).is_file() and digest(R/p)==digest(source):
        key='library' if '/data/'in p else 'PA20'
        return answer('identical-source',key,'Same bytes retained in '+p+'. Compare derived pages independently.','canonical_preserved')
    if p.startswith('website/data/'):
        json.loads(s)
        return answer('derived-index','find','Derived route or search index. Rebuild from current records. Verify addresses, exact IDs and bilingual query results separately.','mapped_existing')
    if p.startswith('tests/vendor/'):
        return answer('audit-package','PA20','Third-party audit tool or notice. Test dependency only. Keep licence notices separate from student content.','technical_only')
    if p.startswith('tests/'):
        flag='Browser journey and rendering' if match(r'browser|interaction|contrast|copy|design',p)else 'Integrity, models or release acceptance'
        return answer('test-lineage','PA20',flag+'. Replaced as release evidence by matching tests on the current site. No inherited test status.','mapped_existing')
    if p.startswith('src/migration/'):
        return answer('migration','PA21','Input migration or illustration tooling. Do not run an old importer or produce images for a frozen release.','technical_only')
    if p.endswith(('.js','.py','.css')):
        key='PA18' if p.endswith('.css')else 'PA17'
        return answer('prior-implementation',key,'Earlier static implementation. Check current navigation, labs, modules and preserved anchors using browser tests and source locks.','mapped_existing')
    return answer('old-release-record','PA21','Original release controls, notes, templates or checksum list. Retain source history. The active release uses its own manifest.')
def outside(src,path,name,s):
    if src=='SKILL':
        if name=='marketplace.json':
            obj=json.loads(s);assert 'plugins'in obj
            return answer('registry','PA14','Distribution descriptors for plugin bundles. Catalog discovery does not grant installation rights. Use existing trigger tests.','technical_only')
        if name=='agent-skills-spec.md':
            assert 'agentskills.io'in s and len(s)<120
            return answer('reference-redirect','PA14','A pointer to a relocated specification, without the specification body. Keep as locator. No current external behaviour claimed.')
        return answer('bundle-overview','PA14','Separate discovery, installation and examples from execution authority. Use the 20 definition reviews and their scoped local procedures.')
    if src=='ANTH':
        if name=='hints.py':
            hints=[n for n in ast.parse(s).body if isinstance(n,ast.Assign)]
            assert hints and all(isinstance(a.value,ast.Constant) for a in hints)
            return answer('hints','PA15',f'{len(hints)} literal hints. Grader string requirements are narrower than true quality. Preserve expected-format and transfer checks separately.','mapped_existing')
        if name=='README.md':
            return answer('tutorial-overview','PA06','Core structure and provider setup. Retain the exercise, attempted answer and feedback sequence. Exclude credential and cloud setup.')
        if name=='CONTRIBUTING.md':
            return answer('contribution','PA14','Reporting issues and contributions belong to the repository lifecycle, outside the learner workflow.','not_instructional')
        return answer('workshop-dependency','PA12','Workshop infrastructure or pinned packages. Neither the cloud account nor its permissions transfer into this local course.','technical_only')
    if src=='NANO':
        if name=='.DS_Store':
            return answer('finder-metadata','PA22','Directory view metadata. No lesson, media input or usage licence.','not_instructional')
        sections=nano[name]
        assert sections
        assert all(r['disposition']=='rights_hold'and r['original_alternative_id']and r['original_alternative_en']for r in sections)
        return answer('section-rights','PA22',f'{len(sections)} section records matched to prior credit, role and bilingual alternatives in nano-decisions.csv. File or translation does not prove commercial permission. Use the reference/output exercise.','rights_hold')
    raise ValueError(src)
guide_map={
'advanced-usage':('PA08','Separate demonstrations from independent verification. Require a concise test of the result.'),
'adversarial':('PA04','Teach data boundaries only. Withhold bypass examples and use a harmless review as the counterexample.'),
'applications':('PA12','Distinguish proposing a tool from executing it. Require confirmation.'),
'basic-usage':('PA02','Select a bounded task and explicit output constraint.'),
'chatgpt':('PA04','Role and conversation examples are historical. Preserve the input boundary.'),
'intro':('PA02','Introduce instruction, input, optional context and form of the answer.'),
'miscellaneous':('PA07','Treat resource and product pointers as background, not current validation.'),
'reliability':('PA09','Check uncertainty separately from answer confidence. Include missing evidence.')}
notebooks={'pe-chatgpt-adversarial':'PA04','pe-chatgpt-intro':'PA02','pe-chatgpt-langchain':'PA11','pe-code-llama':'PA20','pe-function-calling':'PA12','pe-lecture':'PA01','pe-litellm-intro':'PA15','pe-mixtral-introduction':'PA15','pe-pal':'PA20','pe-rag':'PA13','react':'PA12','gemini-context-caching':'PA07'}
cells=[]
def notebook(corpus,path,key,s):
    data=json.loads(s)['cells']
    for n,c in enumerate(data):
        content=''.join(c.get('source',[]));kind=c['cell_type'];h=sha(content.encode())
        stem=P(path).stem
        if 'Cymber_Coffee' in stem:stem='Case_Study_1' if 'Case_Study_1' in stem else 'Case_Study_2'
        dest,rule=role(stem,n,len(data))
        cells.append(dict(corpus=corpus,path=path,cell=n,sha256=h,type=kind,disposition=rule if content.strip() else 'empty marker',target=dest,ID=target(dest)[0],EN=target(dest)[1],outputs=len(c.get('outputs',[])),scope='Review of source cells only, no output adopted or run'))
    tail=cells[-len(data):] if data else []
    count=sum(q['disposition']=='OPEN'for q in tail)
    if count:return needs(key,f'{count} of {len(data)} notebook cells need meaning review. Inspect examples in context. No execution.')
    return answer('notebook-roles',key,f'{len(data)} cell roles with specific transfer or exclusion notes in guide-cells.csv. No provider results adopted.','safety_hold' if key=='PA04'else 'context_reference')
def dair(path,p,name,s):
    if path in pages:
        ref=pages[path]
        k=ref['target']or 'PA07'
        if int(ref['open_unique']):return needs(k,ref['open_unique']+' unresolved localized units in this page, including repeated references. '+ref['topic'])
        return answer('localized-disposition',k,'Accounted for by canonical or individually dispositioned spans. '+ref['topic'])
    if name.startswith('_meta.')and name.endswith('.json'):
        obj=json.loads(s);assert isinstance(obj,dict)
        if all(isinstance(v,(dict,str))for v in obj.values()) and all(len(v)<155 for v in obj.values()if isinstance(v,str)):
            return answer('localized-navigation','find',str(len(obj))+' navigation or grouping keys. Preserve topic discoverability through local search and the method atlas. Do not import a navigation entry as lesson text.','technical_only')
        return needs('find','Review exceptional navigation values before assuming that they are labels only.')
    if name.endswith('.ipynb'):return notebook('DAIR',path,notebooks[P(p).stem],s)
    if name.endswith('.pdf'):
        assert digest(base/'DAIR'/path)==rows(B/'lecture.csv')[0]['source_sha']
        return answer('lecture','PA02','50 page records. Distinguish prompt components, label format, age-difference check and retrieved evidence. No slide illustrations transferred.','mapped_existing')
    if name.endswith('.svg'):
        return answer('graphics-held','PA22','Icon or identity asset. No art reused. Keep local brand and text alternatives.','rights_hold')
    if p=='infographic-review.html':
        assert 'Annotation Tool'in s
        return answer('annotation-interface','PA15','Markup for reviewing infographic annotations. A recorded comment is not authorization or evaluation of an image. Use the local review register instead.','technical_only')
    if p in ('pages/style.css','pages/_app.tsx')or p.startswith('pages/api/'):
        return answer('source-delivery','PA17','Site shell, content retrieval, file listing or theme. No source service is needed. Test local static data and failed-load fallback.','technical_only')
    if p.startswith('components/')and name in ('AnnouncementBar.tsx','CodeBlock.tsx','ContentFileNames.tsx','CopyPageDropdown.tsx','CourseCard.tsx','PromptFiles.jsx','TabsComponent.tsx','button.tsx','check.tsx','copy-to-clipboard.tsx','copy.tsx','counters.module.css','counters.tsx','index.ts','pre.tsx','index.jsx','word-wrap.tsx'):
        return answer('site-control','PA18','Host component '+name+'. Compare copy boundaries, wrapping, focus and content discovery locally. Exclude host promotion, external destinations and screenshot transfer.','technical_only')
    if p.startswith('guides/prompts-'):
        k,note=guide_map[P(name).stem[8:]]
        if k=='PA04'and 'adversarial'in name:return answer('guide-safety',k,note,'safety_hold')
        scope={
            'advanced-usage':'Use a fixed held-out task across zero and few demonstrations, arithmetic checks, generated claims and prompt selection. Recompute answers independently.',
            'applications':'Separate synthetic data and program-aided dates from hosted orchestration. Exclude credential instructions and execution of generated code.',
            'basic-usage':'Scope summaries, extraction, passage QA, labels, dialogue, proposed code and arithmetic by type. Check missing fields separately from incorrect values.',
            'chatgpt':'Keep turn order and distinguish ambient persona, typed roles, single requests and multi-turn context. Do not infer current API defaults.',
            'intro':'Distinguish basic input, sampling settings, component roles, task decomposition, measurable wording and an explicit permitted action.',
            'miscellaneous':'Active selection, steering cues, action loops, multimodal references and graph inputs are historical research pointers. Do not claim local benchmark results.',
            'reliability':'Treat invented names as missing evidence. Vary example balance and ordering independently of the evaluation set.'}
        assert len(re.findall(r'(?m)^#+ ',s))>=4
        return answer('legacy-guide',k,note+' '+scope[P(name).stem[8:]])
    if name in ('CITATION.cff','README.md','FUNDING.yml'):
        return answer('bibliographic','PA07','Attribution, outline or project maintenance information. Retain source identifiers. Do not imply sponsorship.')
    if p.startswith('.github/')or name in ('CLAUDE.md','package.json','tsconfig.json','next-env.d.ts','middleware.js','next.config.js','theme.config.tsx'):
        return answer('site-config','PA17','Build, deployment, navigation or project-specific agent configuration. Do not run or transplant host and installation instructions.','technical_only')
    if p.startswith('components/')and match(r'icon|footer|header|social|analytics|banner|newsletter|sponsor|language|theme|cookie|navigation|copybutton',name):
        return answer('site-interface','PA18','Presentation or site navigation component. Keep the local accessible implementation and no external tracking.','technical_only')
    return needs('PA07','Check embedded educational strings and workflow assumptions in this site component or supplemental reference.')
py={(r['corpus'],r['path']):r for r in rows(B/'python-static.csv')}
def genmedia(path,p,name,s,flags):
    stem=P(name).stem
    suffix=P(name).suffix
    index=gen[path]
    assert index['sha256']==original['GEN',path]['sha256']
    if suffix=='.ipynb':
        return notebook('GEN',path,'PA28'if name=='workflow.ipynb'else 'PA39'if 'Cymber'in name or 'Speech'in name else 'PA15' if name.startswith('evaluation')else 'PA27',s)
    if name=='ffmpeg-core.worker.js':
        return needs('PA20','Remote dependency error recorded in source snapshot. File contains an error message. Excluded from runtime. Verify intended origin before further review.')
    if suffix in ('.wasm','.svg','.css','.dot') or p.startswith('assets/ffmpeg/'):
        return answer('external-renderer','PA18','Renderer, diagram, theme or third-party codec. No files imported. Review presentation and licensing separately.','rights_hold')
    if p.startswith(('.github/','.beads/','compliance/')) or name in ('CONTRIBUTING.md','AGENTS.md','GEMINI.md','CHANGELOG.md','Procfile','Dockerfile','Makefile','LICENSE','NOTICE','environment_variables.md','devserver.sh'):
        return answer('operations','PA21','Repository controls, agent directions, release history or operating conditions. Do not run repository instructions or assume that its environment is available.','technical_only')
    if suffix in ('.tfvars','.example','.env','.template','.tf','.nix','.toml','.mod','.sum','.work','.sh') or name.endswith(('ignore','requirements.txt','Dockerfile','Makefile','go.sum','go.mod')) or p.startswith('deploy/'):
        return answer('build-isolation','PA21','Installation, credentials, infrastructure or build helper. Retain the local-only build and avoid provider provisioning. Check rollback with a clean rebuild.','technical_only')
    if name.endswith(('.yml','.yaml','.json','.js','.ts','.cjs','.mjs')) and match(r'package(-lock)?\.json|\.config\.|tsconfig|config\.json|manifest|renovate|cloudbuild|\.prettier|^idx-template|mkdocs|lock\.yaml|\.eslintrc',name):
        return answer('toolchain','PA21','Build, compiler or dependency configuration. No dependency or hosted operation added. Check the static distribution separately.','technical_only')
    if suffix=='.py':
        if ('GEN',path)not in py:return needs('PA20','Nonstandard notebook export or unparsed source. Verify cell boundaries and side effects before adoption. Do not execute.')
        parsed=ast.parse(s)
        info=py['GEN',path]
        if not parsed.body or (name=='__init__.py'and all(isinstance(t,(ast.Import,ast.ImportFrom,ast.Assign,ast.Expr))for t in parsed.body) and len(s)<1200 and not flags.intersection({'prompt','workflow'})):
            return answer('python-namespace','PA17','Static module boundary or exports. No service or student exercise runs on import in the delivered website.','technical_only')
        if name.startswith('test_')and (int(info['test_functions'])or int(info['assertions'])):
            k,note='PA20','Isolate a single expected outcome, run the smallest fixture and add a counterexample.'
            for terms,key,reading in [
                ('authz|cors|identity|read_auth|csrf|signed|security|tenancy|allowlist','PA04','Keep an allowed and a refused case. Access depends on explicit authority, not on a value supplied in a prompt.'),
                ('c2pa|oscal|credentials','PA22','Test provenance and permission as distinct conditions. A readable record is insufficient for commercial approval.'),
                ('character','PA28','Freeze identity markers and test a change of pose. Preserve the difference between a settings assertion and visible continuity.'),
                ('storyboard','PA30','Carry forward the object and camera position through a cut. Distinguish shot data from rendered continuity.'),
                ('veo|video','PA35','Separate job completion from playback, motion and object permanence. Do not imply a provider run.'),
                ('model|imagen|omni|search','PA15','Separate a model selection or search test from evidence of answer quality on a held-out example.')]:
                if match(terms,name):k,note=key,reading;break
            return answer('fixture-review',k,info['test_functions']+' test functions and '+info['assertions']+' Python assert statements in '+stem+'. '+note+' Source not run.')
    if suffix=='.go'and (name.endswith('_test.go') or 'func Test'in s):
        count=len(re.findall(r'(?m)^func Test\w*\(',s))
        if count:
            return answer('connector-fixture','PA12',f'{count} Go test entry points. Check request arguments and the refusal or error path before reporting completion. Keep the connector disabled.')
    if p.startswith('test/')and name.endswith(('.csv','.txt','.json')):
        return answer('fixture-data','PA04','Operational sample, response or identity field. Do not transfer personal or access data into the exercise.','safety_hold')
    if p.startswith('experiments/mesop-to-lit-skill/')and suffix in ('.ts','.css','.js','.html')and not match('instruction|prompt|system.message|system_prompt',s):
        return answer('port-example','PA18','Different interface implementation. Verify accessible component names and keyboard events independently of framework bindings. No framework copied.','technical_only')
    if p.startswith('experiments/mcp-genmedia/mcp-genmedia-go/') and suffix=='.go' and not match('prompt|storyboard|negative|direction|agentinstruction',s):
        if match(r'logger|telemetry|tracing|otel|envconfig|session|cache|http\.(?:Client|Request)|transport|middleware|listenandserve|cloud\.google\.com/go/storage',s):
            return answer('transport','PA12','Backend logging, storage or request handling. Enforce the local no-network boundary. Never use transport setup as a pedagogical prompt example.','technical_only')
    if p.startswith(('components/','common/','state/','models/','services/','routers/')) and not match(r'prompt|storyboard|system.instruction|narrative|cinematic|negative|continuity',s):
        if match(r'authorization|user_id|signed_url|service.account|storage.Client|bucket|credentials|identity',s):
            return answer('service-boundary','PA04','Identity, storage or service boundary. Keep sensitive identifiers out of examples. No service account, signing or upload is required locally.','technical_only')
        if match(r'dialog|button|spinner|snackbar|thumbnail|clipboard|toast|stylesheet|media.?player|loading|scroll|navigation|tooltip|favicon|header|upload|download|color|theme|toggle|icon|render',p+' '+s):
            return answer('control-surface','PA18','Presentation or user control. Verify focus, local state and accessible feedback in the existing interface. No remote action retained.','technical_only')
    # Locate the unresolved unit or the transfer lesson without implying a full review of its origin.
    if ('GEN',path)in direct:
        return needs(direct['GEN',path],'Specific teaching example implemented and tested. Audit other branches of this file independently before any full-file decision.')
    for pattern,key,reason in [
        ('veo-genetic-prompt-optimizer|evaluat|judge','PA35','Separate the scoring rubric from the score. Check handling of missing evidence.'),
        ('promptlandia|prompt.library|prompt_template','PA10','Identify template slot constraints, defaults and possible collisions.'),
        ('storyboard|narrative|shot_|scenes','PA30','Identify handoff state, cut and shot intention.'),
        ('interior|recontext|product','PA27','Check preserved dimensions, placement and material.'),
        ('character|portrait|face','PA28','Check visible invariants and references independently of identity claims.'),
        ('consistency|variation|veo','PA33','Identify object and motion constraints versus provider-specific controls.'),
        ('series|creative.director|brief|brand','PA39','Inspect brief, required approvals and acceptance evidence.'),
        ('mesop-to-lit|skill','PA14','Check trigger boundaries, examples and verification conditions.'),
        ('agent|mcp-|workflow','PA12','Trace tool inputs and who authorizes each side effect.'),
        ('model|imagen|image|gallery|media','PA22','Check input roles, generation controls and rights restrictions.'),
        ('component|state|pages|docs-site','PA18','Check embedded help, user actions and scope.')]:
        if match(pattern,p):
            return needs(key,reason+' Check the implementation against its examples before mapping further.')
    return needs('PA20','Inspect assumptions, outputs and conditions in context before accepting or excluding this source.')
def inspect(row):
    src,path=row['corpus'],row['path']
    old=previous[src,path];source=base/src/path
    assert row['sha256']==original[src,path]['sha256']==old['sha256']==digest(source)
    if old['disposition']!='OPEN':return preserved(src,path,old)
    name=P(path).name
    p=path if src=='JAGO' else path.split('/',1)[-1]
    s=source.read_bytes().decode('utf-8-sig','replace') if source.suffix not in ('.pdf','.wasm') and name!='.DS_Store' else ''
    if src=='JAGO':return jago(path,source,s)
    if src=='DAIR':return dair(path,p,name,s)
    if src=='GEN':return genmedia(path,p,name,s,set(row['categories'].split()))
    return outside(src,path,name,s)

assert len(indexed)==len(previous)==len(original)==len(archive)==5560
def run():
    ledger=[]
    files=tree(W)
    for row in indexed:
        src,path=row['corpus'],row['path']
        record=original[src,path];old=previous[src,path]['disposition']
        try:
            tag,key,why,decision=inspect(row)
            key=direct.get((src,path),key)
            id_url,en_url=target(key)
            assert all(url.split('#')[0]in files for url in [id_url,en_url])
        except Exception:
            print('Failed at',src,path,flush=True)
            raise
        prior=old!='OPEN'
        unresolved=tag=='OPEN'
        state='OPEN' if unresolved else ('baseline' if prior else 'bounded decision')
        linked=direct.get((src,path),'')
        if unresolved:state='OPEN'
        ledger.append(dict(corpus=src,path=path,sha256=row['sha256'],archive_sha256=record['archive_sha256'],units=row['units'],parse=row['parse'],previous=old,status=state,decision=decision,rule=tag,reason=why,topic=key,ID=id_url,EN=en_url,link_role='specific exercise' if linked else 'review suggestion' if unresolved or prior else 'related concept',alias=record['alias'],licence=record['licence'],review='Codex internal, archival hash and evidence rules',utc=utc,site=version))
    outstanding=[r for r in ledger if r['status']=='OPEN']
    for x in outstanding:
        x['priority']='1' if ('GEN',x['path'])in direct or x['path']in priority or x['path'].endswith('ipynb')else '2' if x['corpus']=='GEN' else '3'
    table(B/'member-remaining.csv',sorted(outstanding,key=lambda x:(x['priority'],x['topic'],x['path'])))
    for x in outstanding:del x['priority']
    table(B/'members.csv',ledger)
    table(B/'guide-cells.csv',cells)
    by_src={s:dict(collections.Counter(x['status']for x in ledger if x['corpus']==s))for s in sorted({x['corpus']for x in ledger})}
    pages_open={path for path,row in pages.items() if int(row['open_unique'])}
    report=dict(website_sha256=version,utc=utc,total=len(ledger),status=collections.Counter(x['status']for x in ledger),by_source=by_src,previous_open=sum(r['previous']=='OPEN'for r in ledger),current_open=len(outstanding),bounded_rules=collections.Counter(x['rule']for x in ledger if x['status']=='bounded decision'),notebook_cells=len(cells),cells_open=sum(c['disposition']=='OPEN'for c in cells),page_dependencies=len(pages_open),other_linked_pages=sum(x['path']in pages_open and x['status']!='OPEN' for x in ledger),broken_input=f['member'],scope='Document role, prior treatment and topic routing are not complete semantic review. Unresolved dependencies in linked, duplicate or translated material are cumulative obligations. Do not add file counts and digest counts.')
    assert report['previous_open']==2225 and sum(x['link_role']=='specific exercise' for x in ledger)==21
    dump(B/'members.json',report)
    print(report['status'],by_src)
if __name__=='__main__':run()
