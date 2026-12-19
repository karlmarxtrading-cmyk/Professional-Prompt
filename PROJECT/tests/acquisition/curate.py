from pathlib import Path as P
import json,re,collections,random,hashlib
L=P('localmedia');load=lambda f:json.loads((L/(f+'.json')).read_text(encoding='utf8'))
save=lambda f,d:(L/(f+'.json')).write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf8')
items=load('safe')
ban=re.compile(r'[<>\{\}/\\;@*#=\[\]\(\)]+|[!?]{2}|\b(logo|nude|disco|ceo|former|spacesuit|male|female|schoolgirl|boys|wyeth|warhol|rutkowski|artstation|nikon|pinterest|brutal|soldier|t rex|kitten|zombie|kitty|cannabis|anime|tesla|lovecraft|race|male|name|rocket|bernie|bat|surrealist|soviet|trump|poison|acid|computer game|video game|wives|pregnant|model|doc|riding|boy|sweater|beautiful girl|tiktok|machine gun|ai|magazine|buddha|gorilla|nintendo|cracking|caricature|toddler|waifu|samsung|concept art|octane|rendered in|corona|jesus|knight|grotesque|sci fi|8 5|style|in the style|copyright|puppy|dj|pink floyd|spiderman|waving|drinking|truck|in love|santa|crown|kids|wearing|designed|inspired|spray|tattoo|render engine|designer|unreal|kill|ninja|madonna|cinestill|superhero|class photo|terror|strange|weird|crazy|ugly|unusual|gaudi|art deco|aged|dark fantasy|shoes|drone|cracks|gods|trademark|stream|iphone|astronaut|doctor|artist|interview|selfie|old master|photojournalism|emmy|homer|film still|boy|angry|lovers|robotic cat|doll|holding|thomas|james|famous|pilot|mario|muppets?|cartoon network|hazard)\b',re.I)
used=set(x['prompt'].strip().lower() for x in load('selected')[:90]);features=collections.Counter()
chosen=[]
for g in range(20):
 batch=[m for m in items if m['group']==g and m['width']>=480 and m['height']>=480 and not ban.search(m['prompt']) and 26<=len(m['prompt'])<87 and '  ' not in m['prompt']]
 def score(m):
  t=m['prompt'].lower()
  return (features[m['tag']]*12+max(len(t)-62,0)*.09+abs(len(t)-54)*.022+len(re.findall(r'\d',t))*.1+m['image_nsfw']*7-1.65*bool(re.search('light|angle|top view|background|symmetr|perspective|high contrast|macro|dusk|sunset|vibrant|close.up|soft|miniature|depth of field',t))-.8*bool(re.search('green|red |ivory|blue|pink|white|yellow|black|night|orange|golden|purple',t)))
 batch=[m for m in batch if m['prompt'].strip().lower() not in used]
 for j in range(11):
  if not batch:break
  m=min(batch,key=score);features[m['tag']]+=1
  chosen.append(dict(m,key='S%03d'%(g*11+j+1)))
  t=set(m['prompt'].lower().replace(',','').split())
  batch=[x for x in batch if x['tag']!=m['tag'] or len(set(x['prompt'].lower().replace(',','').split())&t)<len(t)*.6]
save('prospects',chosen)
print(len(chosen))
