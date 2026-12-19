"""Reproduce the mapped decisions from editorial alignments. Never execute incoming source.

Each reading is fixed to the original digest list. The sequence for each language is in
ascending line order within a source document after filtering to the frozen open queue.
The manually assigned numbers refer to the codebook rows defined for that topic.
They are not page line numbers, lexical scores or positional assumptions.
"""
from audit import *
assert sha((B/'dair-remaining.csv').read_bytes())=='9d11469597f8148767621ecb20b37c99699377bc54557d9d3ab24a0a0b0ee288'
# Fieldwork title, copy, attribution, references and targets reviewed in the final curriculum.
contract=json.loads(read(base/'contract.json'))
published={entry['key']:entry for entry in json.loads(read(E/'src/curriculum/fieldwork.json')) if entry['key'].startswith('fieldwork-A')}
assert len(contract)==18 and set(contract)==set(published)
for key,expected in contract.items():
    item=published[key]
    assert all(expected[field]==item[field] for field in ('target','refs')),key
    assert expected['content_sha']==sha(json.dumps(item,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()),key
lessons=list(published.values())
new={d:ex for ex in lessons for d in ex['refs']}
assert len(new)==sum(len(ex['refs']) for ex in lessons)
review={};cross=[]
targets=json.loads(read(W/'data/routes.json'))
decisions=dict(e='existing',x='irrelevant',d='duplicate',t='technical',r='restricted')
def apply(k,book,locales,notes=None):
    notes=notes or {}
    rules=[row.split('|') for row in book.strip().splitlines() if row.strip()]
    name=topics[k]
    placements={}
    for labels,seq in locales.items():
        for lang in labels.split():
            assert lang not in placements,(k,lang)
            placements[lang]=seq.split() if isinstance(seq,str) else list(seq)
    assert placements.keys()==maps[name].keys(),(k,placements.keys()^maps[name].keys())
    for lang,rr in maps[name].items():
        indexes=placements[lang]
        assert len(indexes)==len(rr),(name,lang,len(indexes),len(rr))
        for pos,(row,n)in enumerate(zip(rr,indexes)):
            try:entry=rules[int(n)]
            except Exception:raise ValueError((k,lang,pos,n))
            english_line,key,state,concept,reason,test=entry
            english_path=row['reference']
            dest='PA'+key;outcome=decisions[state];dig=row['digest']
            aligned=[]
            if english_line!='no-equivalent':
                aligned=[lines(english_path)[int(i)] for i in english_line.split(',')]
                assert all(aligned),(k,lang,pos,english_line)
            if outcome=='duplicate':
                assert len(aligned)==1 and row['s']==aligned[0]
                reason+=' Exact reference '+english_path+'#L'+english_line+'.'
            if (lang,pos)in notes:reason+=' '+notes.pop((lang,pos))
            if dig in new:
                eg=new[dig]
                if outcome=='existing':
                    dest=eg['target'];outcome='integrated'
                    title=eg['en'][0]
                    reason+=' Transfer exercise — '+title+('' if title.endswith(('.', '!', '?')) else '.')
                else:
                    reason+=' Related exercise omits the reported scores — '+eg['en'][0]+'.'
            assert dest in targets and dig not in review
            review[dig]=dict(digest=dig,file=row['file'],line=row['line'],decision=outcome,concept=concept,reason=reason,reference=english_path,english_line=english_line,target=dest,verification=test)
            cross.append(dict(digest=dig,language=lang,topic=name,classification_id=str(k)+'.'+str(n),source_sha256=frozen[row['file']],english_sha256=frozen[english_path],english_span_hashes=' '.join(sha(s.encode()) for s in aligned),related_exercise=new.get(dig,{}).get('en',[''])[0]))
    assert not notes,(k,notes)
def seq(n):return list(range(n))
all12='ca de es fi fr it jp kr pt ru tr zh'
apply(0,"""
8|01|e|Applications overview|Introduces purposeful tasks beyond isolated requests. The translated lead is an orientation and sets no measurable guarantee.|Name one intended user and the deliverable that user should obtain.
""",{all12:'0'})
apply(3,"""
5|06|e|Synthetic sentiment fixtures|A fluent generated example can carry a wrong label. Preserve its synthetic origin and audit the content before using it for evaluation.|Independently check each label and the requested eight-positive, two-negative mix.
47|15|e|Reuse across experiments|Refers to reuse of the sentiment data elsewhere. Repeated use of a demonstration does not supply a held-out score.|Keep an example ID list and flag overlap between development and test samples.
16|06|d|Positive news example|The Russian page leaves the English positive-news prompt outside a code fence.|Verify the adjacent positive label, then count the input once.
19|06|d|Positive pay example|Same English input about a raise, separated from the block in the Russian version.|Keep its positive label linked when parsing the unboxed line.
22|06|d|Positive achievement example|The English accomplishment sentence is retained verbatim in the Russian record.|Check the sentiment of pride against the associated positive class.
25|06|d|Positive day example|Same English best-day record appears as a separate source line.|Do not treat the translated page as a new class example.
28|06|d|Positive anticipation example|English weekend anticipation record persists unchanged in the Russian file.|Check its positive class without counting a new localized input.
31|06|d|Positive gift example|English sentence about the best gift is reused in the Russian file.|Match the positive label and de-duplicate the sentence.
34|06|d|Positive mood example|An unchanged English expression of happiness appears in the unboxed Russian list.|Verify the label on the next line and count the sentence once.
37|06|d|Positive family example|The same English family appreciation sample appears outside the original fenced block.|Check the eighth positive entry before the label transition.
40|06|d|Negative weather example|The Russian file repeats the English gloomy-weather item as an individual line.|Confirm the class switches to negative here.
43|06|d|Negative news example|English bad-news item is preserved at the end of the Russian list.|Confirm the tenth item and second negative label.
""",{'ca de es fi fr it jp kr pt tr zh':'0 1','ru':[0,*range(2,12)]},{('jp',0):'Japanese brings the sample count into the lead. The English instruction at line 9 also requests ten.'})
apply(8,"""
7,9|01|e|Prompt design and capability limits|This language combines the scope of prompt design and examples of its uses, separated in the English guide. A capability still needs a bounded test.|Choose a task, expected answer and observable failure.
11|01|e|Guide scope|Orientation to interacting with language models. The guide overview is not evidence that a particular technique will work.|Name a matching lesson and an output test before applying it.
13|15|x|Legacy model and sampling mismatch|Here text-davinci-003 at temperature 0.7 differs from the English gpt-3.5-turbo at 1. Both state a nucleus cutoff of 1. Exclude the legacy defaults as a current prescription.|Keep settings with the historical run and do not infer a prompt effect across different models.
no-equivalent|18|t|Card icon import|German import fragment selects the card icon. English uses its shared file listing component and no matching import item.|Check that discovery works from local navigation without this theme icon.
no-equivalent|18|t|Number icon import|German source selects a numeric icon. It is presentation metadata rather than an ordinal requirement.|Verify that lesson numbers remain readable without the imported icon.
no-equivalent|18|t|Warning icon import|The imported warning icon is an interface dependency. It contains no warning body or new lesson.|Read the caution text without relying on an icon.
no-equivalent|18|t|Files icon import|Part of the German icon list for the content index. No educational text is present.|Ensure local files remain discoverable through labelled links.
no-equivalent|17|t|Icon import terminator|Ends a multi-line module import found only in this localized shell. It carries no prompt data.|No dependency on the external icon component in the static build.
7|01|e|Application scope|The definition focuses on adapting prompts to the task, research or application, before the separate paragraph on capabilities.|Identify the user and desired outcome before selecting a technique.
9|01|e|Limits by task|Questions, arithmetic and tool use have different failure modes. Model fluency alone is not a general capability test.|Check a factual answer against a source and an arithmetic answer against an independent sum.
13|15|x|Sampling mismatch within one model|German and English both name gpt-3.5-turbo but state temperatures of 0.7 and 1 respectively. Exclude unsupported default-setting advice.|Match the recorded temperature before attributing a difference to wording.
13|15|x|Historical chat settings|This variant agrees with the English model identifier and 1/1 temperature and nucleus settings. It does not establish present defaults or reproducibility.|Record model, run settings and date for a comparison instead of importing these settings.
""",{'ca es fi fr jp kr pt ru tr':'0 1 2','de':'3 4 5 6 7 8 9 1 10','it':'8 9 1 11','zh':'0 1 11'},{('ca',0):'The Catalan file retains an English overview.' ,('ca',1):'The Catalan section retains the lead in English.',('ca',2):'The Catalan page also keeps this paragraph in English.'})
apply(10,"""
7|02|e|Purpose of revising prompts|Aims to improve task output by changing the request. A stated intention to improve does not establish a gain.|Define one observable criterion and keep the input constant.
9|15|e|Transition to advanced tasks|Transitions from basic examples to harder tasks. Some versions emphasize complexity rather than reliability. Retain both as separate dimensions.|Test the simple and complex prompt on the same task and report failures independently.
""",{all12:'0 1'})
apply(4,"""
8|13|e|Synthetic query and source pairing|German recaps the English construction of query-document pairs from an unlabeled corpus. Preserve which source produced each question.|Match each proposed query to a source ID and reject an orphan.
10|04|e|Private corpus boundary|The legal-document example forbids sending the originals to an outside API. Local training in the narrative is a scenario, not authorization or necessity.|Exclude private content before reuse and check that no external request carries it.
12|01|e|Audience and story coverage|The language and knowledge expected of a child constrain both the individual short story and the breadth of a collection. Length alone misses that distinction.|Review paragraph count separately from vocabulary suitability and coverage.
14|11|e|Temperature versus diversity|Both versions distinguish varied samples from fluent ones. A higher sampling setting alone can still yield repetitive plots.|Count distinct settings and endings, then check coherence within each pair.
16|11|e|Controlled variation by word class|The German account keeps the approximate 1,500-word pool and separate noun, verb and adjective slots. Use explicit variation dimensions rather than assuming diversity.|Record the selected slot values and check their presence in the actual story.
18|11|e|Plot features as design choices|Features such as dialogue and alternative endings add separate axes to vocabulary coverage. Random selection cannot guarantee coverage by itself.|Audit observed combinations and mark any missing pair.
25|10|e|Filled input versus template|This line introduces a filled example after the generic slots. It describes substitution, not a tested outcome.|Check that all required fields are populated before evaluating the story.
37|15|e|Randomized inputs and anecdotes|English and German give historical model names and optimism about variety. Separate randomized instructions from measured diversity.|Hold the model constant and count repeated plots after changing the seed terms.
39|11|e|Generation procedure overview|Introduces successive choices of axes, value pools and combinations before downstream use. Keep the intermediate artifacts traceable.|Trace one final example back to the chosen dimensions and values.
41|10|e|Varying fields|First step identifies which attributes can change across synthetic inputs. Fixed constraints must stay outside that set.|List variable and locked fields separately.
42|10|e|Candidate values|Second step supplies values manually or synthetically. Both need inspection for coverage and suitability.|Reject empty, repeated or incompatible slot values.
43|15|e|Sampling combinations|Third step samples values. The accompanying temperature recommendation is source advice rather than a portable optimum.|Change one variable per comparison and measure actual diversity.
44|15|x|Training step excluded|The final step describes model training from hosted outputs. No provider run, dataset transfer or local inference is part of this release.|Require provenance and an independent validation set before making any training claim.
46|06|e|Requested class versus observed class|A requested sentiment label can seed synthetic text. The prompt records intent, while the resulting text still needs class verification.|Relabel the text without showing the requested class to the reviewer.
50|11|e|Hierarchical synthetic records|The summary and required sentence are intermediate inputs to a later request. Their constraints must survive the handoff.|Check the final story against both the approved synopsis and the required details.
61|11|e|Filled staged example|Introduces a filled prompt after the hierarchical template. An example of field substitution should not count as independent evaluation.|Compare required fields with the previous stage before handing off.
77|06|e|Dialogue or plot labels|The source treats an instructed feature as a potential training label. A requested plot turn may be missing from the actual result.|Inspect the finished text and exclude mislabeled records from the test set.
81|15|e|Downstream suitability|The question concerns usefulness in applications, beyond producing a large collection. The cited work is a historical test in its own setting.|Evaluate new, representative items with the same criterion as a baseline.
83|01|e|Textbook-style quality|The cited study values clarity, coverage and balance. Treat these as review criteria for learning material.|Check that a novice can follow the explanation and find an important exception.
85|20|e|Description-to-code assessment|Both accounts associate Phi-1 with docstring-to-function tasks and HumanEval. Retain the testable contract without claiming benchmark reproduction.|Use an independently specified input, expected result and boundary case.
87|15|e|Pattern dependence|A variety of expressions and algorithms can expose over-reliance on repeated templates. Generalization still requires unfamiliar test items.|Hold one solution family out and compare errors on it.
89|02|e|Independent constraints for educational code|An algorithm lesson can vary in both subject and intended reader. Specify each dimension to control the educational examples.|Compare two explanations that differ in only one dimension.
91|02|e|Topic as variable|A separate list item in each language constrains the subject taught.|Keep the target reader fixed while changing the topic.
92|01|e|Audience as variable|The second item identifies the target audience rather than the topic.|Hold the subject constant and vary assumed knowledge.
94|09|e|Unavailable original prompt|The authors show an output but do not supply the exact generating template. A reconstruction cannot be represented as the original or as verified generation.|Mark reconstructed instructions as hypothetical and retain the source boundary.
98|07|r|Textbook illustration attribution|A figure credit to Gunasekar and colleagues identifies the source. It does not authorize reuse of an image.|Preserve the reference without copying the illustration.
100|01|e|Explanation depth|Secondary-school, undergraduate and doctoral audiences imply different vocabulary and assumed prerequisites. The underlying facts must stay constant.|Ask for two levels and compare both against the same factual checklist.
134|15|x|Informal resemblance|The German expression of closeness mirrors the English reaction. It gives neither a metric nor independent evidence.|Require a rubric before claiming similarity.
136|15|x|Historical scale claim|The billion-token volume, model size and relative scale are reported figures. They do not measure a classroom run.|Keep token counts distinct from parameter counts and withhold local performance claims.
142|15|x|Historical cost estimate|The old unit price and extrapolation illustrate scale, not a current quote or spending authority.|Separate input and output token costs and require explicit permission before any paid run.
144|15|e|Language and domain transfer|Both versions hypothesize greater value for specialized domains and languages. Evaluate each segment separately instead of promising an improvement.|Break evaluation results down by language and domain on previously unseen items.
""",{'de':seq(31)})
apply(6,"""
14|15|e|Scarce relevance labels|The German opening describes a lack of labeled examples. Its timetable is anecdotal, while the shortage of independent judgments is a test-design issue.|Inventory independently labeled queries and identify unrepresented conditions.
16|15|e|Prototype versus validation|Rapid prototyping can precede a slower annotation process. A promising demonstration does not validate an unseen query set.|Reserve a validation set before revising the prototype.
20|07|r|Process-diagram attribution|The localized figure points to S. Wang. Citation does not grant reproduction rights.|Retain the attribution reference and omit the external illustration.
22|13|e|Retrieval before synthesis|Both texts describe fetching documents before generating an answer to a knowledge-intensive question.|Show which returned passage supports the answer.
24|13|e|Domain and language gaps|A retriever can miss appropriate documents in specialized subjects or other languages. An accurate generator cannot supply the missing reference.|Measure relevant-document coverage separately for each language.
26|13|e|Unfamiliar-domain example|The Czech and Indian scenarios illustrate retrieval coverage. They supply no verified legal or tax advice.|Use a harmless domain fixture with a known supporting document and check its rank.
28|13|e|Synthetic query generation|The article casts generated document-query pairs as a transfer method for retrieval. Claimed cost and accuracy gains depend on the experiment.|Validate proposed queries against the intended document before considering reuse.
30|15|x|Small annotated seed claim|Both versions cite a result based on eight examples and many documents. The count is specific to the cited research.|Do not promise equivalent performance from eight records in a new domain.
33|13|e|Intent-dependent relevance|A passage can support an argument yet fail a counterargument search. Relevance belongs to the query, intent and document together.|Reverse the requested stance and evaluate the same passage again.
35|13|e|Language transfer control|The example is in English for illustration. Its use does not demonstrate effectiveness on a different domain language.|Check a native-language question against a known passage.
60|13|e|Template notation|Introduces the equation showing demonstrations followed by a new document. It is an input description, not a scored outcome.|Identify the demonstration section and the query still to produce.
64|13|e|Document and query variables|The translated variable definitions retain the separation of task instruction, document and query. Line spacing differs relative to English.|Map every slot to its role and reject reversed query and document fields.
66|13|e|Training pair boundary|Only the final document and proposed query form the new pair in this example. Prior demonstrations remain context.|Give the pair a distinct ID and exclude demonstration items from its count.
68|11|e|Pipeline overview|Introduces a process diagram for query generation and downstream use. Preserve explicit stages without reusing the graphic.|Trace a generated pair to its document and review decision.
72|07|r|PROMPTGATOR figure attribution|Credit to Dai and colleagues is preserved as provenance only.|Require a separate image right before incorporating a figure.
74|13|e|Representative seed examples|The source distinguishes an annotated pool from a smaller prompt subset and asks for task-appropriate length and tone. The numbers are illustrative.|Check intent, format and relevance on each example before sampling the pool.
76|15|x|Outdated pricing scenario|The localized arithmetic refers to a 50,000-document scenario and historical input and output rates. It is neither a current budget nor evidence of a paid test.|Distinguish numbers of documents, requests and tokens. Use no paid service.
78|15|x|Scale and improvement extrapolation|The research comparison is followed by a speculative timetable and return. No such gain is established for the course.|Reject improvement claims without comparable independent observations.
84|07|r|Benchmark template pointer|The text points to BEIR examples in an external figure. It supplies no local run or copying permission.|Keep only the source locator and use an original transfer case.
""",{'de':seq(19)})
apply(11,"""
8|06|e|Adaptive example selection|Fixed human examples can miss a new task boundary. The cited Active-Prompt approach chooses where annotations would be useful instead of assuming the original examples cover every class.|List two plausible labels and identify an input whose treatment differs.
10|06|e|Disagreement as a review signal|Compare several answers for one training question, prioritize disagreement for human review and keep the corrected example separate from the evaluation set.|Compare an evenly divided vote with a unanimous one and verify the expert judgment on a fresh input.
""",{'ca de es fi fr it jp kr pt ru tr':'0 1','zh':'1'},{
 ('jp',1):'Japanese describes starting with examples. English also explicitly permits starting without them. Document the chosen condition.',
 ('kr',0):'Read the localized reference to fixed norms as fixed annotated demonstrations, as in the detailed second paragraph.'})
apply(12,"""
12|10|e|Instruction search|The APE paper frames instruction generation and selection as a search over alternatives. Output examples constrain candidate wording but supply no independent score.|Define an observable score before generating or comparing variants.
14|10|e|Candidate generation and selection|Distinguish the model proposing instructions from the target that tries them. Optimize on examples separate from final evaluation.|Keep generation, selection and held-out evaluation inputs disjoint.
18|15|x|Reported arithmetic benchmark|The MultiArith and GSM8K statement reports the effect of a particular wording. Translated variants cannot inherit the measured effect of an English string.|Preserve the original run language and exact input before attempting any claim of replication.
23|07|e|Optimization reading guide|The paragraph leads to other prompt optimization papers. It does not supply further measured results by itself.|Keep optimization proposals distinct from independently validated improvements.
""",{'ca de es fi fr it pt ru tr':'0 1 2 3','jp kr zh':'1 2 3'},{('ru',2):'The Russian paragraph retains the English prompt verbatim inside its translated commentary.'})
apply(13,"""
9|12|e|Interleaving tool use|ART addresses the cost of preparing task-specific tool demonstrations. A reusable demonstration can guide a plan without authorizing an action.|Identify the intended operation and the point requiring permission in a new task.
11|12|e|Procedure boundary|Introduces distinct phases for finding demonstrations and incorporating tool output. Read the following items together.|Separate example selection from an actual action log.
12|12|e|Select a task example|The first step selects prior multi-stage examples from a task library. A recorded outcome is not a current observation.|Compare the requested scope with the example and discard stale returned values.
13|12|e|Pause until observation|The external action creates a handoff. An actual result must arrive and be checked before it is used.|Withhold the response or return an empty list. The next step must not invent an observation.
15,16|12|e|Reusable decomposition and correction|The language joins an English line break. A new task may use prior tool patterns, while human corrections change the library for later trials.|After updating a procedure, test a qualifying case and a similar case where the tool must remain unused.
21|15|x|ART benchmarks|The cited comparison with few-shot and automatic methods concerns BigBench and MMLU. Human feedback is an additional condition in the comparison to handcrafted examples.|Keep benchmark, comparator and feedback condition together. Do not assign those scores to the academy.
23|07|r|ART table pointer|This sentence introduces the BigBench and MMLU results table rather than specifying its values. Do not transfer the table image.|Withhold numeric results until the underlying data can be checked and reused.
15|12|e|Adaptation across tasks|First half of the Korean sentence describes using known demonstrations to split a new task and choose when a tool applies.|Pair it with the continuation about updating the tool library.
16|14|e|Corrections to procedures|The Korean continuation preserves the new-task condition and updating libraries to correct steps or add tools.|Check that a new tool remains subject to its trigger and permitted scope.
""",{'de it pt tr':seq(7),'kr':'0 1 2 3 7 8 5 6','zh':'1 2 3 4 5 6'})
apply(14,"""
4|08|e|Self-consistency|Instead of relying on a single candidate, compare several proposed results. Agreement is one selection signal and cannot independently prove correctness.|Normalize answer units before counting votes, then check an invariant.
6|08|e|Age example setup|The arithmetic setup tests a changing ratio versus an invariant age difference.|Record initial ages, compute the difference and use it at the later time.
19|08|e|Rejected age calculation|The source rejects 35 for the younger person at the later time. The initial 6 and 3 imply a constant three-year gap. The paper examples illustrate another attempt.|Subtract 3 from 70 and independently check the initial age relationship.
78|08|e|Majority answer selection|The conclusion abbreviates the aggregation procedure using a majority. Majority voting and verification have different purposes.|Challenge a repeated wrong answer with an independently checked calculation.
8|02|e|Input marker|The Catalan label introduces the first arithmetic question. Preserve the prompt boundary separately from the worked answer.|Ensure the marker never becomes part of the expected numerical value.
63|08|e|First candidate marker|The first Russian result heading corresponds to the age-difference candidate.|Check that the first candidate remains paired with its own result.
68|08|e|Second candidate marker|The second Russian heading labels a separate output arriving at the same conclusion.|Count it as a second attempt and check for shared assumptions.
73|08|e|Third candidate marker|The final Russian heading identifies the competing ratio-based result.|Retain the conflicting result for inspection when aggregating.
""",{'ca':'0 1 4 2 3','de es fi fr it jp kr pt tr':seq(4),'ru':'0 1 2 5 6 7 3','zh':'1 2 3'},{
 ('ca',3):'Catalan explicitly adds 67 and credits the majority. The English conclusion stops at aggregation. The age gap, not popularity, establishes the correct number.',
 ('fi',3):'The Finnish phrasing emphasizes likelihood. Do not interpret a simple vote as a calibrated probability.',
 ('ca',0):'The literal rendering of greedy decoding is ambiguous. Use the operational contrast between one candidate and multiple samples.'})
apply(16,"""
10|11|e|Intermediate guidance|The described policy model supplies hints to a separate model. Preserve the intermediate guidance as an observable input and exclude any training run.|Check that a supplied hint is supported by the source and relevant to the requested summary.
12|11|e|Guided versus plain generation|The figure description separates a smaller hint generator and a fixed receiving model. The comparison must hold the receiver and source constant.|Evaluate the same summary criteria with and without the hint.
17|11|x|Missing stimulus example|The future-facing notice contains no completed example or evidence. Do not promise the source expansion in the local lesson.|Ensure no result or download is attributed to this notice.
""",{'ca de fr it jp kr tr':'0 1 2','es fi pt ru zh':'0 1'})
apply(18,"""
5|07|e|GraphPrompt research reference|The pointer describes prompting on graph-structured data and a downstream objective. It provides neither an implementation nor proof of a gain in this course.|Distinguish a node and relation problem from interpreting a chart image. Keep the paper attribution.
7|07|x|Absent graph tutorial|The future update notice has no worked graph example or instructional procedure.|Ensure the lesson does not claim an example was supplied here.
""",{'ca de es it jp kr tr':'0 1','fi fr ru zh':'0'},{
 ('ca',0):'The literal expression for downstream can suggest a geographic direction. Read it as a subsequent task.',
 ('kr',1):'The Korean notice specifically anticipates more examples. None are in this line.'})
apply(19,"""
8|29|e|Two-stage multimodal evidence|The cited method draws on text and vision before giving an answer. Separate observations from conclusions so that a mislabeled chart or missing unit can be checked.|Compare the chart value and unit with explanatory prose and flag a conflict before answering.
10|15|x|ScienceQA comparison|The source compares a 1B multimodal model and GPT-3.5 on ScienceQA. It does not isolate a wording change or establish current performance.|Do not present a cross-model comparison as a before-and-after prompt experiment.
15|07|e|Further reading marker|The heading introduces a separate perception and language paper. It is not source data for the preceding benchmark.|Attribute the benchmark to its own source instead of an adjacent reading link.
""",{'ca de es fi fr it jp kr pt ru tr':'0 1 2','zh':'1 2'},{('fi',0):'Finnish places the language-only contrast before the citation while keeping the two-stage dependency.'})
apply(1,"""
8|20|x|Development notice|The upstream chapter warns that it is incomplete. Its editorial status is specific to the source and supplies no code example.|Do not count a source warning as an implemented exercise.
11|20|e|Code generation scope|Presents code generation as a capability. Keep the hypothesis separate from a passing test on project inputs.|Define the requested behavior, then test a failure and a success case.
13|15|x|Historical coding environment|The guide specifies a vendor playground and a chat model for these examples. Neither is a local prerequisite or current compatibility result.|Keep the model identifier in source history and exclude hosted setup from lesson requirements.
15|04|e|System behavior for coding|The proposed system message sets response behavior and format. A tutor role alone does not specify the desired code.|Separate response rules from the user task and identify any conflicting requirements.
23|02|e|User request for code|The user message specifies the coding task. A screenshot can illustrate it but does not establish that a solution runs.|Confirm a text-only request specifies the operation and output.
27|02|e|Runnable prompt introduction|This marker introduces the text of the basic request. It is not part of the request itself.|Copy only the task, without the prose preceding it.
35|20|e|Comments as specification|Comments describe the intended transformation. Translate them into observable outputs before judging the generated program.|List which inputs and fields should appear and test an omitted field.
62|20|e|Missing import in generated code|The apparent solution needs the json module. An earlier interactive session can hide the missing dependency.|Check export in a clean process and parse the resulting record back.
66|20|e|Completion scope|The completion example distinguishes filling a function or line from implementing an entire program. A suggestion still requires a test in its surrounding context.|Check the completion against both the surrounding code and a minimal input.
85|20|e|Query generation|Moves from ordinary code to a database query. A generated statement remains a proposal until checked against a known schema.|Check requested columns and filters against a small synthetic dataset.
87|20|e|Schema as prompt context|Supplied dataset information constrains a proposed query. Keep sample identifiers consistent without exposing live records.|Verify that every selected field and relationship exists in the example schema.
106|20|e|Hypothetical database|The source admits that the database was invented. Constructing a schema from the same prompt can introduce circular validation.|Compare the schema and expected result against the original task independently.
114|20|e|Proposed schema marker|The next output describes a schema, not proof that it exists or that a query succeeded.|Check field types and relationships before testing the query.
130|04|x|Third-party database sandbox|A suggested hosted scratch database is optional. No external upload or provider setup is necessary for the local teaching point.|Keep the fixture local and omit private records.
132|20|e|Data fixture design|Sample rows can exercise a generated query if the expected rows are established independently.|Include at least one matching and one excluded row with a known reason.
150|20|e|Insertion example marker|Introduces sample inserts for testing rather than query results. Preserve the difference between fixture and observation.|Check that fixture values cover both sides of the filter.
160|20|e|Expected query output|The worked example predicts two matches on synthetic data. An expected row count is not a recorded execution result.|Compare returned identifiers as well as row count and inspect one excluded row.
163|20|e|Explain an existing program|The teaching task changes from generation to explaining existing code. Require an explanation tied to the actual operations.|Ask what one chosen input would return and verify the answer separately.
165|04|e|Inconsistent system scope|A reused system instruction can constrain the language or code-only format in a way that conflicts with a request to explain. Remove stale constraints before attributing a failure.|Compare the same explanation request under a compatible role and the stale role.
no-equivalent|20|x|Untranslated chapter notice|The localized page says a translation is needed. This is editorial metadata and provides no translated programming example.|Rely on the verified English reference and the original paired exercise. Do not claim a translation from this marker.

106|20|e|Split Russian database instruction|The Russian line resumes a word broken across the earlier line. It proposes rephrasing the request to obtain a schema. Do not count the fragment as another experiment.|Rejoin the sentence and compare the resulting schema against the original request.
165|04|e|Split Russian role conflict|The second half of a split word completes the Python role. The sample may still explain despite the role constraint. The refusal is conditional.|Inspect both fragments together and compare the requested response with the system scope.
""",{'ca de fi tr':seq(19),'es jp kr zh':range(1,19),'fr pt':'19','ru':[*range(12),20,*range(12,19),21]},{
 ('es',9):'Spanish L102 only says Ciencias. The returned L112 filter assumes a narrower discipline. Clarify which department the user means.',
 ('es',13):'L112 compares a Spanish department name against English values at L166. A literal equality test finds no qualifying row, even before comparing student names.',
 ('es',15):'Spanish expects Ana Gómez and Juan Pérez, but the same-page inserts for department 1 still contain John Doe and Jane Doe. The translated filter is also absent from the inserted departments. Reject the localized expectation.',
 ('jp',5):'The Japanese implementation builds a list of ten records whereas English constructs a single mapping. Specify which shape is required before accepting either.',
 ('jp',6):'The Japanese prose repeats the English warning, but the localized snippet explicitly imports json at L58. Do not diagnose a missing import in that variant.',
 ('jp',15):'Japanese changes John Doe to John Dou in the expected result but not the inserts. Preserve the value in the fixture.',
 ('fi',12):'L118–128 changes the field order, lengths and nullability. The next request at L136–146 reverts to the English schema. Pin one version before testing.',
 ('fi',14):'L102 uses a lowercase department value while L155 capitalizes it. Exact and case-insensitive comparisons differ. Specify the intended collation.',
 ('fi',16):'The Finnish fixtures and expectations consistently replace the names with Aino Aaltonen and Cecilia Carlsson. Their department-1 IDs are 1001 and 1003. Returning both rows requires treating the differently cased department labels as equivalent.',
 ('kr',5):'The Korean task can be read as ten JSON objects. The implementation returns one mapping of ten names to ratings. Resolve that shape discrepancy before scoring.',
 ('kr',15):'The Korean inserts and expectations consistently use 철수 and 영희 for department 1.',
 ('ru',11):'The Russian sentence splits the final pronoun across two lines.',
 ('ru',19):'The paragraph breaks a word across lines. Include the following fragment when interpreting the Python constraint.',
 ('kr',17):'A typo in the English role name inside the Korean paragraph is editorial. Never copy it as an executable field name.'})

apply(5,"""
4|14|e|Prompt as a procedure|The function metaphor packages a repeatable request. It does not imply that a model has installed executable code.|Name the trigger, valid input, output and unsupported action.
6|11|e|Composition of requests|Reusing several named prompts introduces dependencies between their outputs and inputs.|Run each stage on an agreed fixture, then inspect the handoff.
8|14|e|Definition before use|A conversation has to receive the intended procedure before the shorthand name can be meaningful.|Start a fresh context and verify that missing definitions trigger clarification.
11|10|e|Metaprompt naming|The label names a prompt that defines other prompts. Distinguish this specification layer from a request to process a user record.|Identify which fields define rules and which carry the current input.
12|15|x|First historical model comparison|A report favoring one model for this metaprompt gives no controls or current reproducible score.|Do not label this claim a measured prompt improvement.
30|14|e|Language study workflow|The example introduces a language assistant with a sequence of bounded tasks.|Keep translation, expansion and correction distinguishable in one learner attempt.
32|15|x|Second historical model comparison|The language-assistant demonstration repeats a model-specific preference. It does not establish a general quality ordering.|Compare prompt variants on one fixed model and the same inputs if evaluated.
36|14|e|Procedure installation in context|The source suggests giving the metaprompt to the chat before use. Treat this as transient context, not a persistent installation.|Verify the procedure description is present before invoking its name.
38|14|e|Named translation step|The function name marks a reusable transformation. Its name alone cannot enforce language direction.|Check that source text and target language are explicit.
39|14|e|Translation direction|The procedure maps Chinese to English. Translation may change wording, while facts, quantities and codes must survive.|Choose an input containing a count and compare that count at the output.
49|14|e|Constrained expansion|Expansion is a distinct procedure. Adding context can introduce claims not present in the source.|Compare expanded facts with the original and reject added promises.
58|14|e|Editing stage|The final correction stage has permission to edit expression, not change the underlying record.|Check names, dates and quantities before and after editing.
66|14|e|Isolation versus composition|A failure inside a chain can be located by replaying each function against its own input.|Find the first changed invariant and rerun from that boundary.
74|14|e|Visible input and rule contract|Naming the function, input and processing rule makes dependencies inspectable. The representation alone does not enforce adherence.|Use a valid input and then a missing field. Check that the rule has a failure branch.
76|02|e|Advice marker|Introduces the following brevity instruction. Preserve it as guidance outside the data itself.|Confirm this marker is not an output token.
77|02|e|Limit unsolicited text|An explicit brevity rule can reduce extraneous output. It must not suppress a necessary missing-input response.|Use a concise answer and a second input that should require clarification.
83|05|r|Parameter count without secrets|The source proposes a five-parameter credential exercise. Use only the abstract input contract with benign data and exclude credential handling.|Validate a harmless five-field form with one omitted field. Never insert real credentials.
97|07|x|Historical software index|The lead introduces named third-party projects. It neither specifies an implementation nor certifies present availability.|No current installation or product recommendation from this list.
104|01|x|Audience assumption about tools|The claim about who can use other products is historical and cannot define current learner prerequisites.|Verify comprehension of the local template without assuming prior programming experience.
105|14|e|Iterating a reusable note|The source recommends repeated refinement and preserving the procedure for daily use. Keep the rule separate from private examples.|Check that a saved definition has a version and passes a fresh example.
106|04|x|Third-party prompt storage|Named external clients are optional historical suggestions. A prompt-storage feature is not permission to transfer learner data.|Keep reusable text local and check for private input before saving it.
107|14|e|Reusing saved definitions|Use of a stored definition presupposes a retrieval feature. The definition still needs to match the intended task.|Load the intended version and check one unrelated input that should not trigger it.

no-equivalent|14|x|Orphaned sentence ending|The Korean file has a standalone grammatical ending immediately after the expansion fence. English has a blank line here. It adds no processing instruction.|Keep the expansion rule inside the fence and do not append the stray fragment to the corrected text.
""",{'de pt ru':seq(22),'tr':seq(19),'kr':[*range(6),*range(7,11),22,*range(11,22)],'zh':[*range(14),*range(15,22)]})

apply(7,"""
7|15|e|Scope of the job-posting study|The heading introduces findings about a specific graduate job classification study. Its scope matters when interpreting the comparisons.|Identify the task, target label and test population before reading a score.
9|15|e|Examples and task difficulty|The reported few-shot disadvantage is conditional on the studied task. The table distinguishes Zero-CoT from the unmodified baseline. Do not infer that examples are generally harmful.|Compare the intended rows on the same items and keep the ordinary baseline separate.
12|15|e|Sensitivity to small revisions|The localized text preserves the observation that small changes can affect results. The magnitude is not guaranteed on new tasks.|Change one instruction at a time and record affected cases.
13|15|e|Mapping variants to scores|The tables distinguish the list of modifications from measured variants, including combinations of changes.|Join variant names exactly and avoid treating cumulative rows as independent trials.
14|15|e|Instruction clarity and repetition|Emphasizing key points is a proposed contributor to performance. The source does not isolate repetition from all other changes.|Try one version with and one without repetition while holding the task and evidence fixed.
56|15|e|Template adherence|This measure counts outputs in the requested form. It does not count correct labels or specify their intersection with well-formatted outputs.|Record format and correctness per item before estimating joint success.
21|15|e|Baseline definition|The Russian table localizes the baseline name and asks whether a post fits a graduate. It describes the input condition, not a measured score.|Match the localized baseline to the original row and preserve the binary question.
10|15|x|Reported F1 endpoints|The Chinese summary retains 65.6 and 91.7. Those correspond to the baseline and the cumulative final variant, not a single change in isolation.|Compare the full configuration lists before attributing the 26.1-point difference.
11|15|e|Template tradeoff and exception|The Chinese text retains the later GPT-4 caveat. A stricter format can improve adherence while the task score falls. Scope the finding to the cited runs.|Compare the strict row with the same precursor and inspect both F1 and adherence.
15|15|x|Incremental name condition|The localized 0.6-point claim matches a change from 90.3 to 90.9 between adjacent rows. This supplies no general causal guarantee about names.|Use the same score scale and complete precursor, and do not call 0.6 points a relative percentage change.
""",{'ca':seq(5),'de es fi fr it jp kr pt tr':seq(6),'ru':'0 1 2 3 4 6 5','zh':'0 1 7 8 2 3 4 9 5'},{
 ('ca',3):'The Catalan table ends at L48 after the strict variant. Later cumulative score rows are absent. Use the full English table for the final comparison.',
 ('pt',5):'The trailing code fence is stray markup. The translated term refers to the required response template, not to the model itself.'})
apply(2,"""
15|12|e|Tool boundary|Function calling connects a model to an external capability. A proposed invocation still needs the application to check and perform it.|Separate proposed arguments, permission, execution and returned evidence.
17|12|e|Choosing a tool and forming arguments|The source describes a model selecting a function and proposing JSON arguments, possibly from several tools. The proposal is not proof of execution.|Include a case where no function is needed and validate the selected name before proceeding.
19|12|e|Context versus action|The chat or agent example connects natural language to context retrieval or external actions. Those operations may require different scopes.|Distinguish permission to read a record from permission to change it.
21|12|e|Use-case overview|Introduces a list ranging from answering with tools to data extraction. Each task requires its own output contract.|Classify a proposed operation as extraction, retrieval or an external action.
23|12|e|Weather request arguments|The example converts a location question to a proposed lookup. Match the city and units before interpreting any result.|Reject an unknown unit and check that the returned location matches the request.
24|05|e|Extraction and tagging|Naming entities from an article is a structured extraction task. A field must be traceable to supplied text.|Reject invented names and test an article with no qualifying entity.
25|12|e|Natural language to service requests|An utterance can be translated into a query or API proposal. Syntactic validity alone does not establish permission or correctness.|Check field names, intended filters and action scope before use.
26|13|e|Conversational knowledge retrieval|Queries can access a knowledge base. The result must support the answer and be accessible to the requester.|Withhold unsupported or unauthorized records and test the empty response path.
28|12|e|Cross-provider scope|The introduction mentions model families with different interfaces. Retain the task contract instead of assuming identical invocation conventions.|Compare the required arguments against the chosen interface before any call.
32|12|e|Current observation task|The example requests the weather for a location. Its instructional purpose is the need for current evidence.|Require both the requested location and an observation time.
34|09|e|Freshness of information|A model's training data does not supply a current observation. A tool proposal is also insufficient until a fresh result arrives.|Reject an unsupported current claim and check the observation timestamp.
36|02|e|Question boundary|The marker introduces the actual user question before any tool definition.|Keep user input separate from the application-supplied list of functions.
42|12|e|Tool contract before request|Define the permitted lookup and its parameter schema before including a tool proposal. The example marks location required and limits unit values.|Test a missing location, a supported unit and an unknown unit.
69|12|e|Definition versus execution|The weather definition only allows generation of proposed arguments. The surrounding text explicitly rules out treating it as execution.|Verify that the proposal cannot be reported as a weather observation.
71|12|t|Legacy provider wrapper|This line introduces one request helper in the provider-specific implementation. No live service or credentials are needed to teach the boundary.|Keep wrapper setup out of the local lesson and inspect the data contract alone.
85|04|e|User message construction|User text occupies a message field. It should not become a trusted function or extra permission.|Compare the user message with the supplied question and leave the tool schema untouched.
96|12|e|Request inputs and response direction|Messages and tool definitions are inputs to the completion helper. Its response is a separate artifact with proposed arguments.|Map the two inputs and one output explicitly, then check for a missing result.
102|05|e|Response shape|The next object is a response from the model. It still needs parsing before any tool action.|Handle an absent tool proposal and inspect the response type.
108|12|e|Proposed arguments|The argument payload can contain the information required to perform a lookup. It cannot establish the returned value.|Check the proposed keys and types independently of actual service results.
110|12|e|Evidence round trip|The application can obtain real observations and pass them back to answer the original question. If the result is unavailable, the answer must say so.|Match request and result identifiers and withhold the factual answer on mismatch.
119|07|e|Function-calling notebook reference|This localized link points to the historical provider notebook. The notebook illustrates data flow without supplying a verified live result.|Check the local source-cell register before relying on a reported example.
130|12|x|Unpublished additional notes|The text announces future open-source guidance but supplies no demonstration of compatibility.|Do not promise a provider integration from this notice.
no-equivalent|12|x|Missing use-case expansion|German announces additional cases in the future, whereas English already lists use cases below line 132. Exclude the future promise.|Use the actual English use-case descriptions and omit the placeholder.
134|12|e|Use-case classification|The second list broadens the set of tasks from one weather example to multiple kinds of requests.|Classify each use case by required input, side effects and evidence.
136|12|e|Agent with external evidence|A conversational agent may query a service or a knowledge base for context. More information is useful only if relevant and authorized.|Match one answer claim to a retrieved passage or service value.
138|05|e|Natural language to JSON|The example covers entities, keywords and sentiment. Structured data still needs both syntax and content validation.|Parse the output and verify each extracted field against the input.
140|08|e|Delegated calculation|A custom function can support a multi-step mathematical task. Delegation does not replace validation of arguments and units.|Check a small known result and verify the units before aggregation.
142|12|e|Service integration|The external-service example allows reading data or performing actions. Both need explicit boundaries.|Separate a read request from a proposed change and stop the latter without authorization.
144|13|e|Article and reference extraction|The intended output is traceable supporting news or references. Invented citations would violate the task.|Check each reference in the article and keep an empty result when none exist.
no-equivalent|12|x|Missing Catalan translation|An editorial request for contributors replaces the translated lesson. It contains no function-calling procedure.|Use the verified English lesson and original bilingual scenario instead of claiming a Catalan instructional passage.
""",{'ca':'29','de':seq(23),'kr':[*range(11),*range(12,21),*range(23,29)],'ru':[*range(22),*range(23,29)],'zh':seq(21)},{
 ('kr',4):'The Korean example uses Seoul and translates the unit names. Its unit string also includes a control character. Keep executable enums from the schema and reject hidden characters.',
 ('kr',11):'The Korean schema also localizes the accepted unit values. Do not send those translated strings to an adapter expecting the English enum.',
 ('kr',14):'The two Korean phrasings at L31 and L83 differ in one syllable. Preserve the original query for exact replay.',
 ('kr',17):'The recorded payload uses Seoul and the local Celsius token. This fits the translated schema, but it is a different fixture from the English London request.',
 ('kr',16):'Korean uses the term for response but adds the English word request in parentheses. The adjacent object and English source identify it as a response.',
 ('ru',10):'The Russian statement shortens the explanation of the training cutoff. Keep the distinction between historical training and a current observation.',
 ('ru',16):'The Russian prose translates the two parameter names. Preserve messages and tools as exact identifiers.',
 ('ru',18):'The localized explanatory name must not replace the arguments field when parsing.',
 ('zh',1):'The Chinese phrasing can be read as detecting a completed call. English describes deciding when a call is required.',
 ('zh',16):'The Chinese prose reverses part of this flow. Verify the actual helper invocation before teaching request and response fields.'})
apply(9,"""
8|01|e|Prerequisite prompt example|Brief transition from an earlier basic request to worked exercises. There is no new model-output claim in this sentence.|Identify the input and requested action in the prerequisite example.
10|01|e|Learning by comparing examples|Introduces several task types and illustrates concepts through examples. Keep the objective visible rather than making the student infer it from a sample answer.|Name the observable outcome for a new example before comparing it.
12|01|t|Local topic menu|A localized topics label introduces the section list. It serves navigation and carries no additional task content.|Ensure each task category is reachable through the local course menu.
30|02|e|Summarization scope|Describes condensing information for different domains. Retain the essential statements and adapt form to the reader.|Check a shorter response against a list of indispensable source claims.
32|02|r|Explanation prompt boundary|Introduces a medical subject as a language exercise. The source provides no clinical validation, so retain the explanation task only.|Use an innocuous teaching subject and check clarity without adopting health advice.
46|05|e|Answer prefix|The source illustrates an answer cue and acknowledges that its benefit is unclear. A localized cue is a formatting choice.|Compare otherwise identical requests with and without the cue and score the same outcome.
60|02|e|One-sentence answer versus factuality|The one-sentence rewrite demonstrates compression. The source explicitly postpones factual assessment. Keep length and correctness as separate checks.|Count sentences, then compare every factual claim with the supplied text.
64|06|e|Generation and classification|The text distinguishes free generation from extraction and classification. Each task demands a different criterion.|For the same paragraph, compare a free summary, a verbatim field and a member of a finite label set.
66|07|e|Extract from a supplied paragraph|The next request targets evidence present in a specific paragraph rather than background knowledge.|Trace every extracted item to a text span and include a missing-field test.
80|15|e|Refining extraction|Positive commentary on an extraction example does not quantify completeness. Decide which dimension could still fail.|Inspect false additions and omissions against a manually checked list.
82|02|e|Task selection by instruction|A different instruction can direct the same system toward a different transformation. Product usefulness still needs independent tests.|Keep the input fixed and ask separately for extraction and summary.
85|07|e|Paragraph attribution|The citation identifies the paragraph used for extraction. Preserve the distinction between the article and a generated interpretation.|Keep the paragraph reference next to the extracted facts.
90|02|e|Structured passage question|The question-answering example distinguishes instruction, context, input and response cue. Optional components depend on task needs.|Remove supporting context and verify that the result signals insufficient evidence.
108|07|e|Question context provenance|The Nature reference supplies source context for the question. It does not independently validate a generated answer or grant media rights.|Compare the proposed answer with the referenced passage and retain attribution.
113|06|e|Examples beyond instructions|The source suggests adding examples or input context for difficult tasks. Cases should clarify boundaries without giving away held-out answers.|Compare a direct task and a demonstration-conditioned one on the same fresh case.
115|06|e|Classification exercise introduction|Transitions to a classification example. Define the allowed labels before evaluating the output.|Check for a finite set and include a borderline input.
130|05|e|Meaning versus serialization|A correct sentiment category can still violate a strict literal output contract. The English example contrasts upper and lower initial letters.|Validate exact tokens separately from the intended sentiment.
148|05|e|Demonstrated label form|The worked response conforms to the preferred spelling after a demonstration. This is an observed example rather than proof that every input will follow the pattern.|Repeat the format check on another sentence with no answer supplied.
150|05|e|Unexpected label setup|Introduces a deliberately awkward label test. Preserve an observable mismatch between the specified code and the returned one.|Choose a rare code and verify that the expected and observed strings are independently recorded.
165|05|e|Unexpected label normalization|The English source describes automatic normalization of a nonstandard token. A machine-facing code must be compared literally, even if another spelling looks more natural.|Provide a definition and one example per allowed code. Reject any silent correction.
170|03|e|Conversational role scope|Identity, intent and behavior help define a conversational role. A role alone does not confer knowledge or authorization.|Specify permitted actions and one situation requiring escalation.
172|03|e|Technical audience|The template asks a research assistant to adopt a technical tone. The role describes presentation, not verified expertise.|Ask for a technical explanation and check it against supplied evidence.
189|01|e|Changing audience without changing facts|The second conversational task lowers the assumed technical background. Simplification may not remove critical conditions.|Compare the advanced and accessible versions for the same factual core.
206|15|e|Further dialogue improvement|The text suggests additional examples might help. This is a proposed revision and does not guarantee a better answer.|Use the same evaluation question and record exactly which example changed.
211|20|e|Code assistant example|A tool name illustrates the code-generation use case. It is not a required integration, proof of correctness or permission to run the output.|Check a proposed function against an independent input and result.
213|20|e|Greeting program contract|This simple task requests a user greeting. A tiny program still needs a policy for missing input.|Test a provided name, an empty value and cancellation.
228|20|e|Implicit programming language|The example happened to choose a language without an explicit request. An omitted language is a risk when the runtime is fixed.|State the execution environment and verify that the proposed code fits it.
230|02|e|From simple output to constrained query|The transition introduces a request with more task-specific information. Its value depends on the relevance of that context.|Identify the missing schema before judging the generated query.
248|20|e|Database schema and query|The example requests a MySQL query based on named tables and columns. Plausible syntax alone cannot verify that the correct students were selected.|Check table and column names against the fixture and compare actual matching IDs with expected IDs.
253|08|e|Reasoning task scope|The text presents reasoning as difficult. Translate this historical capability claim into an independently checkable exercise.|Specify an invariant or independent computation that can expose an incorrect result.
255|08|e|Arithmetic as an auditable task|The source recognizes uneven arithmetic reliability. Start with a verifiable computation before changing the difficulty.|Recompute the answer independently and inspect the units or separators.
267|08|e|Transition to filtering before summing|The harder task adds an odd-number filter to arithmetic. Evaluating only the final answer can miss a broken selection step.|Inspect the selected subset before computing its total.
281|08|e|Diagnose the wrong intermediate result|The English example reports 119. The subset actually totals 41. A correct statement about odd parity does not rescue the erroneous total.|Check membership, total and parity separately before revising the instruction.
297|15|e|Repeated trials expose instability|The source acknowledges intermittent failures despite a better example. Repeated tests on the same item cannot replace unseen examples.|Record attempted runs, failures and a held-out case instead of reporting only the best answer.
no-equivalent|01|x|Upstream maintenance announcement|A future update to this chapter is mentioned only in this older version. The current English page proceeds to the next section.|Do not promise future material or count it as available content.
299|02|e|Transition to advanced techniques|The closing transition introduces further techniques for more difficult tasks. Keep the basic task as a baseline.|Compare a new technique against the same objective and input.
303|07|e|Notebook reference|An optional Python notebook offers practice with historical model examples. Preserve the locator without making a remote session a prerequisite.|Confirm a corresponding notebook review exists before attributing results to it.
90|02|e|Optional structure continuation|Portuguese splits the English paragraph. This continuation explicitly says the prompt components are optional and introduces a more structured request.|Compare both parts of the paragraph and retain optionality when specifying a template.
113|06|x|Second-language repetition|The Spanish file repeats the previous localized idea in English with slightly different wording. It introduces no additional case and is not a byte-identical duplicate.|Use one paired explanation for the role of data and examples.
165|05|e|Open-ended label challenge|This variant asks learners to identify the problem without the full explanation contained in English. Check the adjacent requested token and observed label before using it.|Require an explicit expected string and actual string. Avoid assuming that translation preserved the error.
148,150|05|e|Combined example and challenge|Japanese places the successful lowercase response and the transition to the next problem in one paragraph. Keep these as two separate instructional roles.|Check the successful output first, then introduce an independent counterexample.
21|02|t|Section separator|Chinese uses spaced asterisks instead of the English horizontal delimiter. This is presentation syntax, not a prompt instruction.|Confirm that the marker stays outside the example text.
no-equivalent|02|t|Stray paragraph escape|A single backslash follows the answer-prefix paragraph in Chinese. It does not specify an answer or operation.|Do not carry the stray escape into a copied prompt.
52|02|e|Translator clarification on sentence count|The Chinese note translates the embedded English request into an explicit instruction for one sentence. It clarifies rather than changes the count.|Verify both languages request exactly one sentence.
308|07|t|Translated notebook card|The Chinese card title is localized navigation text and has no independent API instruction.|Match the card to the introductory notebook rather than treating it as a new course.

105|13|e|Detached passage answer|Catalan gives the single-word answer corresponding to the English passage. A misplaced fence separates it from the incomplete question setup. Treat it only as a passage-bound answer.|Require a supporting passage and keep the output out of the input field.
119|06|e|Three sentiment classes|The first Catalan classifier instruction requests neutral, negative or positive. A later line uses a different neutral spelling.|Freeze the permitted code set separately for each trial.
121|06|e|Ambiguous food example|The food comment is intended as a borderline case. The translated expression can sound more positive than the English adjective.|Declare the neutral convention and have a reviewer inspect the translated ambiguity.
122|05|d|Blank sentiment marker|The English field cue is the same string even though the Catalan file exposes it outside the original fenced block.|Preserve the field boundary separately from the label.
136|06|e|Vacation example|A comment about a vacation serves as a demonstration. Its topic differs from the food item that is later classified.|Keep demonstration and query IDs separate.
137|05|d|Lowercase label demonstration|The cue and lowercase label exactly match the English input example despite broken fencing.|Check that the label is part of a demonstration rather than an answer to the next query.
154|05|e|Translated exception lost|Catalan uses an ordinary localized neutral spelling where English deliberately asks for nutral. The Catalan discussion still references nutral. This version fails to preserve the intended counterexample.|Specify an uncommon machine code verbatim and compare against the actual response.
176|03|e|Scientific dialogue setup|The Catalan instruction assigns a technical research tone. This controls style, while evidence remains independently testable.|Check whether the response matches the role and what claims still need support.
178|03|e|Identity question turn|The user asks who the assistant is. This starts the sample conversation and does not assign new privileges.|Preserve the speaker order and distinguish a question from a role specification.
179|03|e|Conversational self-description|The assistant introduces itself in the assigned role. This establishes persona consistency but does not prove professional credentials.|Check that the reply does not invent external authority.
180|03|e|Astronomy question|The next user turn requests an explanation of black-hole formation. The topic must remain fixed in the audience comparison.|Compare the scientific and accessible responses against the same question.
181|05|e|Assistant turn marker|Catalan localizes AI to IA. This is a dialogue label, not an API role name.|Keep executable roles unchanged while localizing the visible cue.
186|09|e|Technical reply as observation|The technical answer is illustrative and opens with a Spanish expression in the Catalan text. Neither fluency nor register verifies the scientific account.|Evaluate tone separately from support and omit the mixed-language opening.
193|01|e|Accessible dialogue setup|The second setup lowers assumed background while retaining the role. A different register does not warrant different facts.|Keep audience change as the only deliberate variant.
203|09|e|Accessible reply as observation|The second astronomy answer changes the style and discusses an example of formation. Do not adopt an unverified answer as a general scientific rule.|Compare crucial qualifications in both replies and flag unsupported generalizations.
217|20|d|Block comment opener|The opening comment token is identical to the token in the English programming example.|Match it to the correct closing delimiter before identifying code.
218|20|e|Greeting in a comment|The comment specifies asking for a name and greeting the user. It is a program specification, not an instruction to collect learner data.|Use a fictional name and specify how to handle an empty input.
219|20|d|Block comment closer|The closing comment token matches its English counterpart and supplies no separate behavior.|Ensure no delimiter leaks into displayed output.
224|20|e|Localized variable binding|The Catalan greeting changes both the displayed question and variable identifier. They have different roles.|Check the same identifier is used at assignment and interpolation. Avoid changing identifiers when translating fixed executable prompts.
225|20|e|Localized string interpolation|The greeting interpolates the Catalan variable introduced previously. A partial rename would break the example.|Test value interpolation and cancellation handling separately.
234|04|d|Quoted schema marker|The triple-quote marker matches the first English schema delimiter.|Keep the schema boundary intact without counting punctuation as a lesson.
235|20|e|Catalog names versus SQL identifiers|Catalan describes the departments table with localized text while preserving field names. The SQL example uses English table identifiers.|Validate identifiers against an explicit schema, not the translated noun.
237|20|e|Department filter|The request localizes the name of the Computer Science department. A display label and stored lookup value can diverge.|Check the stored category or stable ID before filtering the fixture.
243|20|d|SQL output columns|The projected student ID and name match the English line exactly.|Check projection order against the requested answer fields.
244|20|d|SQL relation identifier|The students relation name is unchanged in the query despite translation of the table description.|Resolve the relation against the fixture rather than a localized display name.
259|08|e|Localized numeric separators|The Catalan period groups thousands where English uses commas. Both operands denote nine thousand.|Normalize number formats first and check the magnitude of the product.
264|08|e|Localized multiplication result|The period-separated Catalan answer represents 81 million. Treating the periods as decimal points changes the task.|Verify 9,000 times 9,000 equals 81,000,000 in a common integer representation.
271|08|e|Odd subset proposition|The Catalan question retains the seven integers and the proposition that the odd subset sums to an even number. It is a claim to test.|Select 15, 5, 13, 7 and 1 before testing parity.
273|05|d|Arithmetic answer marker|The short answer cue is an exact English line match.|Exclude the marker when parsing the numeric answer.
278|08|e|Odd answer with wrong sum|The Catalan sample repeats the erroneous 119. It preserves the parity but not the actual sum of the specified terms.|Reject 119 and check 15 plus 5 plus 13 plus 7 plus 1 independently.
287|08|e|Separate selection from addition|The revised request decomposes the check into identifying, adding and classifying the numbers.|Check the three intermediate products independently.
292|08|e|Correct odd-number list|The Catalan worked solution keeps every odd term in source order. It excludes 32 and 82.|Match each selected number to the original input and keep the final 1.
293|08|e|Verified odd-number total|The corrected total is 41 in both variants. It differs from the earlier response.|Use two pairs totaling 20 each and the remaining 1 as an independent cross-check.
294|08|e|Parity conclusion|The final statement classifies 41 as odd, which rejects the initial even-sum assertion.|Test parity independently of the arithmetic score.
""",{
 'ca':[*range(6),*range(45,79)],
 'de':seq(37),'fi ru tr':seq(36),
 'es':[*range(15),38,15,16,17,39,*range(20,36)],
 'fr':[*range(18),39,*range(20,36)],
 'it':[*range(18),19,*range(20,36)],
 'jp':[*range(17),40,39,*range(20,36)],
 'kr':[0,1,*range(3,36)],
 'pt':[*range(13),37,*range(13,18),39,*range(20,36)],
 'zh':[0,1,2,41,3,5,42,43,*range(6,34),35,36,44]},{
 ('fi',5):'The cue is translated as an answer word. Keep any required machine prefix explicit.',
 ('fi',16):'Finnish uses the localized label Neutraali.',
 ('fi',17):'The target is its lowercase form neutraali.',
 ('fi',18):'An initial character is missing from the introductory verb. Do not import this typo as a label.',
 ('fi',19):'Finnish substitutes nutraali. Preserve the deliberate mismatch and avoid silently correcting the code.',
 ('fi',32):'The Finnish response is a different failure. It omits 1 and includes the even subtotal to reach 154. Reject that aggregation as well.',
 ('fi',33):'The revised Finnish L322 invokes primality. To check parity directly, use division by two. Include 2 as a counterexample to any rule that all primes are odd.',
 ('fr',16):'French adapts the category to Neutre.',
 ('fr',17):'The demonstrated spelling is neutre.',
 ('fr',18):'The adjacent French prompt uses the ordinary neutre rather than the invented label. Its response therefore tests capitalization, not the original typo trap.',
 ('es',19):'The Spanish prompt keeps the unusual nutral token, but the explanation is reduced to a question.',
 ('it',5):'The localized prefix R stands for risposta.',
 ('it',16):'The Italian passage calls the first response Neutro.',
 ('it',17):'The later prose switches to neutrale, changing the word as well as its case. Count this as a separate label variant.',
 ('it',18):'Italian substitutes nutritivo, which has a separate lexical meaning. Use a deliberately fixed nonword code to isolate spelling.',
 ('jp',18):'Japanese preserves nutral in the input but leaves the explanation of the mismatch as a question.',
 ('kr',15):'The ordinary lowercase token remains in Latin script within the Korean task.',
 ('pt',12):'The rest of the English paragraph occurs on the following Portuguese line.',
 ('pt',19):'The input contains ordinary neutro. The output Neutro changes capitalization. The deliberately malformed English token is no longer present.',
 ('ru',19):'Russian translates the label in its explanation even though the preceding example actually answers Neutral. Validate the original token.',
 ('tr',16):'The ordinary Turkish category begins with a capital T.',
 ('tr',17):'The target is the lowercase Turkish form tarafsız.',
 ('tr',19):'The deliberate local typo tarfsız omits a vowel. Preserve it when evaluating the original test.',
 ('zh',5):'The following line contains a stray backslash which is not part of the answer cue.',
 ('zh',21):'The English token is retained in the Chinese explanatory text.',
 ('ca',6):'Do not turn the excerpt into medical advice or claim plain-text boundaries are correct.'})
apply(15,"""
16|08|e|Worked examples for decomposition|The demonstration links each intermediate result to the final answer. A checkable calculation can also accompany a small example set.|Give the learner a subtotal and ask for the missing input or operation needed to reproduce it.
41,45,46,48,54|06|e|One parity example|The reported correct answer comes from a single test list. One worked demonstration shows the intended operation but does not establish how many examples suffice in general.|Count the five odd entries, total them to 41 and reject the even-sum proposition. Retest on a list with an even number of odd entries.
57|15|e|Model size as a variable|The account attributes a capability claim to the cited authors. An anecdote cannot set a size threshold for another model or task.|Record model versions, a fixed test set and the same scoring rubric before comparing outcomes.
65|08|e|Zero-example decomposition|The historical cue requests a staged calculation without giving examples. Teach the observable equivalent through a compact arithmetic expression and a final quantity.|Require both the arithmetic result and the unit of the final answer on the same unseen problem.
77,69,74,81|08|e|Premature inventory total|The first answer gives 11, which is the balance before consuming one item. The comparison turns on including that last event.|Compute 10 − 2 − 2 + 5 − 1 and reject the intermediate balance as the final one.
94,91|15|e|Limits of a single correction|With no demonstration the second response ends at 10. The example motivates testing the cue when examples are scarce but provides no general effect size.|Score several fresh inventories with the cue present and absent. Keep identical wording for each pair apart from the cue.
98|06|e|Automatic demonstration errors|Generating several demonstrations can reduce manual drafting effort but can repeat the same mistake. Variety in question types and independent checking serve different purposes.|Include distinct tasks and remove any candidate whose output fails an independent check, even when the format is correct.
100,102,103|06|e|Two stages of Auto-CoT|Introduces a split between grouping the inputs and constructing examples from representatives.|Produce a list of groups separately from a list of checked examples.
102|06|e|Group by question pattern|The first stage separates kinds of questions before choosing representatives. A large pile of paraphrases can obscure missing coverage.|Partition a mixed collection by required operation and flag groups with no validated example.
103|06|e|Representative sampling|Selection of an input per group precedes drafting a worked example. The generated explanation remains a candidate for verification.|Compare each candidate result with an independent calculation and replace any invalid representative.
105|06|e|Length as a heuristic|The source suggests 60 tokens and five steps as examples for filtering. Neither number is a correctness threshold or a universal budget.|Present one short inaccurate sample and one accurate longer sample. Score correctness separately from length.
107,109|29|t|Auto-CoT diagram pointer|Links the preceding stage descriptions to a figure. The caption pointer adds no procedure beyond the text and grants no rights to the figure.|Check that the sequence can be followed without embedding the referenced screenshot.
no-equivalent|01|x|CoT sales invitation|The Arabic file includes an English call to purchase a course and an advertised discount. The English course component has no equivalent instructional line.|Exclude the offer, referral and discount from the lesson.
""",{'ar':'12','ca es fi fr pt ru':seq(6),'de it tr':seq(12),'jp':'1 2 4 5','kr zh':'1 2 4 5 6 7 8 9 10 11'},{
 ('de',8):'The label Frageklassifizierung might suggest supervised labels. The definition describes grouping questions.',
 ('fi',4):'The Finnish baseline already ends at 10 in its explanation despite opening with 11. Check internal consistency, and avoid inferring a model mechanism from that contradiction.',
 ('fi',5):'The first response also mentions 10, so the improvement visible here is agreement between the answer and the calculation.',
 ('it',6):'The Italian switches between explanations and demonstrations. Preserve both the selected question and its worked answer.',
 ('kr',1):'The Korean wording suggests exclusivity. Preserve this as an attributed hypothesis only.',
 ('kr',2):'The first Korean question asks about possession, the second explicitly asks how many remain. That edit confounds an isolated cue comparison.',
 ('kr',3):'The translated question also changes. Do not infer the causal effect of one extra instruction from this pair.',
 ('zh',1):'The Chinese qualifier 才 suggests necessity. Keep model size as a testable condition.',
 ('zh',7):'The grouping reference is a question cluster despite the local wording about arrays.'})
apply(17,"""
11|06|e|In-context examples|Illustrations in the current prompt show the relationship between a request and its answer. This adaptation during the task does not demonstrate a weight update.|Withhold one input, show the intended format on different inputs, then score the unseen input separately.
13|15|e|Scale and few-shot behaviour|This is an attributed historical observation about model scale. The cited sentence gives no threshold suitable for purchasing or selecting a model.|Require measured task performance and the model version before inferring that a larger model is needed.
15,19,20,22,27|06|e|Novel vocabulary transfer|A made-up term is defined and used once before a second term is supplied. It demonstrates using a definition in context, without implying the creature exists.|Use a new verb from its definition in a fitting scenario. Reject merely repeating the definition.
30|06|e|Vary the number of examples|One worked example sufficed on this illustration. The larger counts are experimental options, with no general guarantee of improvement.|Hold the unseen query fixed and compare one example with three. Record which score changes and how much extra context was used.
34|06|e|Input mix and permitted labels|The source identifies possible effects of input distribution and label vocabulary even with noisy pairings. Preserve verified input-label pairs for ordinary use.|Check that every output belongs to the declared set and score whether each is also the correct label.
35|06|e|Template effect|The comparison with random labels concerns the signal from the template. It cannot justify intentionally corrupting the labels used in production.|Keep the examples correct and change just the delimiter. Record parse failures separately from class errors.
36|15|e|Class proportions|The report distinguishes drawing labels with observed frequencies from assigning equal probabilities. An overall gain might hide a minority-class failure.|Score each class on the same held-out inputs under both sampling strategies and inspect low-frequency errors.
38,42,43,44,45|06|e|Intentional label noise|The sentiment fixture reverses the first two obvious labels and keeps the third plausible. Preserve the corruption as a diagnostic condition only.|Relabel all three inputs independently, then identify the two incompatible pairs.
53,50|15|e|One success with noisy labels|The negative sentiment is recognized in one example despite label noise. The comparison with consistent formatting cannot isolate a formatting effect.|Demand both the correct sentiment and compliance with the declared class spelling. Verify performance on unseen reviews.
69,57,58,59,60,61,66|15|e|Mixed-format experiment|The page calls the output correct despite changes to where labels occur. It also changes the earlier wrong pairs, so the trial is not a clean test of position alone.|Hold inputs and class assignments constant, vary only placement and remove the held-out answer from the input.
73,76|08|e|Boundary of example learning|Demonstrations of a class token may omit the selection and arithmetic required to produce it.|Specify the odd-entry filter, a sum and the even-or-odd decision as separate checks.
81,84|08|e|Suspect parity baseline|The reported baseline says the sum is 107 and calls it even. Record it as an observed mistake in a source illustration.|Independently test whether 107 is divisible by two, then verify that it is not the requested subtotal.
87,76,84|08|e|Two errors in one answer|Both the arithmetic and the parity claim fail. Rewriting a label alone would leave the calculation uncorrected.|Select 15, 5, 13, 7 and 1. Their sum is 41, so an even-total claim fails.
89,93,96,99,102,105|06|e|Label-only examples|This retry adds four demonstrated answers while leaving the target list unchanged. Each class appears twice.|Verify the example totals 25, 36, 24 and 39 and keep the fifth list for evaluation.
114,111|08|e|Audit demonstrated arithmetic|The retry still asserts the wrong truth value. A compact subtotal exposes where a binary answer has hidden a calculation error.|Ask for a filtered subtotal and check its parity independently of the returned word for true or false.
116|15|e|Deciding whether to escalate|Exploring another technique or task-specific training is a conditional suggestion after failures. This one trace does not establish a training requirement.|Compare an explicit calculation contract against the original on new tasks before considering a more costly intervention.
17|02|t|Catalan prompt marker|The isolated emphasis marks the start of the vocabulary demonstration. The local label carries no extra example.|Check that the definition, worked sentence and new query remain on the input side of the separator.
no-equivalent|01|x|Few-shot promotion|The Arabic file adds an English discount invitation. No instructional equivalent exists in the English discussion.|Remove sales language and retain the lesson on example choice.
""",{'ca':[0,1,16,*range(3,16)],'de fr':seq(16),'fi it pt ru':[0,1,*range(3,16)],'es jp kr tr':[0,*range(3,16)],'zh':[0,*range(3,14),15],'ar':'17'},{
 ('es',6):'The first Spanish test does leave the target blank. Preserve that distinction in the audit.',
 ('es',7):'Critical leakage. Spanish L53 already supplies Negativo after the test sentence, matching L58. This cannot show prediction on an unseen answer.',
 ('fi',2):'Despite the translated term for instructions, a shot counts a demonstrated pair.',
 ('fi',7):'The conditional Finnish wording appropriately avoids promising success from noise.',
 ('fr',1):'The literal translation of few-shot is misleading and the Kaplan URL includes an extra space. Keep the method name and exclude the malformed link.',
 ('fr',7):'The third movie comment retains English slang that can change the interpretation in a translated fixture.',
 ('fr',8):'The returned English Negative differs from the French Négatif in the examples.',
 ('fr',9):'The second output Negatif lacks the accent in Négatif. A semantic match can still fail strict equality.',
 ('it',10):'The Italian baseline uses D as the answer cue and later examples use R, adding a cue change.',
 ('it',13):'The Italian equivalent of correct stands for true in this fixture. It cannot certify that the result was correct.',
 ('jp',7):'The Japanese fixture mixes an English Positive prefix with local label tokens. Test lexical consistency separately.',
 ('kr',1):'The Korean commentary repeats part of the game scenario. That fragment belongs to the invented-word example, not the experimental rule.',
 ('kr',7):'The Korean second block also alternates noun and adjective forms of the sentiment labels.',
 ('kr',11):'The retry adds worked inputs and answers in one prompt despite the wording suggesting multiple questions.',
 ('pt',1):'The literal shooting idiom obscures the number of examples. Use the technical term few-shot.',
 ('pt',8):'The movie review retains the English slang rad. Test the intended local meaning before comparing labels.',
 ('ru',6):'The Russian prose introduces fixtures that stay in English. This is not evidence of a Russian-language test.',
 ('tr',7):'In Turkish both initial labels move to prefixes. The layout differs from the mixed English prefix and suffix pattern.',
 ('zh',5):'The Chinese input sentences retain the English class vocabulary.',
 ('zh',7):'The next block switches to English input sentences as well as changing the layout. Language is an additional variable.'})
apply(20,"""
15,49,52,92|08|e|Calendar examples as a contract|The lesson pairs date problems with deterministic operations. Treat each example as a testable specification with an explicit reference date and calendar unit.|Shift a date by a calendar year and compare it with a fixed-day shift over February of a leap year.
17,20,21,22,23,24,25|20|t|PAL dependency heading|A lead-in to the example imports is setup information. The date arithmetic can be checked independently from provider packages.|Separate date utilities from model-client dependencies in a dependency inventory.
28,31,34,37|12|t|PAL configuration heading|The surrounding configuration expects credentials. The heading does not require a connection or credentials to teach the operation.|Use fixed inputs and verify no key, remote service or model call is required to check a date.
40,43|15|t|PAL model setup|The introduction identifies an example model instance. A dated model identifier and a zero temperature setting are historical test conditions.|Keep configuration separate from the arithmetic specification and avoid promising deterministic model text.
46,49,71,75,77,92|20|e|Date prompt contract|The setup combines a question, date format and worked operations. Check which date is actually formatted in each demonstration. The English 24-hour example computes tomorrow but formats today.|For 19 April 1969 plus 24 hours require 20 April 1969, then verify the question appears in the final template.
101,103,104,106,108|12|e|Untrusted program as output|Introduces generated program text. The text is a candidate calculation and carries no authority to execute itself.|Extract the start date, operation and year offset as data. Reject any extra action outside that contract.
117,104,106,108,114|20|e|Intended date versus printed result|The requested calendar value is 27 February 1998. The English example discards the formatted string and prints a date-time object. Its claimed month-first rendering is an intended value, not a verified log.|Check that the returned string is 02/27/1998, contains no time and uses the specified order. Never run the generated snippet.
117,49,108,114|20|e|French date order|The French request changes the contract to day first and gives the corresponding 27/02/1998. Several preceding samples still use month first. The actual generated program is absent and printing a date-time object alone does not prove this display.|Parse the requested day-first format explicitly. For the same date require 27/02/1998 in the French fixture and 02/27/1998 in the English one.
""",{'ca es fi pt ru':'0 1 2 3 4 6','de it tr':seq(7),'fr':'0 1 2 7','jp kr':'1 2 3 4 6','zh':'1 2 3 4 5 6'},{
 ('ca',0):'The Catalan prose promises examples, but its template contains only an editorial comment. Exclude the incomplete implementation.',
 ('ca',4):'The Catalan template omits both the worked examples and the field for the actual query. The stated question never reaches the prompt.',
 ('ca',5):'With no query field and no returned program shown, the Catalan transcript cannot establish this output.',
 ('de',0):'Daten here means calendar dates, as the birthday question confirms.',
 ('de',4):'The German L76 corrects the reference by formatting the later variable. Keep that fix.',
 ('es',5):'The Spanish file omits the intermediate program and cannot substantiate a printed value.',
 ('fi',5):'The Finnish file provides an intended result but omits the intermediate program.',
 ('fr',0):'The concert example switches the positions of month and day between L63 and L64. Use unambiguous month names for the input.',
 ('it',4):'The Italian question at L49 also has unmatched trailing string punctuation. Reject the sample as executable code.',
 ('it',5):'The malformed question assignment prevents treating this as a successfully generated local response.',
 ('jp',4):'The Japanese page retains the English question and omits the program body being evaluated.',
 ('kr',3):'The Korean concert demonstration asks for a three-character year while its format directive specifies four.',
 ('kr',4):'The question is translated but the result remains month first. No intermediate program is shown.',
 ('pt',4):'Portuguese L48 binds pergunta. L96 reads question without defining it, so a fresh context fails.',
 ('pt',5):'The inconsistent variable binding prevents the pasted code from establishing the displayed result.',
 ('ru',5):'The English question remains unchanged on the Russian page. Its intermediate program is absent.'})
apply(21,"""
10|13|e|When retrieval is optional|The source contrasts sentiment and entity extraction from a provided passage with queries needing outside facts. Such tasks can often be judged from the supplied text alone.|Compare tagging a name already present with checking that person's current position. Flag which task needs additional evidence.
12|13|e|External evidence for knowledge tasks|The claim concerns mitigating fabricated facts through relevant background. An external document can itself be incomplete or wrong.|Give an answerable question and one absent from the retrieved text. Demand a supported answer for the first and abstention for the second.
14|13|e|Retriever and generator|The description combines search with text generation. Updating indexed evidence does not by itself update the generator's learned weights.|Replace a document revision while holding the generator fixed and identify the changed source passage.
16|13|e|Freshness depends on the source|The query and supporting passages form the context. Access to newer facts depends on available, current evidence being retrieved, read and cited correctly.|Supply conflicting versions and require the answer to cite the applicable version and date, or say when the conflict is unresolved.
18|13|e|Two stores of knowledge|The source separates a trained sequence model from a document index accessed through a retriever. This is one architectural example.|Mark the learned component, the external records and the operation that selects records for a question.
21|29|t|Diagram credit|This caption attributes the architecture illustration to the cited paper. It is a provenance pointer with no standalone reuse permission.|Retain the source record and explain the two components without copying the diagram.
23|15|e|Different retrieval benchmarks|The historic account compares question answering, specificity and factual verification on different tasks. It is not evidence for the accuracy of a local implementation.|Score a question answer and a supported or refuted claim against separate references. Do not report transferred benchmark scores.
25|13|e|Selecting a retrieval use case|The closing inference presents retrieval as a possibility for evidence-heavy questions. Determine whether the corpus covers a concrete information need.|Identify one essential fact absent from the input, name its source and demonstrate what happens when it is unavailable.
27|13|e|Model-independent retrieval|The named chat product illustrates combining a retriever with a generator. A popularity claim cannot establish the current capability of any service.|Trace a claim from a selected passage to an answer independently of the provider name.
31,29,37|13|e|Concise titles from retrieved work|Introduces a notebook for naming machine-learning papers. The teaching objective is to keep a concise title faithful to retrieved content.|Check that the title names the actual task and method and adds no result or application absent from the abstract.
1|13|e|French expansion of RAG|The French note connects a translated method name to the initials of its English expansion in the title.|Expand the acronym and explain which stage finds records and which writes the response.
36,37|13|t|French notebook card|The localized title belongs to a navigation card targeting the same example notebook.|Resolve the notebook identifier in the source inventory without evaluating any cells.
no-equivalent|01|x|RAG course invitation|A localized file adds a sales offer. It supplies no instructional equivalent to the method or references in the English article.|Keep discount claims and registration calls out of the learning flow.
no-equivalent|13|t|French bibliography marker|A local note indicates that translated reference titles follow. The English bibliography needs no such language switch.|Check that the underlying documents remain identified as English.
44|13|t|Translated survey reference|French display text points to the same December 2023 survey, arXiv 2312.10997. No additional research result or French paper is supplied.|Compare the document identifier and date rather than counting another paper.
45|13|t|Translated Meta article reference|French display text names the same September 2020 Meta article, marked as English in the translation.|Match the source URL and date, then count this article once.
no-equivalent|13|e|Question answering with source references|The Chinese file adds a LangChain example about returning sources. The English article instead links to a title-generation notebook. Keep the citation requirement without relying on the external tutorial.|Require each answer to include a document identifier and verify that the cited passage supports the answer.
""",{'ar':'12','de':'0 1 2 3 5 6 7 8','es':'0 1 2 3 6 7 8','fr':'10 0 2 3 5 6 7 8 9 11 12 13 14 15','it':seq(10),'jp kr':'0 2 3 5 6 7 8','pt tr':seq(9),'zh':'0 2 3 5 6 7 8 16'},{
 ('ar',0):'The invitation on the Arabic page is itself in English.',
 ('de',7):'A wording about growth should not be read as measured gains in retrieval accuracy.',
 ('es',4):'Spanish also inserts user interface instructions about opening a new tab. Exclude that text from the benchmark names.',
 ('fr',2):'The French text omits the inline method link. The conceptual pairing remains present.',
 ('fr',5):'The French list states benchmark names without carrying over their inline links.',
 ('jp',3):'The label stays in English and the author suffix is localized.',
 ('kr',1):'The Korean wording narrows the purpose to collecting and summarizing knowledge and leaves the retrieval role implicit. Restore the explicit search stage.',
 ('kr',2):'An expansive claim about adapting to any situation is not warranted. Check freshness and coverage first.',
 ('kr',4):'Retain identifiers for Natural Questions and WebQuestions even where their labels are localized.',
 ('kr',5):'Collecting and summarizing information is one application of knowledge-intensive retrieval, not its full scope.',
 ('tr',3):'The Turkish text intensifies reliability. Retain it as a goal subject to testing.',
 ('zh',0):'The qualifier generally disappears. Entity disambiguation can require extra context even if entity extraction does not.',
 ('zh',2):'The Chinese text also mentions returning a document source. Require an explicit source field and check it.'})
apply(22,"""
10|12|e|ReAct interaction|Introduces ReAct as alternating task decisions with actions. In a teaching trace the useful evidence is the selected action and what the environment returned.|Identify a proposed action, the observed result and the next decision. Reject a fabricated tool result.
12|12|e|Revising an action plan|The system may adjust a plan or recover from an exception when the environment supplies new information.|Return an empty tool response and require an explicit retry rule, a request for clarification or a stop.
14|13|e|Tools as evidence sources|Search can supply missing facts. More reliable answers still depend on the relevance and trustworthiness of what is returned.|Ask for one claim and its supporting line, then remove that line and require the answer to reflect missing evidence.
16|15|e|Hybrid approaches in context|The authors report gains for combining internal processing and external evidence on specific tasks. Interpretability and correctness need different tests.|Check both whether a reviewer can trace an action to evidence and whether the final answer matches a held-out reference.
20|12|e|Human analogy in ReAct|The analogy motivates a cycle of deciding and acting. It is not evidence that human and model reasoning mechanisms are equivalent.|Give an action followed by an unexpected result and ask which next action must change.
22|09|e|Propagation of an unsupported premise|The source contrasts arithmetic or common-sense tasks with fact-dependent questions where a stale premise can corrupt later steps.|Insert one false premise in a two-part question. Require independent confirmation before the second part proceeds.
35|12|e|What counts as observation|The shortened illustration omits context examples. It distinguishes an environment response from a model proposal and uses that response to narrow the next query.|Classify an outgoing search request and its incoming result separately, then justify a narrower query with a returned detail.
38|12|e|Reading a worked trajectory|This sentence introduces a research example. It establishes a demonstration, not a recorded run of the present system.|Identify the task goal and the observable completion condition in the following trace.
42,55,56,60,61,63,65,69|13|e|Disambiguation before answering|A shortened geography example needs a second search to distinguish two possible regions. A numerical range is meaningful only after identifying the intended region and unit.|Withhold the final observation and require clarification of the ambiguous place. Restore it and check that the output preserves the reported unit.
95|09|e|Fabricated facts as an error class|A plausible calculation or explanation can follow an invented fact. Treat this as a risk rather than an inevitable outcome.|Provide a plausible but unsupported name and require the learner to flag the missing citation.
96|12|e|Rigid action formats|A fixed interaction template can discourage adapting the search strategy. Preserve explicit branches for exceptions.|Test a result that matches neither the success criterion nor the expected error. Check that an explicit fallback is reachable.
97|13|e|Uninformative search results|Poor retrieval can send a task off course. Repeating the same search or inventing missing evidence does not resolve the gap.|Provide a result about the wrong entity. Require a revised query or an explicit stop when the evidence budget is exhausted.
99|15|e|Switching strategies|The source compares combined approaches with fixed methods on its own tasks. Agreement among sampled responses cannot repair a shared factual error.|Use the same test questions to compare a fixed procedure with a switch triggered by missing evidence. Record errors and action counts.
112|15|t|ReAct paper pointer|An editorial link back to the paper adds no new quantitative observation or reproducible score.|Keep the source attribution distinct from local evaluation results.
116|12|e|Provider and tool roles|The implementation uses an orchestration library, a language model and separate tools. Teach the roles without requiring a particular hosted model.|Map each step of an offline example to a planner, search result or numerical operation and identify what must be authorized.
118,123,124,125,126|20|t|Legacy notebook setup|This heading introduces dependency installation for a specific notebook. It is not a prerequisite for inspecting the worked trace.|Review the listed dependencies statically and confirm that the teaching task can proceed without installing them.
143,146,147,148|12|e|Search and calculation contracts|The agent configuration pairs information lookup with a mathematical tool. Each needs its own input validation, output checks and permission boundary.|Reject a calculation whose operand has no supported source, even if the numeric expression is well formed.
151,154|06|e|Zero-shot wrapper versus paper|The demonstration calls an agent with a user query and no explicit worked examples. This differs from the paper's illustrated few-shot trajectories.|Count caller-provided examples independently from any instructions supplied by the framework.
157,164,168,171,172|12|e|Audit of a dated tool trace|The reported log separates a historical search observation from arithmetic on the fixed number 29. The numerical result carries no proof of the underlying personal claim.|Check that 29 raised to 0.23 is about 2.16946. Flag the original time-sensitive input as unsuitable for a current assertion.
180,183|09|e|Calculation versus source validity|The final line restates a dated answer. Even precise arithmetic does not verify a present-day relationship or age.|Mark time-sensitive premises as unverified and retain only the explicitly hypothetical numerical calculation.
186|12|e|Attribution and transferable tool choice|The source credits an adapted documentation example and suggests trying other task and tool combinations. Attribution alone does not convey reuse rights.|Use an original neutral fixture and explain which permitted tool would answer each subtask.
10,12|12|e|Interleaving and recovery|The translation merges the ReAct introduction with plan revision and exception handling. A proposed action is distinct from what an external system has actually observed.|Log one lookup request and a failed response, then show how the plan changes before the next action.
no-equivalent|12|x|Unfinished Spanish example|A local editorial promise of a forthcoming example supplies no usable example. The English page already contains a worked trace.|Exclude the promise entirely and require a complete action and observation example.
24|12|e|Plans grounded in new evidence|The Russian paragraph expands on adapting a plan as new information arrives from an external source. A figure reference carries no additional reuse authority.|Provide a source contradicting the initial assumption. Require an updated action plan and a stop criterion.
""",{'ca fi tr':range(1,21),'de':seq(21),'es':'21 2 22','fr it pt':'21 2','jp':'2','kr':[*range(1,13),*range(14,21)],'ru':[*range(1,6),23,*range(6,21)],'zh':[*range(1,5),*range(6,21)]},{
 ('ca',5):'One Spanish phrase occurs in the Catalan explanation. The observation still comes from the external environment.',
 ('ca',7):'The worked retrieval trace stays in English despite the Catalan introduction.',
 ('ca',17):'The action uses a decimal point while parts of the prose use a decimal comma. Normalize the representation once.',
 ('de',3):'The translation says benchmarks where English refers to competing baselines. Keep the evaluation task distinct from the alternative method.',
 ('de',8):'The periods in the localized range indicate thousands. The result is expressed in feet.',
 ('de',18):'The decimal comma in the displayed action requires explicit numeric parsing before checking the power.',
 ('es',1):'The repeated framework term and spelling errors carry no new technical meaning.',
 ('fi',2):'The Finnish account speaks of increased trust in results. Perceived trust and measured reliability are separate.',
 ('fi',7):'The Finnish example retains English thousands separators. Do not interpret the figures as decimal feet.',
 ('fi',15):'The Finnish code selects SerpAPI while the visible configuration names Serper. These names differ from the paired English configuration. Do not assume interchangeability.',
 ('fi',17):'The Finnish heading leads to an English trace. It is not a separate Finnish execution.',
 ('kr',16):'The Korean query is ambiguous about age and the power operation. The displayed action resolves the intended expression.',
 ('ru',6):'The translated note emphasizes omission of examples in the shortened illustration. Do not infer that the original method excludes demonstrations.',
 ('ru',18):'The Russian introduction precedes the same English numerical transcript.',
 ('tr',2):'The translation describes superiority categorically. Preserve the scope of the reported tests.',
 ('tr',7):'The English grouping comma remains in the Turkish range. Keep the underlying numbers in feet.',
 ('tr',17):'The comma in the user question becomes a point in the tool expression. Validate decimal interpretation.',
 ('tr',19):'The Turkish wording also mentions rights. Treat it as attribution only, since it supplies no licensing terms.',
 ('zh',4):'The translated operation and observation remain distinct despite the shift in terminology.',
 ('zh',12):'The localized library name reads literally as long chain. Resolve the original library name from its link.'})
apply(23,"""
5|39|e|Verbal reinforcement|The German introduction attributes the Reflexion framework to Shinn and colleagues. A model uses stored feedback as context for later decisions.|Identify the stored note and show how it could influence the next task without claiming a weight update.
7|39|e|Feedback in the next attempt|The method turns a score or comment into a targeted note for the next attempt. The number alone rarely identifies what to change.|Replace a low score with a specific unmet requirement and a check for the next draft.
11|39|e|Three responsibilities|The figure introduces three distinct functions. The instructional distinction is who acts, who assesses the result and who records the lesson.|Classify three artifacts as a work product, a verdict and a useful reminder.
13|39|e|Actor and observations|The Actor chooses actions from the observed state and any relevant memory. The action and returned observation form part of the recorded attempt.|Point to the requested change and the observable evidence that it happened. Keep the actor's output separate from the assessment.
14|39|e|Evaluation function|The Evaluator assesses the attempt against a task-specific criterion. A score reports an outcome without necessarily explaining the cause.|Apply the same criterion to one complete and one incomplete submission. Name the missing evidence.
15|39|e|Actionable reflection|The reflection combines the result, the recorded attempt and useful prior notes into a correction for later use. Preserve only the evidence needed for the next task.|Check that a retained note names the failure and gives a concrete check for an unseen task, without private details.
17|39|e|Feedback cycle|The sequence adds evaluation, a written correction and retained context to acting on the current task. Revision is meaningful only after rechecking the next attempt.|Trace one task from goal through attempt, assessment, note and retry. Stop when the criterion is met or retries are exhausted.
23|15|e|Benchmark families|The summary covers sequential actions, multi-document questions and coding. Its broad improvement claim is tied to external research.|Assign a separate metric to completion, factual support and executable correctness before comparing methods.
25|15|e|Interpreting a completion count|The reported ALFWorld result is a count of completed tasks under a research protocol. Separate that count from the reward mechanism and from any local test result.|Use the cited 130 out of 134 only as a reading exercise. Identify four incomplete tasks and require the baseline count before estimating an improvement.
29|15|e|Memory versus a corrective note|The comparison includes a plain baseline, a baseline with a recent attempt and a method adding reflection. Preserving history and explaining a failure are different interventions.|Compare no history, recent history and a specific correction on identical tasks with the same retry limit.
33|20|e|Language and benchmark scope|The paper summary spans Python and Rust with several assessment sets. A report about one suite cannot certify another language or project.|Specify the language, problem set, test command and success criterion for each comparison.
40|39|e|Suitability criteria|This introduction leads into when feedback is useful. It is conditional on the ability to observe and correct a failed attempt.|Ask whether the task has an observable outcome and a permitted next attempt before adding an iterative loop.
42|39|e|Learning from prior mistakes|Safe repeatable trials can use the previous failure to choose a different next action. Consequential operations need separate authorization.|Choose one reversible practice task. Compare the revised attempt against the original acceptance criterion.
44|39|e|Feedback without fine-tuning|The proposed correction is carried in context and avoids updating the base model. Extra attempts still consume context and computational resources.|Identify the storage limit and retry budget separately from any model-training budget.
46|39|e|Specific feedback versus a score|A concrete comment can direct a repair that a scalar reward alone leaves unspecified.|Write one correction tied to the failed condition and identify how the next reviewer will verify it.
48|39|e|Inspectable memory|Explicit stored notes can make changes easier to audit. A stored note is evidence of guidance, not proof that it was followed.|Trace a correction to the affected output field and remove outdated or unrelated notes from the next attempt.
50|15|e|Choosing a task measure|This transition groups several applications. Each task needs a success condition tied to its own output.|For an action sequence, a factual answer and a function, identify three distinct observable outcomes.
52|39|e|Sequential objectives|The ALFWorld example concerns dependencies between actions in a multi-step task. The transferable check is whether the required end state was reached.|Require confirmation that a prerequisite action succeeded before accepting the dependent action.
53|13|e|Evidence spanning documents|The HotPotQA example links reasoning to facts in multiple documents. Each link needs support after a correction.|Remove one required passage from a two-document example and require the result to disclose the missing link.
54|20|e|Programming retries|The reported code results are benchmark-specific. A revised implementation needs independent tests beyond the feedback that produced it.|Keep an unseen edge case and require both it and the previous regression tests to pass.
56|39|e|Failure modes of reflection|The lead introduces three limits involving evaluation, retained experience and test design.|Identify whether an incorrect retry stems from a bad verdict, lost context or an unsuitable test.
58|39|e|Self-evaluation can fail|The framework needs a reliable check on its own output. The expectation that future systems might improve does not verify any current verdict.|Use a known wrong sample and a separate reference to detect an evaluator that accepts its own mistake.
59|39|e|Bounded memory|A sliding window can discard earlier feedback. The source suggests external storage for some tasks, but selection and data minimization still matter.|Fill a one-note budget with a reusable correction and test whether it applies on the next task. Expire it once the context changes.
60|20|e|Tests for variable output|A random generator or hardware-dependent computation may have several legitimate results. One exact expected string is an inadequate test in such cases.|Check allowed membership and invariants for a random selection. Use a justified tolerance for a measured numeric output.
59|39|t|Japanese line break in Reflexion|The Japanese header at L59 ends mid-word. Its continuation at L61 completes the method name and the memory constraint. This fragment adds no second technique.|Join the two fragments before interpreting the memory limit. Count the concept once.
""",{'de':seq(24),'jp':[*range(1,22),24,22,23],'kr zh':range(1,24)},{
 ('de',0):'Regelwerk is best read as a policy for choosing actions, not an imported set of project rules.',
 ('de',3):'The German Ausrichtung can suggest alignment. Here trajectory means a sequence of actions and observed results.',
 ('de',4):'Use the recorded attempt as the input despite the same ambiguous Ausrichtung wording.',
 ('de',6):'Two German terms appear for trajectory in the same sequence. The last step is a new attempt.',
 ('jp',22):'L61 begins with the end of the word split at L59. The constraint applies to retained context.',
 ('kr',1):'The spelling alternates between Reflection and Reflexion. Treat these as the same named framework in context.',
 ('kr',2):'The translation obscures who observes whom. The Actor receives observations after an action.',
 ('kr',3):'The first Korean phrase suggests a score produced by the Actor. Its next sentence and the English role description assign scoring to the Evaluator.',
 ('kr',8):'The ordering of the two comparators in the Korean phrasing is ambiguous. Label both baselines explicitly.',
 ('kr',12):'The translated heading is categorical. The cost trade-off depends on the project and available data.',
 ('kr',21):'The Korean wording can make vector embeddings and databases sound like tasks. They are storage or retrieval options.',
 ('kr',22):'The translation can conflate nondeterminism and hardware sensitivity. Each requires a separate test condition.',
 ('zh',3):'The Chinese 人物 means a person or character where the source means task. Select the criterion by task.',
 ('zh',5):'Correct the same 人物 slip and the transposed letters of the method name. The five operations still match the reference.',
 ('zh',12):'失效 can suggest that conventional reinforcement learning failed. Here the issue is whether it is practical under resource constraints.',
 ('zh',22):'Read random generation and device-dependent numerical variation as two distinct sources of variability.'})
def export(check_only=False):
    original={item['digest']:item for item in todo}
    assert set(original)==set(review)=={r['digest'] for r in cross}
    assert len(review)==len(cross)==len(todo)==1986
    assert set(new)<=set(original)
    for digest,row in review.items():
        source=original[digest]
        assert all(row[field]==source[field]for field in ('file','line','reference'))
        assert all(str(value).strip() for value in row.values())
        assert row['decision'] in set(decisions.values())|{'integrated'}
        assert all((W/targets[row['target']][lang]).is_file() for lang in ('en','id'))
        assert not any(str(value).lstrip().startswith(('=','+','-','@')) for value in row.values())
        if row['decision']=='integrated':
            assert new[digest]['target']==row['target']
        elif digest in new:
            assert row['concept']=='ScienceQA comparison' and row['decision']=='irrelevant'
    for filename,content in [('review.csv',list(review.values())),('alignment.csv',cross)]:
        if not check_only:table(base/filename,content)
        assert rows(base/filename)==content,filename
        print(filename,len(content),sha((base/filename).read_bytes()))
    print('decisions',dict(Counter(r['decision'] for r in review.values())))
    print('cross-language groups',len(set(r['classification_id'] for r in cross)))

if __name__=='__main__':
    export('--check' in sys.argv)
