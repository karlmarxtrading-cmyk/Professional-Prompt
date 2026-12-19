"""Read text and page coordinates of the input lecture. Do not redistribute its illustrations."""
from common import *
import pypdf
path=next((Path(sys.argv[1])/'DAIR').rglob('*.pdf'))
h=digest(path)
assert h==next(x['sha256']for x in rows(Y/'source-members.csv')if x['path'].endswith('/'+path.name))
pdf=pypdf.PdfReader(path)
guide=[
(4,1,'Scope and entry knowledge. Choose an observable learning outcome.'),
(6,2,'Prompt purpose and constraints. Ask what action and audience the instruction requires.'),
(7,2,'Open sentence completion. State the requested operation so a plausible continuation alone cannot pass.'),
(8,2,'Identify instruction, context, input and requested output. Check for missing fields.'),
(9,15,'Keep decoding settings fixed in comparisons. Do not teach old provider defaults as current values.'),
(10,1,'Select tests by task, before evaluating examples.'),
(11,7,'Evaluate source fidelity and omissions. Do not reuse medical examples as advice.'),
(12,9,'Answer only where the provided passage supplies evidence.'),
(13,6,'Separate sentiment from requested label spelling and casing.'),
(14,3,'Use a bounded role and audience. A role does not create qualifications.'),
(15,20,'Check schema and join cardinality on a separate fixture. Do not execute examples.'),
(16,8,'Recalculate odd-term parity independently.'),
(19,1,'Overview and demo markers. Retain the sequence and exclude implicit promises of external demos.'),
(20,6,'Few-shot demonstrations. Check ordering and distribution independently.'),
(22,8,'Request a verifiable output and short validation criterion. Avoid private reasoning requests.'),
(24,8,'Consistency across solutions. Check the invariant independently.'),
(27,7,'Generated knowledge as a candidate source. Detect contradictions and corroborate.'),
(29,20,'Program-aided calculation. Verify boundaries with a separate known case.'),
(31,12,'Use observations to distinguish a proposed action from confirmation.'),
(34,14,'Historical tools and demo context. Do not import or install tools.'),
(36,12,'Tool contracts, consent and handling unknown outcomes.'),
(37,13,'Ground claims in retrieved passages and provide a missing-evidence branch.'),
(40,1,'Closing directions and demo labels. No provider availability implied.'),
(46,4,'Risk awareness only. Withhold operational demonstrations. Use the original customer-review task.'),
(47,15,'Training feedback is distinct from testing prompt quality on a fixed evaluation set.'),
(50,7,'Future directions, contact and project references. Treat as historical pointers.')]
out=[]
for n,page in enumerate(pdf.pages,1):
    s=' '.join((page.extract_text()or '').split())
    last,pa,note=next(x for x in guide if n<=x[0])
    k=f'PA{pa:02}'
    out.append(dict(page=n,source_sha=h,text_sha=sha(s.encode()),text_length=len(s),review=note,target=k,id=routes[k]['id'],en=routes[k]['en'],scope='Internal text review, selected visual samples, no images reused'))
assert len(out)==50 and all(x['text_length'] for x in out)
table(E/'revision/lecture.csv',out)
print(len(out),h)
