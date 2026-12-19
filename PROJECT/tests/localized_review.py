"""Read canonical source and localization together. Only exact pointers, navigation and reviewed terms are classified here."""
from validate import *
from functools import lru_cache
from urllib.parse import urlsplit
from unicodedata import normalize
C=E/'closure';V=E/'final-review';root=P(sys.argv[1])/'DAIR';stamp=treeID(tree(W))
hashes={r['path']:r['sha256'] for r in rows(E/'source-member-ledger.csv')if r['source']=='DAIR'}
@lru_cache(maxsize=48)
def page(key):
 p=(root/key).resolve()
 assert p.is_relative_to(root.resolve()) and digest(p)==hashes[key]
 lines=p.read_text(encoding='utf-8-sig').split('\n')
 return ['']+[' '.join(s.split()) for s in lines]
labels={
'PA20':'Generació de codi|Generando Código|Generación de código|Geração de Código|コード生成|Eksempel|Explicar codi|Explicar código|Code Erklären|Koodin Selittäminen|コードの説明|Editar código|Edició de codi|Code Bearbeiten|Koodin Muokkaaminen|コードの編集|Depuració de codi|Depuración de Código|Debugging von CodE|Koodin Virheenkorjaus|コードのデバッグ|Generación de consultas MySQL|MySQL-Abfragegenerierung|Funktion Täydentäminen|関数の補完|コメントをコードに変換',
'PA06':'Exemple bàsic|Einfaches Beispiel|Ejemplo Básico|Perusesimerkki|基本の例|Exemplo Básico|Простой пример|基本示例|簡單示例|基本示例|基本範例|文本分类|テキスト分類|分級|Textklassifizierung|Classification des textes|Few-Shot Prompting|Zero-Shot Prompting|One-shot Prompting|Classificació de text|Clasificación de textos|Quelques exemples',
'PA07':'Referencias|Referències|Références|Referências|Riferimenti|Referenzen|Viitteet|Ссылки|Источники|Kaynaklar|参考资料|参考文献|参考|참고 자료|参考文獻|المراجع|Référence|Risorse|Ressourcen|Recursos|Ресурсы|資料|リソース|资源|更多资源|Læs mere|Weitere Ressourcen|Ressources supplémentaires|Weitere Lektüre|Lecturas adicionales|Дополнительные материалы|Further Reading|関連資料|참고문헌',
'PA02':'Introducción|Introducció|Introduction|Bevezetés|背景|概要|Overview|概述|背景知識|Überblick|Visión general|Panoramica|Visão geral|Обзор|Общие сведения|Yleiskatsaus|背景情報|Genel Bakış|Aperçu|소개|개요|Giriş|はじめに|序論|简介|الخلفية|الوصف',
'PA08':'Chain-of-Thought Prompting|Chain of Thought Prompting|Self-Consistency|Zero-shot CoT Prompting|Zero-Shot CoT|Automatic Chain-of-Thought|Tree of Thoughts|Tree of Thoughts (ToT)|Chain-of-Thought (CoT) Prompting|Chain-of-Thought (CoT)|一致性|Razonamiento|推理|推論|思维链提示|自己整合性',
'PA09':'Prompt Injection|Prompt Leaking|Jailbreaking|Prompt Hacking|Prompt injection attacks|Inyección de Prompt|Inyección de prompts|プロンプトインジェクション|プロンプトリーク|提示注入|提示词注入|提示泄露|越狱|Bias|偏见|Hallucinations|Halluzinationen|Alucinaciones|幻觉|Confronto adversário|Limitations|Limitaciones|Limitazioni|Limitações|Einschränkungen|Rajoitukset|制限|限制|Ограничения|Sınırlamalar|한계|制約',
}
canon=lambda t:normalize('NFC',t).strip(' #*：:.').casefold()
words={canon(t):k for k,v in labels.items()for t in v.split('|') if t and t not in ['Eksempel','分級','一致性','Confronto adversário']}
role={canon(t):kind for kind,v in {
 'input':'Prompt|Prompts|Input|Input prompt|Prompt inicial|Prompt final|Instruction|Instrucción|Kehote|İstem|İstek|プロンプト|输入|输入提示|提示词|提示|프롬프트|Промпт|Запрос|Ввод|指示|入力|Prompt de entrada|Entrada|Eingabe|Invito|Syöte|Girdi',
 'output':'Output|Salida|Resposta|Respuesta|Ausgabe|Sortie|Sortida|Résultat|Saída|Risposta|Resultado|Tulos|出力|输出|輸出|输出结果|출력|Ответ|Вывод|Результат|Çıktı|Result|Resultat|결과|Réponse|Vastaus',
 'example':'Example|Beispiel|Ejemplo|Exemple|Exemplo|例|예시|Пример|示例|例子|Esempio|Esimerkki|Örnek'}.items() for t in v.split('|')}
