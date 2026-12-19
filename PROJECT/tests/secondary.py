"""Rank archived outputs and same-setting pairs for unfilled ID briefs. Local table only. Never infer generation."""
from validate import *
import ast
L=P('localmedia');sys.path.insert(0,str(L/'deps'))
import duckdb
u=P('round');u.mkdir(exist_ok=True)
assert digest(L/'metadata.parquet')=='eecd341187bc91c07f5994ad0660d40228ea025616fd57a509bef8323677c68f'
db=duckdb.connect()
db.execute("set threads=3;set memory_limit='960MB';set temp_directory='localmedia/tmp';create view dd as select * from 'localmedia/metadata.parquet'")
rules=r"""
4 (white (background|backdrop)|on white).{0,30}(product|packshot|isolated|catalog|photo)|(?:sneaker|apple|vase|shoe|boot|watch|bag|chair|sofa|desk|couch|headphone|cup|mug|lamp|pen|bicycle|bottle|camera)s?.{0,48}(?:on white|white backdrop|white background)
6 unboxing |open (shoebox|box|gift box|package|present)
9 (christmas|halloween|holiday|winter|summer).{0,42}(advert|promo|commercial|marketing|sale|campaign|poster)
12 (stationery|stationary|letterhead|notepad|embossed).{0,38}(logo|mockup)|logo.{0,44}(stationery|letterhead|stationary|notepad|embossed)
17 profile (image|icon|pic|picture)|social media avatar
34 (diagram of the solar system|solar system diagram|planets of the solar system)
37 coloring (book )?(page|sheet)
45 office (interior|space|room|design|desk|window)|sunlight.{0,60}office|office.{0,50}(sunlight|sunny|skylight|large windows|daylight)
56 garden.{0,60}(lantern|lights|illuminat|at night)|lanterns.{0,35}garden
59 cutaway.{0,45}(building|house|cabin|castle)|(?:cabin|house|building|castle).{0,35}(section view|cutaway|cross section)
62 model sheet|character turnaround|turnaround sheet|turnaround of|side view.*front view
64 expression sheet|different (facial )?(emotions|expressions)|emotion sheet
65 different (outfits|costumes)|costume variations
66 different poses|multiple poses|various poses|pose sheet|action poses
72 storybook|story book illustration
81 (studio (photo|portrait)|studio lighting|studio shot).{0,35}(person|woman|man|portrait|gentleman|old\b|wearing)|(?:an? (mature |elderly |old )?(man|woman|adult|person)|beard).{0,36}studio
82 (?:farmer|barber|craftsman|carpenter|cobbler|chef|baker|fisherman|gardener).{0,30}(sitting|standing|working|at work|portrait| in (a|the) )
83 low.key (lighting|portrait|photo)|portrait.{0,50}(low.key|dramatic shadows|half lit|dark shadows|chiaroscuro)
84 high.key (lighting|portrait|photo)|portrait.{0,55}(high.key|white background|bright light)
85 portrait.{0,20}(in profile|side profile|side view)|profile (of a man|portrait|of an old man)
88 (fashion|editorial).{0,42}(model|man|woman).{0,45}(wearing|hat|jacket|coat|suit|dress)
89 (man|woman|person) (wearing|in) (a |an )?.{0,15}(costume|spacesuit|clown|astronaut suit)
94 (mixing|kneading|rolling|pouring|slicing|chopping|cutting|frying).{0,15}(dough|vegetables|onions|tomato|carrots|flour|eggs|garlic|batter)
95 (bakery|pastry shop|boulangerie).{0,26}(store|street|window|front|display|outside)|window.{0,21}(baker|pastry)
102 lookbook|look book|fashion collection
106 colorway|colourway
108 streetwear.{0,45}(man|model|jacket|fashion|photo|editorial|hood)
110 (sewing pattern|garment construction|pattern cutting|fashion flats)
114 (poster for a|music festival poster|concert poster)
122 telephoto (compression|lens|photograph)
124 all in focus|everything in focus|deep focus
126 (rim light|rimlight|edge lighting).{0,26}(dark|black|white|red|orange|blue)|black background.{0,36}(rim light|rimlight)
146 (dashboard (interface|design|ui|chart)|data (dashboard|visualization)|analytics dashboard)
172 (clear|transparent) glass (bowl|cup|vase|ball|bottle|sphere|object|sculpture)|water in a clear glass
173 (matte (pottery|ceramic|vase|white ceramic)|unglazed|terracotta (pot|vase)|clay pot)
174 (linen (fabric|weave|texture|tablecloth)|woven linen|linen cloth)
175 (glowing paper lantern|paper lantern.{0,20}(glow|light)|translucent paper)
179 (enamel (mug|bowl|tea|coffee|pot|gloss|paint|cup|badge|sign)|enameled|glossy (paint|enamel))
184 extreme close.{0,8} (of )?(an?|the) (eye|flower|feather|cat|pencil|leaf|drop|bubble|raindrop|gear|bee)
185 over.{0,5}the.{0,4}shoulder
186 (first person (photo|view)|pov (of |shot )|point of view (of |from ))
"""
rx={int(s.split(' ')[0]):re.compile(r'\b(?:'+s.split(' ',1)[1]+')',re.I)for s in rules.strip().splitlines()}
base=(R/'tests/select_catalog.py').read_text(encoding='utf8')
stop=ast.literal_eval(next(x[5:]for x in base.splitlines()if x.startswith("stop=")))
relax='brand|man|woman|people|human|women|young|king|character|artist|face|eyes|lady|guy|person|portrait|hands?|dressed|characters?|instagram|fashion|model|hero|logos?|halloween|poster for|skin|arms?|rings|film still|male|crowd|after|surrounded by|detailed face|queen|wizard|prince|princess|skeleton|warrior|beautiful female'.split('|')
for s in relax:stop=stop.replace('|'+s+'|','||')
while '||' in stop:stop=stop.replace('||','|')
stop+=r'|\b(naked|seductive|bathing|babe|tight|womanly|underwear|chest|modeling|breasts?|maid|school|beauty queen|waifu|curvy|topless|petite|posing nude|nsfw|violence|butt|sensual|saint|religious|old girl|girl|minor|virgin|young|son|youth|cosplay|superman|starwars|plumber|mickey|wolverine|dragonball|minions|selfie|bust|actress|actor|spiderman|pikachu|joker|hulk|spongebob|alien|sonic|firearm|barbie|mecha|frozen|tesla|porsche|ferrari|lamborghini|gundam|ford|eminem|hitler|shrek|naruto|darth|doraemon|body|bdsm|lovecraft|soldier|star trek|celebrity|nipples|asian|jewish|muslim|religious|naked|baddie|undressed|latex|swimwear|swimsuit|translucent dress|panties|bare|cleavage|anime girl|idol|pistol|character from|trump|rpg|crime|zombie|mecha|battle|cosplayer|punch|terror|explosive|stock photo of a woman)\b'
q="""select image_name,prompt,part_id,seed,step,cfg,sampler,width,height,epoch(timestamp)::bigint AS unix_s,image_nsfw,prompt_nsfw,hash(user_name) author_id from dd
where image_nsfw<0.145 and prompt_nsfw<0.028 and length(prompt) between 8 and 186 and width>=384 and height>=384 and timestamp is not null and user_name is not null and regexp_matches(lower(prompt),?) and not regexp_matches(lower(prompt),?)"""
cursor=db.execute(q,[r'\b(?:'+'|'.join(x.split(' ',1)[1]for x in rules.strip().splitlines())+')',stop]);cols=[i[0]for i in cursor.description]
data=collections.defaultdict(list);cohorts=collections.defaultdict(list)
for values in cursor.fetchall():
 x=dict(zip(cols,values));s=x['prompt']
 if not s.isascii()or re.search(stop,s,re.I):continue
 key=tuple(x[n]for n in ('author_id','seed','width','height','cfg','step','sampler'));x.pop('author_id')
 cohorts[key].append(x)
 for n,r in rx.items():
  if r.search(s):data[n].append(x)
prior={x['file'].split(' / ')[-1] for c in get(D/'curated.json').values()for x in c['assets']}|{x['file'].split(' / ')[-1]for x in get(D/'commission.json').values()}
def score(i,x):
 s=x['prompt'].lower()
 portrait=bool(re.search(r'\b(man|woman|portrait|female|model|figure|person)\b',s))
 return (x['image_name']in prior, portrait!=(i in [27,*range(81,90),102,108]),abs(len(s)-58)+x['image_nsfw']*80)
dump(u/'secondary.json',{n:sorted(v,key=lambda x:score(n,x))for n,v in data.items()})
print('Targeted',len(data),sum(map(len,data.values())))
