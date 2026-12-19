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
4 (isolated|cut.?out|plain white|pure white|white backdrop|white background)
5 (set of|different|row of|line.?up|collection of|three|variet|assort).{0,30}(vases?|shoe|watch|glasses|fruits?|bottles?|cans?|cars?|chairs?|mugs?|cups?|beverage|products?|camera|tools)
6 open(ed)? (shoe )?(box|gift|package|present|carton|case)|unbox|box .{0,12}open|in a (gift |cardboard )?box
7 miniature |tiny .{0,40}(spoon|coin|finger|pencil|watch|apple|cup|palm|mug|desk|hand|table)|for scale|doll.house|life.?size
8 (milk|juice|tea|coffee|soda|chocolate|cookie|jam|cereal|candy|food|chips).{0,23}(bottle|pack|can |box|bag |tin |carton|wrapper|label|jar)|packaging design
9 (christmas|halloween|holiday|summer|winter|spring).{0,27}(adver|sale|banner|gift|card|special|poster|marketing|product|display|window)|(?:advert|product|banner|poster|display).{0,25}(christmas|holiday|summer|winter)
10 (multiple|several|different|colored|coloured|colorful|colourful|rainbow).{0,23}(glasses|shirts|shoes|sneakers|chairs|bottles|mugs|cars|bags|hats|cans|cups|pots|vases|robots|toys|candles)|in different colou?rs
11 mood.?board
12 stationery|stationary design|letterhead|logo .{0,27}(paper|note|book|card|mockup)|logo mockup
13 colour palette|color palette|brand identity|brand design|color scheme|corporate identity
14 storefront|shop.?front|store.+sign
15 packaging|boxes design
16 seamless pattern|repeating pattern
17 avatar|social media|profile picture|mascot logo|app icon
18 advertising photo|product shot|commercial photo|product photography
19 business card
20 brand presentation|cover design|presentation slide|brand book
21 newspaper|editorial illustration|news article|political cartoon|new yorker cover|magazine illustration
22 magazine cover
23 book cover
24 illustration|sketch
25 conceptual illustration|conceptual art
26 book illustration|magazine
27 editorial portrait|editorial photo
28 timeline|time line
29 newsletter|banner
30 typography|title page
31 fraction|pie chart
32 geometrical diagram|mathematical diagram|compass and ruler|geometry diagram|geometric construction|euclidean
33 diagram .{0,18}cell|cell .{0,20}diagram|animal cell|plant cell
34 solar system|planets in a row
35 historical timeline|evolution of|different ages
36 flash.?card|alphabet poster|alphabet book|letter . for |letter . with |learning .{0,18}alphabet
37 colou?ring (book|page|sheet)|activity book|maze for
38 physics diagram|force diagram|vector diagram|educational diagram
39 flow.?chart|algorithm diagram
40 mind.?map|concept map
41 living room
45 (office|workspace|home studio|co.?working).{0,48}(sun|window|daylight|natural light|bright)|(?:sun|window|daylight|natural light|bright).{0,42}(office|workspace|studio)
47 bedroom interior
50 wheelchair|accessible .{0,20}(design|architecture|interior)|ramp in
56 lantern.{0,33}(path|garden|yard)|(?:garden|patio|backyard|yard|walkway).{0,50}(lantern|light|glow|led)|illuminated .{0,10}(garden|yard)
59 cross.?section|architectural section|section drawing|cutaway|cut.away
61 (mascot|cartoon|robot|character).{0,24}(front view|front facing|facing forward|character design|full body)|front view .{0,20}(cartoon|robot|character)
62 character sheet|character turnaround|model sheet|profile view|side view .{0,15}(robot|character)
63 3/4 view|three.quarter|3/4 portrait|3 / 4 view
64 expression sheet|different (facial |face )?(expressions|emotions)|emotion sheet
65 different (costumes|clothes|outfits)|costume sheet|multiple outfits
66 pose sheet|different poses|various poses|multiple poses
67 character with|cat holding
68 group portrait
69 (minimal|simple|stylized|low poly).{0,12}(character|animal)
72 storybook|story book|picture book|storybook illustration
78 cel.?shad|cell.?shad
80 comic strip|comic panels|panel comic|four.panel|storyboard
81 studio portrait|portrait .{0,18}studio lighting|fictional portrait
82 environmental portrait|portrait.{0,26}(in a|workshop|forest|library|street|workplace|field|market|kitchen)
83 low.key|dramatic portrait|portrait.{0,15}(chiaroscuro|dark background|dramatic light)
84 high.key|portrait.{0,22}(bright|white background)
85 (profile|side view).{0,32}(light|portrait)|portrait.{0,27}profile
86 head.?shot|head and shoulders
87 silhouette of a (woman|man|person|lady|dancer|figure)|portrait.{0,16}silhouette
88 fashion (photo|editorial|portrait|pose)|editorial fashion
89 portrait.{0,28}(costume|dress|dressed|garb|outfit|uniform|suit)|costume portrait
91 food photograph|culinary|gourmet|on a (white )?plate
94 (chopping|slicing|kneading|whisking|stirring|pouring|mixing|rolling|preparing).{0,25}(fruit|tomato|onion|garlic|dough|flour|milk|butter|vegetabl|chocolate|cake|sugar|honey|sauce|coffee|cream)|making (pizza|bread|pasta)
95 bakery|pastry shop|patisserie
96 restaurant table|set table|table set |table at a restaurant|dining table|table for two
98 food label|jar .{0,16}label|label .{0,20}(honey|jam|coffee|juice|tea|sauce)
102 lookbook|look book|fashion collection|fashion design
106 colorway|colourway|outfit in|fashion palette|matching outfit|matching colou?r
107 catalog|catalogue|product grid|grid of
108 streetwear|street wear|street fashion
110 sewing pattern|clothing pattern|technical (fashion|drawing)|garment design
111 instagram|square poster
112 story ad|social media ad|vertical poster|drink ad|advertisement|advertising photo
113 thumbnail|typography design|bold text
114 event poster|concert poster|festival poster|flyer for|invitation card
115 inspirational quote|quote poster|text saying|text that says|typographic poster
116 profile banner|header image|wide banner|personal branding
117 community poster|recycling poster|environmental poster|awareness campaign|save the .{0,16}poster|climate change poster
118 recruitment|hiring poster
119 mobile application|app design|app launch|mobile app
120 product rendering|product advertisement|product ad|product poster|product card|advertisement for
122 telephoto|200.?mm|300.?mm|400.?mm|compressed perspective
124 deep focus|everything in focus|sharp focus throughout|focus stacking
126 rim light|edge lighting
130 overhead (shot|view|photo)|top.down|flat lay|from directly above|from straight above
144 fictional map|map of a fictional|illustrated map|annotated map
146 dashboard|data visualization
148 timeline
149 hierarchy|tree diagram|organization chart
150 neural network|network diagram|network of (nodes|dots|lines)|connected nodes|internet network
151 proposal cover|business proposal|corporate brochure|business brochure
152 annual report|financial report|report cover|business report|business illustration
153 business process|business workflow|workflow diagram|business meeting
154 training poster|safety poster|training manual|employee training|instructional poster
155 customer journey|customer service
156 brochure design|product brochure|flyer design
157 hiring|recruitment
158 conference|exhibition booth|trade show
159 memo |announcement
160 service blueprint|service design
171 brushed (metal|aluminum|steel|aluminium|stainless)|brushed chrome
172 clear glass|transparent glass|glass (vase|teapot|ball|sphere|cup|bottle|sculpture)
173 matte (porcelain|ceramic)|ceramic (jug|cup|vase|mug|bowl|pot)|clay (pot|vase|bowl)|unglazed
174 woven (linen|fabric|cloth)|linen (table|cloth|fabric|texture|napkin)|linen textile|linen weav|linen shirt
175 rice paper|translucent paper|paper lantern|tracing paper|vellum
176 rough (stone|rock|granite|concrete)|stone texture|granite texture|rock texture|cracked stone|stone wall|lava rock
179 (glossy|polished|shiny|painted).{0,12}enamel|enamel (mug|pin|paint|cup|teapot|coating|badge)|enameled
184 extreme close.?up|macro .{0,13}(iris|eye|pupil)
185 over.the.shoulder|looking over .{0,10}shoulder|over .{0,12}shoulder
186 first.person (view|perspective|photo)|point of view|pov of|pov from
"""
rx={int(s.split(' ')[0]):re.compile(r'\b(?:'+s.split(' ',1)[1]+')',re.I)for s in rules.strip().splitlines()}
base=(R/'tests/select_catalog.py').read_text(encoding='utf8')
stop=ast.literal_eval(next(x[5:]for x in base.splitlines()if x.startswith("stop=")))
relax='brand|man|woman|people|human|women|young|king|character|artist|face|eyes|lady|guy|person|portrait|hands?|dressed|characters?|instagram|fashion|model|hero|logos?|halloween|poster for|skin|arms?|rings|film still|male|crowd|after|surrounded by|detailed face|queen|wizard|prince|princess|skeleton|warrior|beautiful female'.split('|')
for s in relax:stop=stop.replace('|'+s+'|','||')
while '||' in stop:stop=stop.replace('||','|')
stop+=r'|\b(naked|seductive|bathing|babe|tight|womanly|underwear|chest|modeling|breasts?|maid|school|beauty queen|waifu|curvy|topless|petite|posing nude|nsfw|violence|butt|sensual|saint|religious|old girl|girl|minor|virgin|young|son|youth|cosplay|superman|starwars|plumber|mickey|wolverine|dragonball|minions|selfie|bust|actress|actor|spiderman|pikachu|joker|hulk|spongebob|alien|sonic|firearm|barbie|mecha|frozen|tesla|porsche|ferrari|lamborghini|gundam|ford|eminem|hitler|shrek|naruto|darth|doraemon|body|bdsm|lovecraft|soldier|star trek|celebrity|nipples|asian|jewish|muslim|religious|naked|baddie|undressed|latex|swimwear|swimsuit|translucent dress|panties|bare|cleavage|anime girl|idol|pistol|character from|trump|rpg|crime|zombie|mecha|battle|cosplayer|punch|terror|explosive|stock photo of a woman)\b'
q="""select image_name,prompt,part_id,seed,step,cfg,sampler,width,height,epoch(timestamp)::bigint AS unix_s,image_nsfw,prompt_nsfw,hash(user_name) author_id from dd
where image_nsfw<0.093 and prompt_nsfw<0.01 and length(prompt) between 8 and 186 and width>=384 and height>=384 and timestamp is not null and user_name is not null and not regexp_matches(lower(prompt),?)"""
cursor=db.execute(q,[stop]);cols=[i[0]for i in cursor.description]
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
dump(u/'choices.json',{n:sorted(v,key=lambda x:score(n,x))for n,v in data.items()})
ab=[]
for group in cohorts.values():
 if len({x['prompt'].strip().lower()for x in group})<2:continue
 ns=[n for n,r in rx.items()if n<=30 and any(r.search(x['prompt'])for x in group)]
 if ns:ab.append(dict(orders=ns,rows=sorted(group,key=lambda x:x['unix_s'])))
dump(u/'cohorts.json',ab)
print('orders with candidates',len(data),'matching entries',sum(map(len,data.values())),'paired cohorts',len(ab),'eligible records',sum(map(len,cohorts.values())))
