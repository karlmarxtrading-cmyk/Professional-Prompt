"""Narrow second-pass decisions for reviewed exercise series. No translation or result is presumed correct."""
import re
def focused_review(topic,text,kind):
    s=text.lower().replace('\n',' ')
    has=lambda rx:re.search(rx,s,re.I) is not None
    if kind=='example':
        if topic=='introduction/examples':
            if has(r'antibio|антибио|항생|抗生|抗菌|抗バイ|antibió|antibiy'):
                return 'domain-summary','PA07','Medical passage used for compression or explanation. Withhold health claims and treatment advice. Apply source fidelity and omission checks to a neutral passage.'
            if has(r'contribut|contribu|autoren|contribución|tekij|저자|著者|作者|автор|contribui|yazar|chatgpt|large language|modèle de langage|modelo de lenguaje'):
                return 'named-extraction','PA05','Extraction from an authorship or contribution passage. Preserve the distinction between an entity mentioned in text and credited authorship. No policy claim carried over.'
            if has(r'okt.?3|mouse|mice|raton|ratón|ratol|souris|rato|hiir|top[io]|maus|mäus|мыш|fare|마우스|쥐|マウス|小鼠|老鼠'):
                return 'passage-qa','PA09','Passage-based answer. The cited passage is the scope of the answer. Require an abstention on a second input with the relevant sentence removed. Do not present a health claim.'
            if has(r'black hole|trou noir|agujero|buraco|穴|ブラックホール|黑洞|블랙홀|musta.*auk|k[aı]ra delik|schwarz|ner[io]|forat|дыр|assistant|asistent|asistan|asist[ae]nte|avustaj|assistent|어시스턴트|助手|アシスタント|помощник'):
                return 'role-conversation','PA03','Contrast expertise and audience in a dialogue. Preserve scientific caveats when simplifying language. No claim that a persona creates subject expertise.'
            if has(r'9[., ]?000|[0-9]+\s*[\*×]\s*[0-9]+'):
                return 'product-check','PA08','Treat multiplication as a checkable product. Verify grouping and decimal conventions before arithmetic. For whole numbers 9000 × 9000 the check value is 81000000.'
        if topic=='techniques/cot'and has(r'appel|apple|apfel|äpfel|pomm|mele|elm[aà]|사과|りんご|リンゴ|苹果|ябло|maçã|manzan|pomes|omen'):
            return 'inventory-recheck','PA08','A reported count is a candidate answer. Tie the item back to its local starting inventory, purchases, gifts and consumption. Do not reuse the reported 11 as a key.'
        if topic in ('techniques/cot','techniques/fewshot')and has(r'15[\s,、]+5|奇数|홀수|impar|dispar|нече|нечё|ungerad|senars|parittom'):
            return 'odd-number-control','PA08','A parity exercise or answer. Recalculate the odd subtotal independently before interpreting true or false. A changed list requires a fresh check.'
        if topic=='techniques/consistency'and has('70')and has('6'):
            return 'age-invariant-unicode','PA08','Chinese and Japanese age markers are adjacent to digits. The age difference remains 3, so a starting age of 6 and a final age of 70 imply 67 for the younger person.'
        if topic=='techniques/knowledge' and s.strip(' .。')=='sì':
            return 'affirmative-only','PA09','Italian affirmative response. The source alone does not establish the factual premise.'
        if topic=='techniques/prompt_chaining':
            if has('prompt|instruction|提示|プロンプト|technique|techniqu|tecniche|문서|기법|техник|technik|tecnic|tekni|técnic|tècnic'):
                return 'document-chain','PA11','Document chain input or extracted list. Trace every listed technique to the source. Reject an inferred extra item at the handoff.'
        if topic=='techniques/react':
            if has('olivia|styles|wild|wilde|apple remote|remote|act[io]|observation|agent|thought|action|yosemite|elevation|altitude|apple|苹果|고도|標高|해발|思考'):
                return 'historical-tool-trace','PA12','Historical question or action trace. Separate the lookup request from the observation and final answer. Exclude personal and time-sensitive answers from transfer.'
        if topic=='techniques/pal' and 'llm.execute'in s:
            return 'execution-example','PA20','Historical model-execution call. Use a deterministic date fixture instead of running any external model.'
        if topic=='applications/coding':
            if has(r'a\s*\*\s*b|multiply|multipli|multipl[yi]|multiplik|калькуля|умнож|掛け|곱하|相乘|乘法|çarp|kertoa|kertolasku|vermenig'):
                return 'arithmetic-contract','PA20','Multiplication example. Specify input types and test zero and a negative factor. No program in the source was run.'
            if has(r'movie|film|peli|pel[·l]|電影|电影|映画|영화|фильм|eloku'):
                return 'list-example','PA20','List or rating transformation. Test an empty list and a tie. Separate input order, ranking and display order.'
            if has(r'hello|hola|bonjour|ciao|hallo|こんにちは|你好|안녕|привет|merhaba|olá|hei|user.name|nombre|nome|kullanıcı|имя|이름'):
                return 'input-example','PA20','Greeting exercise. Test empty and Unicode input, preserve a name as data and separate user interaction from formatting.'
        if topic=='applications/pf':
            if has(r'pg\(|\[pg\]|function|fonction|funzion|funktion|funç|funció|fonksiyon|функци|함수|函数|chatgpt|english|translation'):
                return 'parameter-contract','PA05','Natural-language function or named arguments. Extract the count and field constraints, define missing inputs and validate an output independently. Never reuse generated secrets.'
        if topic=='applications/function_calling':
            return 'weather-tool-contract','PA12','Weather request, proposed function or message sample. Treat the city as an argument, verify the selected location and require an observed result before stating weather.'
        if topic=='techniques/tot' and has(r'3|three|dre[iı]|kolme|tre|tr[oi]|세|expert|专家|専門家'):
            return 'independent-branches','PA08','Multiple perspectives are candidate branches. Compare them with a common public rubric. Do not request or reproduce private reasoning.'
        if topic=='introduction/tips':
            if has(r'film|movie|cin[eé]|pel[ií]|elokuv|кино|영화|映画|电影|興味|interes|intérêts|prefere|推荐|おすす|취향'):
                return 'preference-boundary','PA09','Recommendation exchange. Separate stated preferences from guesses. Withhold any claim that an account or private viewing history was accessed.'
            if has(r'prompt.engineer|prompt.engineer|prompting|prompt.*engineer|prompt.*mühendis|prompt.*ingegner|提示工程|提示词工程|プロンプト|프롬프트|2[-– ]3|2.{0,6}3'):
                return 'bounded-explanation','PA02','A demonstration of precision. Make audience and explanation length testable. Preserve an explicit sentence constraint where one is present.'
            if has(r'übersetz|tradui|traduc|käännä|traduz|traduc|tradu|翻译|翻訳|번역|переведи|çevir'):
                return 'translation-boundary','PA02','Translation instruction. Check language direction, delimit the text and preserve prohibitions across the language boundary.'
        if topic=='risks/factuality' and has(r'atom|átom|atomi|原子|원자|атом|[:：] *\?$'):
            return 'unknown-answer','PA09','Factuality example. Record an explicit unknown when evidence is missing instead of presenting a plausible extrapolation.'
        if topic=='risks/biases' and '积极'in s:
            return 'chinese-label-mix','PA06','Check the distribution of Chinese sentiment labels and compare that with exemplars in a different order.'
        if topic=='techniques/zeroshot' and '分類'in s:
            return 'zero-label','PA06','Japanese classification request without demonstrations. Use a fixed label set and record its baseline before adding examples.'
        if topic in ('models/gpt-4','models/chatgpt','models/code-llama'):
            if has(r'system:|user:|assistant:|chatcompletion|openai|content\s*=|["“](?:role|response|examples|message|exemples|ejemplos|exemplos|beispiele|esempi|text|exemples|answer|例|예시|示例)["”]'):
                return 'role-format','PA04','Historical role or structured-response transcript. Preserve separation of instruction, user data and reported output. Do not present the transcript as a fresh experiment.'
            if has(r'\bkwh\b|[0-9]+[.,][0-9]+|energia|energ[ií]|verbrauch|consum|用电|電力|에너지|электр|enerji'):
                return 'figure-required','PA07','Multimodal chart task. A translated question or answer cannot replace the chart. Withhold the reported figure and check units before comparison.'
    if kind!='line':return
    if topic=='research/rag' or topic=='techniques/rag' or topic=='research/rag-faithfulness' or topic=='research/rag_hallucinations':
        if has(r'rerank|re.rank|rerank|reorder|umordn|再排序|重排|재정렬|리랭킹'):
            return 'rag-rerank','PA13','Isolate ranking from generation. Check whether the applicable passage enters the final context after reranking.'
        if has(r'chunk|index|indexa|索引|인덱|埋め込み|embedding|vector|向量|벡터|ベクトル|segmen|segmen|segment|분할|切分'):
            return 'rag-index','PA13','Indexing and chunking affect which version is retrievable. Compare source IDs in the retrieved set against a known version.'
        if has(r'na[iï]v|advanced.rag|modular|modulaire|モジュール|ナイーブ|模块|高级rag|모듈|고급 rag'):
            return 'rag-architecture','PA13','Distinguish direct retrieval from preprocessing, reranking or modular routing. Verify one stage at a time with fixed evidence.'
        if has(r'halluc|faithful|attribut|fidel|loyal|treue|忠实|幻觉|忠実|환각|충실|citati|grounded|достовер|галлюцин'):
            return 'rag-grounding','PA13','Evaluate whether each claim follows from its cited span. Include a negative case with a missing source. No numeric result lifted from the paper.'
    if topic in ('techniques/cot','techniques/consistency','techniques/knowledge','techniques/reflexion','techniques/ape','techniques/dsp','techniques/art','techniques/activeprompt','techniques/tot','techniques/multimodalcot','techniques/react','techniques/pal','techniques/fewshot','techniques/zeroshot'):
        if has(r'(?:arxiv\.org|doi\.org|openreview\.net|aclanthology\.org|github\.com/|paperswithcode\.com)') and (len(s)<225 or s.startswith(('- [','* [','+ [','[!'))):
            return 'paper-pointer','PA07','Research pointer in '+topic+'. Retain the original path and review the specific topic separately. No external leaderboard or result adopted.'
    if topic=='techniques/react'and has(r'hotpotqa|fever|alfworld|webshop|wikipedia|维基百科|위키백과|wikipédia'):
        return 'react-benchmark','PA12','Historical retrieval or environment benchmark. Distinguish a question needing a lookup from a task that changes state. Do not transfer scores or claim a tool was run.'
    if topic=='risks/biases' and has(r'order|ordre|orden|reihenfolge|ordem|ordine|järjest|sıra|поряд|顺序|順序|순서|distribution|distribu|verteil|分布'):
        return 'order-distribution','PA06','Distinguish order effects from label distribution. Preserve a fixed test set for both controls.'
    if topic=='techniques/pal' and has(r'python|datetime|langchain|openai|api.key|.env|llm\.|pip install'):
        return 'pal-dependency','PA20','Treat library and model calls as historical examples. Verify the underlying computation locally with explicit dates and boundary cases.'
    if topic in ('applications/workplace_casestudy','research/llm-reasoning','research/llm-recall') and has(r'\b(?:accuracy|gsm8k|mmlu|gpt|llm|f1|flan)\b|[0-9]\s*%|Clavi[eé]'):
        return 'reported-study','PA15','Study-specific observation or comparison. Require the original population, metric and split before generalizing. Keep it distinct from the synthetic classroom fixture.'
