"""Evaluate supplied examples as untrusted reading material. No repository script is imported."""
from validate import *
import ast,tarfile
notes={
'academy-guide':('PA01','Start from the learner goal and choose the next lesson for that goal. Exclude the external course catalog and vendor-specific recommendations.','Give two learners with different background knowledge the same objective. Explain why their starting tasks differ.'),
'algorithmic-art':('PA15 PA22','Separate a visual constraint from a random parameter. The viewer and generator illustrate retrieval of a seed and exploration of variants. A fixed seed alone does not establish quality.','Hold the seed and palette constant. Change density once and record which shape becomes dominant.'),
'brand-guidelines':('PA25','Separate typography, colour roles and fallback behaviour from the specific brand rules. Retain Jago Prompt brand locks.','Inspect the title, button and caption when the preferred font fails. Check hierarchy before colour.'),
'canvas-design':('PA25 PA29','Move from visual intent to a single hierarchy and critique at reading size. Exclude bundled fonts and notices from design assets.','Identify a headline and one data label that must remain legible after reduction. Reject a version that loses a unit.'),
'claude-api':('PA05 PA11 PA12 PA15','Review tool definitions and input schema separately from provider calls. Distinguish event recovery from permission to repeat a side effect. Hold model names, pricing, SDK recipes and deployment settings as version-specific.','Mark where an interrupted stream can resume. Which operation needs an independent approval or an idempotency check?'),
'discernment-nudge':('PA03 PA09','A learner who may act on an unsupported conclusion needs one short evidence check. Avoid interrupting a simple reformatting request.','Contrast a rewrite with a recommendation. Identify the one unsupported claim that changes the decision.'),
'doc-coauthoring':('PA16','Gather context, refine sections, then test with a reader who did not see the conversation. No local licence evidence for reuse of text.','Give a reader only the PRD and ask for the acceptance test. If they need chat history, add the missing condition.'),
'docx':('PA16 PA20','Differentiate the data model, changed runs, comment relationships and final rendering. Retain review criteria, exclude office code and templates.','Resolve one proposed revision on a copy. Verify the changed sentence, retained comment and rendered page.'),
'frontend-design':('PA18 PA25','Judge composition and hierarchy against the subject, available content and main action. Keep the existing identity.','At 320 pixels wide, ask a reader to locate the next action and explain the heading from the visible evidence.'),
'internal-comms':('PA02','Choose an update, newsletter, FAQ or general communication by audience and purpose. Do not retrieve internal material.','Turn one approved fact into an action request and a FAQ answer. Identify the owner and due date only when supplied.'),
'mcp-builder':('PA12 PA14','Review tool scope, names, machine-readable inputs, errors and independent evaluation. Node implementation variants and Python are implementation context.','Separate a read action from a write action. Simulate a missing required field and check for zero state change.'),
'pdf':('PA07','Distinguish text extraction, fields and scanned regions. Use position and rendered context to verify quoted evidence.','Find the same value in a form field and an adjacent label. Reject it if the visible label refers to another unit.'),
'pptx':('PA29','Preserve reading order and one main claim, then inspect slide thumbnails and individual slides. Exclude templates, automation and schema code.','Read the chart at reduced size and full size. Check that data labels are still attached to the correct group.'),
'skill-creator':('PA14 PA15 PA19 PA39','Separate positive and negative triggers, blind output comparison, rubric judgement and error analysis. Compare with a held-out task before revising.','Classify one task that should trigger the procedure and one near miss. Hide the variant labels and record the deciding criterion.'),
'slack-gif-creator':('PA33 PA38','Relate frame sampling, easing, palette and loop seam to motion readability. Do not import product-specific upload limits or count animated images as generated video.','Compare the first and last poses and an intermediate frame. Mark a jump and decide whether to change timing or pose.'),
'theme-factory':('PA18 PA25','Use named foreground, background and accent roles. Exclude theme files and showcase. A suggested palette needs independent contrast checks.','Switch modes without changing which button is primary. Verify the text against its actual background.'),
'web-artifacts-builder':('PA17','Distinguish project setup from packaging a deliverable. Avoid copying the component tarball and build scripts. Preserve offline static delivery.','Open a clean extraction with network disabled and verify a download, a route and one state transition.'),
'webapp-testing':('PA19 PA20 PA21 PA40','Choose a server suited to the app, await the rendered control, act, assert and capture diagnostics. Include failure and reset rather than accepting a screenshot as behaviour.','Start once with invalid data. Correct it, submit, reload and check both the persisted state and console output.'),
'xlsx':('PA05 PA20','Check input types and formula recalculation independently. Retain a numeric counterexample that exposes a hard-coded result.','Change one quantity and verify that the dependent total changes by exactly the unit price.'),
'template':('PA14','The minimal template illustrates the difference between naming a procedure and specifying its activation conditions. No local licence evidence for verbatim reuse.','State a prerequisite, a negative trigger and an observable output for the procedure.')}
def classify(p,group,raw):
 n=p.name;s=p.suffix.lower()
 if n=='SKILL.md':return 'Definition | '+notes[group][1]
 if n=='LICENSE.txt':return 'Scope check for the enclosing definition. Third-party dependencies and assets need separate evidence.'
 if group=='canvas-design':return 'Quarantine font or accompanying licence by digest. Keep the existing registered site typography.'
 if group=='theme-factory':
  if s=='.pdf':return 'Visual showcase held as third-party media. Use individual text palette descriptions for role comparison.'
  return 'Four colour tokens. No automatic assumption about foreground or contrast. Compare the highest and lowest luminance roles.'
 if group=='claude-api':
  if 'quickstarts' in p.as_posix():return 'Example-specific managed workflow. Extract input boundaries and outcome design only. No access, remote tasks or service setup.'
  if 'evals' in p.as_posix():return 'Pre-register a task set and acceptance metric. Split trial, grader and report evidence. No copied runtime or cloud runs.'
  if 'latency' in p.as_posix() or 'cost' in n or 'caching' in n or 'token-counting' in n:return 'Control the workload when comparing cost or latency. Do not treat a cached run as cold or a price as a timeless property.'
  if 'tool-use' in n:return 'Check tool arguments before an action. Handler and schema details vary by language.'
  if 'managed-agent' in p.as_posix():return 'Separate environment, session and outcomes. Preserve authorization boundaries and stop conditions. Exclude service operations.'
  if 'opentelemetry' in n or 'streaming' in n:return 'Compare observability with event delivery. Avoid logging private content or interpreting partial responses as complete.'
  if 'files-api' in n or 'batches' in n:return 'Remote ingestion and batch features are out of scope. Preserve the distinction between receipt and completed output.'
  if 'vision-coordinates' in n:return 'Record image dimensions and transforms before comparing locations.'
  return 'Provider or SDK reference. Keep version and test conditions separate. No SDK code, model defaults or claims about present service availability imported.'
 if s in ['.xsd','.xml']:return 'Structural validation vocabulary or fixture. Check relationships, do not use schema validity as evidence of rendered quality.'
 if s in ['.py','.mjs','.js','.sh','.html','.gz']:return 'Implementation or demonstration only. Review by static symbols, type and parent workflow. No execution or copied components.'
 return 'Read with the surrounding procedure. '+notes[group][1]
