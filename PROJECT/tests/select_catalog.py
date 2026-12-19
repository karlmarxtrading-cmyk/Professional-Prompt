"""Offline retrieval of *existing* images by original brief. This produces candidates only."""
from pathlib import Path as P
import sys,json,collections,re,hashlib
L=P('localmedia');sys.path.insert(0,str(L/'deps'))
import duckdb
table=L/'metadata.parquet'
assert hashlib.file_digest(table.open('rb'),'sha256').hexdigest()=='eecd341187bc91c07f5994ad0660d40228ea025616fd57a509bef8323677c68f'
db=duckdb.connect();db.execute("set threads=3;set memory_limit='950MB';set temp_directory='localmedia/tmp';create view dd as select * from 'localmedia/metadata.parquet'")
rules=r"""
004 isolated on (a )?(pure )?white|product photo.*white background|white background.*product photo|cutout on white
005 product lineup|bottles in a row|three bottles|row of bottles|a line of bottles|bottles lined up|product line up
006 unboxing|opened packaging|open gift box|open cardboard box
007 miniature.*coin|miniature.*pencil|product.*next to
008 juice packaging|milk carton|cereal box|food packaging|snack packaging|coffee packaging|chocolate packaging
009 christmas.*product|product.*christmas|holiday.*advert|advertising.*christmas
010 (different colors|different colours).*(cups|bottles|mugs)|bottles.*different colou?rs
011 mood ?board
012 stationery design|business stationery
013 color palette.*poster|poster.*color palette
014 shopfront|storefront|shop sign|shop exterior
015 packaging design|package design|packaging mockup
017 avatar icon|icon design.*avatar
018 advertising photo|product advertisement|ad campaign|advertising photography
019 business card
020 presentation cover|brand identity
021 editorial illustration
022 magazine cover
023 book cover
024 spot illustration
025 concept(ual)? illustration|editorial cartoon
026 editorial illustration|magazine illustration
027 editorial portrait
028 timeline illustration
029 newsletter|banner illustration
030 typography design|typographic cover
031 fractions diagram|fraction diagram
032 geometric construction|geometry diagram|geometrical construction
033 cell diagram|plant cell|animal cell
034 solar system diagram
035 history timeline|historical timeline
036 flashcard|flash card
037 coloring page|colouring page|classroom worksheet
038 force diagram|physics diagram
039 flow ?chart
040 mind map|concept map
042 studio apartment|tiny apartment
043 classroom interior|classroom with|empty classroom|interior of a classroom
044 (shop|store|boutique) interior|interior design of a (shop|boutique|store)
045 office.*(sunlight|daylight|natural light)|sunny office|light filled office
046 restaurant interior|interior.*restaurant|restaurant.*interior design
048 kitchen.*cabinets|cabinets.*kitchen
049 hotel lobby
050 wheelchair ramp|accessible building
051 architectural elevation|elevation drawing|front elevation
054 building facade|glass facade|wooden facade
055 pavilion
057 modular hous|modular home|prefab house|modular architecture
059 architectural section|section drawing|sectional view|cutaway section
061 (cute|little|small|friendly|cartoon) robot.*front|front view.*robot
062 robot.*side view|side view.*robot
063 robot.*three.quarter|three.quarter.*robot
064 expression sheet
065 costume variations
066 pose sheet
067 (rabbit|bear|robot|fox|raccoon|panda|mouse|bunny|penguin|otter|squirrel|cat|dog) (is )?(holding|playing a|reading)
068 (two|three|group of) (cute )?(robots|rabbits|cats|bears|penguins|foxes|mice|squirrels)
069 stylized.*(robot|bear|fox|rabbit|panda)
073 pixel art.*(forest|town|castle|landscape|village|environment|background|island)|landscape.*pixel art
075 game ui|game interface|game hud
076 isometric.*(room|house|town|village|city|castle|scene|forest|island)
077 stop.motion|claymation
078 cel.shaded|cell.shaded
079 vector.*(cat|panda|fox|bear|bunny|rabbit|owl|robot)|vector cartoon
080 comic strip|sequential panels
085 profile lighting|profile of a (cat|dog|bird)
087 silhouette of a (cat|dog|bird|rabbit|fox|deer|horse)
091 food photography|menu photo
093 top.down.*food|overhead.*(food|fruit|vegetables|ingredients)|ingredients.*(above|overhead)|food flat lay
094 kneading dough|rolling dough|cutting.*vegetables|chopping.*vegetables
095 bakery window|bakery storefront
096 restaurant table|restaurant dining|dinner table
097 product splash|splash.*bottle|bottle.*splash
098 label design|food label
099 autumn.*soup|pumpkin soup|christmas.*cake|seasonal dish
100 ingredients|fruit arrangement|colorful vegetables
101 flat lay|flatlay
103 macro.*fabric|fabric texture|macro.*textile|fabric.*macro
104 handbag|sunglasses on|handbag.*studio
105 sneaker|shoe design|running shoe
106 shoes.*different colou?r|shirts.*different colou?rs
107 product grid|grid of.*(bags|shoes|bottles|shirts|watches)
110 sewing pattern|clothing pattern
111 carousel cover
112 vertical ad|vertical banner
113 thumbnail design
114 event poster
115 quote poster
116 profile banner
117 community poster|community garden poster
118 recruitment poster
119 app launch|app advertisement
120 product render|product showcase
121 wide angle.*room|room.*wide angle
122 telephoto lens|compressed perspective
124 deep focus|everything in focus
126 rim light|edge lighting
127 softbox|soft box light
128 hard shadow|hard lighting
129 low angle
130 directly above|top.down view|top view
143 process infographic
144 fantasy map|fictional map
146 dashboard design
148 timeline
150 network diagram|network visualization|network of nodes
151 proposal cover
152 report illustration
153 business workflow
154 training diagram
155 customer journey
157 recruitment poster
158 conference hall|event signage
159 announcement poster
160 service blueprint
162 maximalist|maximalism
163 negative space
165 rule of thirds
166 leading lines
169 complementary colors|complementary colours
170 geometric poster|geometric abstract poster
171 brushed metal|brushed steel|brushed aluminum
172 clear glass|transparent glass
173 matte ceramic|matte porcelain|matte pottery
174 woven linen|linen fabric|linen texture
175 translucent paper|transparent paper
176 rough stone|rough rock
177 polished wood|polished mahogany|polished oak
178 rubber texture|rubber ball|rubber duck
179 glossy enamel|enameled|enamelled|enamel mug|enamel kettle
182 medium shot
185 over.the.shoulder
186 first.person view|point.of.view shot|first.person perspective
188 surprised (cat|dog|rabbit|fox)|shocked (cat|dog|rabbit)
189 two (giraffes|cats|dogs|penguins|foxes|owls|parrots)
193 still life.*(apples|fruit|flowers|objects)
"""
rx={int(x[:3]):re.compile(r'\b(?:'+x[4:]+')',re.I)for x in rules.strip().splitlines()}
stop='\\b(by|artist|style of|after|artstation|trending|deviantart|behance|award|awards|logo of|logos?|brand|nike|google|intel|marvel|apple inc|adidas|amazon|coca|cola|starbucks|iphone|microsoft|netflix|gucci|mcdonald|lego|studio ghibli|ghibli|pixar|disney|dreamworks|warner|pokemon|zelda|simpsons|minecraft|ghibli|gta|zelda|batman|superman|harry potter|star wars|darth|mar[io]+|hobbit|rings|nasa|nft|biden|trump|reagan|ukraine|russian|putin|national geographic|unsplash|twitter|getty|flickr|sony|canon|nikon|kodak|polaroid|fuji|fujifilm|cyberpunk 2077|blade runner|dune|walt|van gogh|monet|dali|picasso|miyazaki|mucha|greg|rutkowski|kinkade|anderson|trump|elon|billionaire|famous|man|woman|people|human|women|girls?|daughter|teen|child|children|kid|kids?|young|boy|babies|baby|mom|mother|dad|father|prince|princess|queen|king|wizard|princess|knight|hero|warrior|angels?|character|artist|face|eyes|girl|lady|guy|person|portrait|humanoid|married|hands?|dressed|crowd|king|naked|nude|lips|pregnan|breast|boob|sex|erotic|god|jesus|devil|witch|bikini|nipple|nsfw|cleavage|bra|sexy|skin|legs?|dead|corpse|battle|army|drugs?|beer|cocktail|alcohol|whiskey|wine|burning|horror|gore|skull|creepy|ghost|zombie|blood|scary|war|military|attack|knife|sword|gun|rifle|bomb|explosion|guns|weapon|arms?|tank|fighting|evil|angry|halloween|firearms?|destruction|nightmare|award-winning|crash|brand|kill|spooky|terrifying|devils?|nazi|ai generated|shocking|toilet|poop|shit|fuck|pee|zombies?|beautiful female|fairy|fairies|superhero|skeleton|nudes|copyright|watermark|movie|film still|poster for|characters?|lingerie|inspired|surrounded by|detailed face|model|fashion|album of|kanye|trending on|clown|nguyen|instagram|sonic|gun|pandemic|manhattan|japanesegirl|real person)\\b|https?[:/]|@|www\\.|[{}<>]|[0-9]{5,}|nsfw|hentai|murder|sexy|fetish|buttock|soldier|nuclear|boobs|flesh|blood|aftermath|assault|erotic|vore\\b|armpit'
stop+='|'+r'\b(davinci|starwars|plumber|mickey|wolverine|dragonball|minions|princess|girl|female|blonde|selfie|bust|actress|actor|spiderman|pikachu|latina|fashion|lisa|joker|hulk|spongebob|trump|alien|sonic|ghibli|starwars|firearm|barbie|mecha|frozen|tesla|porsche|ferrari|lamborghini|gundam|van gogh|ford|eminem|hitler|shrek|naruto|darth|superman|doraemon|avatar the|furry|body|bdsm|lovecraft|cyborg|sexy|photographer|illustrator|soldier|star trek|daniel|emma|celebrity|london|new york|nipples|african|asian|celebrity|asian|actor|muslim|jewish|religious)\b'
query="""select image_name,prompt,part_id,seed,step,cfg,sampler,width,height,epoch(timestamp)::bigint AS unix_s,image_nsfw,prompt_nsfw,hash(user_name) as author_bucket from dd
where image_nsfw<0.118 and prompt_nsfw<0.010 and length(prompt) between 12 and 148 and width>=448 and height>=448
and timestamp is not null and regexp_matches(lower(prompt),?) and not regexp_matches(lower(prompt),?)"""
cursor=db.execute(query,[r'\b(?:'+'|'.join(x[4:]for x in rules.strip().splitlines())+')',stop])
cols=[x[0]for x in cursor.description]
data=collections.defaultdict(list);pairs=collections.defaultdict(list)
for row in cursor.fetchall():
 m=dict(zip(cols,row));s=m['prompt']
 if not s.isascii() or re.search(stop,s,re.I):continue
 key=tuple(m[x] for x in ['author_bucket','width','height','seed','step','cfg','sampler']);m.pop('author_bucket')
 for i,pattern in rx.items():
  if pattern.search(s):
   data[i].append(m)
   if i<=30:pairs[i,key].append(m)
outdir=P('recovered-inputs')
def write(name,result):(outdir/name).write_text(json.dumps(result,indent=1),encoding='utf8')
write('pool.json',{n:sorted(v,key=lambda a:abs(len(a['prompt'])-62)+a['image_nsfw']*70)for n,v in sorted(data.items())})
write('pairs.json',[dict(n=k[0],v=sorted(v,key=lambda q:q['unix_s']))for k,v in pairs.items()if len({q['prompt'].strip().lower()for q in v})>=2])
print(len(data),sum(map(len,data.values())),sum(len(v)>1 for v in pairs.values()))