place={canon(t)for t in 'Exemple pròximament!|Beispiel kommt bald!|Kommt bald!|Esimerkki tulossa pian!|Tulossa pian!|このセクションの内容は、鋭意開発進行中です。|例は近日公開予定です！|近日公開予定です！|이 장은 활발하게 개발 중입니다.|해당 페이지는 개발 중에 있습니다.|Скоро будет доступно!|Örnek yakında gelecek!|Yakında gelecek!|Coming soon!|Example coming soon!|Coming soon|Em breve!|Ejemplo próximamente!|Próximamente!|En cours de développement.|곧 제공됩니다.|即将推出！|敬请期待！'.split('|')}
allrows=rows(C/'localized-units.csv')
assert len(allrows)==11757 and sum(r['decision']=='OPEN'for r in allrows)==11613
nav=re.compile(r'<ContentFileNames\s+section="([a-z/-]+)"\s+lang="([a-z-]+)"\s*/>')
cite=re.compile(r'(?:[-*] )?\[([^\[\]]+)\]\((https?://[^ ()]+)\)(?:\s*\(([^()]{1,25})\))?\.?')
for r in allrows:
 state=r['decision'];why=r['reason'];proof='';r['website_sha256']=stamp
 if state=='OPEN' and r['kind']in {'heading','markup','line'}:
  s=page(r['file'])[int(r['line'])]
  assert sha(s.encode())==r['digest']
  peer=page(r['reference'])if r['reference'] in hashes else []
  n=nav.fullmatch(s);m=cite.fullmatch(s);key=canon(s)
  if n and n[2]==r['locale']and any('section="'+n[1]+'"' in t and '<ContentFileNames 'in t for t in peer):
   state='NAV_ONLY';why='Localized file list component with same section as English. No authored lesson body.';proof=n[1]
  elif r['topic']=='papers' and r['kind']=='heading' and len(s)<=45:
   state='BIBLIOGRAPHY_HEADING';why='Index heading for research papers, overview, approaches, applications or collections. No paper claim.'
  elif m and m[2].startswith(('https://arxiv.org/abs/','https://arxiv.org/pdf/','https://aclanthology.org/','https://openreview.net/')) and (not m[3] or re.fullmatch(r'[^0-9]*(?:19|20)\d\d[^0-9]*',m[3])):
   other=next(((i,t)for i,t in enumerate(peer)if ('['+m[1]+']('+m[2]+')')in t and (not m[3] or re.search(r'(?:19|20)\d\d',m[3])[0]in t)),None)
   if other:
    state='SAME_CITATION';proof=str(other[0])+' / '+sha(other[1].encode());why='Same paper title and URL in the English file. Year matches when present. Citation identity only. Date formatting and underlying research not certified.'
  elif r['kind']=='heading'and key in words:
   target=words[key];state='LABEL_ONLY';proof=target;why='Short localized subject label reviewed against the module. Content after heading assessed separately.'
  elif r['kind']=='line'and key in role:
   state='EXAMPLE_MARKER';why='An isolated '+role[key]+' label. The associated example or answer stays independently reviewable.'
  elif r['kind']=='line' and key in place:
   state='UNFINISHED_SOURCE';why='Upstream availability notice has no usable example. Excluded from course content and counts.'
 r.update(current=state,review=why,proof=proof,reviewer='Codex internal')
table(V/'localized.csv',allrows);table(V/'localized-open.csv',[r for r in allrows if r['current']=='OPEN'])
counts=collections.Counter(r['current'] for r in allrows);assert sum(counts.values())==11757 and 0<counts['OPEN']<11613
dump(V/'locale.json',dict(website_sha256=stamp,utc=now,before=11613,after=counts['OPEN'],resolved=11613-counts['OPEN'],counts=counts,scope='Narrow semantic and reference decisions only. No automatic acceptance of translations, code, examples, model claims or referenced studies.'))
print(counts)