def review(base):
 paths={x['path']:x for x in rows(E/'source-member-ledger.csv') if x['source']=='SKILL'}
 assert len(paths)==469
 ref=[];skills=[];seen=set();embedded=[];routes=get(W/'data/routes.json')
 for record in rows(E/'skill-scope.csv'):
  definition=base/record['path'];root=definition.parent;name=root.name
  targets,decision,test=notes[name];paths1=sorted(p for p in root.rglob('*') if p.is_file())
  assert len(paths1)==1+int(record['associated_members'])
  for k in targets.split():
   assert all((W/v).is_file() for v in routes[k].values())
  if record['licence_digest']:
   content=(base/record['licence']).read_bytes()
   assert sha(content)==record['licence_digest'] and b'Apache License' in content and b'Version 2.0' in content
  else:assert name in ('template','doc-coauthoring')
  for p in paths1:
   path=p.relative_to(base).as_posix();assert path not in seen;seen.add(path)
   data=p.read_bytes();assert sha(data)==paths[path]['sha256']
   s=p.suffix.lower();loc='';evidence='';count=''
   if s=='.ttf':
    assert data[:4] in (b'\x00\x01\x00\x00',b'OTTO');loc='font header verified, held'
   elif s=='.pdf':
    assert data.startswith(b'%PDF') and b'%%EOF' in data[-2048:];loc='PDF bounds and digest only, visual showcase excluded'
   elif s=='.gz':
    with tarfile.open(fileobj=io.BytesIO(data),mode='r:gz') as f:
     for file in f:
      if not file.isfile():continue
      assert file.size<250000 and (file.name.startswith('components/') or file.name in ('lib/utils.ts','hooks/use-toast.ts')) and '..' not in file.name
      component=f.extractfile(file).read()
      embedded.append(dict(component=file.name,sha256=sha(component),exports=len(re.findall(rb'\bexport\b',component)),policy='Component source held, static shell retained'))
    loc='Nested components read in memory. No extraction or execution.'
   else:
    text=data.decode('utf-8-sig')
    if s=='.py':
     body=ast.parse(text);symbols=[str(x.lineno)+' '+x.name for x in ast.walk(body) if isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef))]
    elif s in ('.xml','.xsd'):symbols=re.findall(r'<(?:\w+:)?(?:element|complexType|attribute)\s+name="([^"]+)"',text)
    elif s in ('.js','.mjs','.sh','.html'):symbols=re.findall(r'(?m)^\s*(?:function|const|export|class|let)\s+([\w.-]+)',text)
    else:symbols=[str(i)+' '+line.strip('# ')[:90] for i,line in enumerate(text.splitlines(),1) if re.match('^#{1,3} ',line)]
    loc='lines 1-'+str(len(text.splitlines()));count=len(symbols);evidence=' | '.join(symbols[:6])
    if name=='theme-factory' and s=='.md' and p!=definition:assert len(re.findall(r'#[0-9a-fA-F]{6}',text))==4
   ref.append(dict(skill=name,path=path,sha256=sha(data),locator=loc,structured_signals=count,sample=evidence,decision=classify(p,name,data),targets=targets,rights_scope=record['scope'],reuse='no file republished',reviewer='Codex static and contextual review',time=now))
  skills.append(dict(skill=name,definition=record['path'],sha256=digest(definition),references=len(paths1)-1,targets=targets,decision=decision,original_transfer_check=test,licence=record['licence'],licence_hash=record['licence_digest'],reviewer='Codex',time=now))
 extras=sorted(set(paths)-seen)
 assert len(skills)==20 and len(extras)==5 and len(seen)==464
 for k in extras:assert digest(base/k)==paths[k]['sha256']
 table(E/'skill-decisions.csv',skills);table(E/'skill-reference-review.csv',ref);table(E/'skill-component-holds.csv',embedded)
 summary=dict(definitions=len(skills),associated_files=len(ref)-len(skills),internal_components_held=len(embedded),other_repository_files=extras,notice_hash=digest(base/'skills-main/THIRD_PARTY_NOTICES.md'),method='Definition-level editorial review, related reference families, full static file reads, sampled locators and scoped licence review. Includes all files in each definition directory. Binaries and dependent components held. Covers supplied files only. No external URLs followed, no package scripts run. No claim of line-by-line human review or reuse rights.',date=now)
 dump(E/'skill-review.json',summary);print(summary)
if __name__=='__main__':review(P(sys.argv[1])/'SKILL')
