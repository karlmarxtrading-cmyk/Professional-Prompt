"""Filter a pinned local dataset table on metadata only, no model."""
import sys,json,hashlib,re,collections,itertools,difflib
from pathlib import Path as P
L=P('localmedia');sys.path.insert(0,str(L/'deps'))
import duckdb,yaml
def save(n,d):(L/n).write_text(json.dumps(d,ensure_ascii=False,indent=1,default=str),encoding='utf8')
with (L/'metadata.parquet').open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()=='eecd341187bc91c07f5994ad0660d40228ea025616fd57a509bef8323677c68f'
G=P('incoming/awesome-gpt4o-images-main')
cases=[]
for f in sorted(G.glob('cases/*/case.yml'),key=lambda p:int(p.parent.name)):
 a=yaml.safe_load(f.read_text(encoding='utf8'));b=yaml.safe_load((f.parent/'ATTRIBUTION.yml').read_text(encoding='utf8'))
 cases.append({'case':int(f.parent.name),'content':a,'credit':b})
save('gpt.json',cases)
db=duckdb.connect()
db.execute("set threads=3;set memory_limit='860MB';set temp_directory='localmedia/tmp';create view dd as select * from 'localmedia/metadata.parquet'")
concepts="""teapot|kettle|cup of (tea|coffee)|mug|ceramic|porcelain|tea ?cup|pottery|teacups?|tea set|coffee cup|vase|kitchenware|tableware|tabletop
bottle|perfum|advertis|packaging|product photo|product shot|jewelry|bracelet|wristwatch|pocket watch|sneakers?|eyeglasses|sunglasses|backpack|handbag|pendant|headphones|woven basket
tea leaves|honey|coffee|croissant|pancake|soup|sushi|pizza|dumpling|tomato|food photography|bowl of|chocolate|avocado|pasta|cheese|cake|bread|noodles|ice cream|sandwich|donut|ramen
strawberr|blueberr|citrus|watermelon|peaches|apple|pineapple|bunch of grapes|pomegranate|lemon|orange fruit|cherries|mango|pear fruit|raspberr|pumpkin|coconut
botanical|tulip|lotus|rose garden|flower arrangement|orchid|water lily|sunflower|bouquet|cherry blossom|lavender|bonsai|cactus|succulent|potted plant|fern
frost|dew drop|dewdrop|bubble|droplet|raindrop|crystal|jellyfish|magnified|microscopic|macro photo|water splash|glass sphere
library|bookshop|bookstore|bookshelf|bookcase|classroom|writing desk|reading nook|observatory|planetarium|typewriter|fountain pen|telescope|stack of books
living room|dining room|cozy room|cozy bedroom|kitchen interior|office interior|interior design|art studio|coffee shop|wooden furniture|furniture design|armchair|studio apartment
courtyard|greenhouse|lighthouse|windmill|cabin|cottage|treehouse|architecture photography|wooden house|modern house|stone bridge|pagoda|temple|glass house|skyscraper|museum|barn
garden|pathway|cobblestone|alleyway|paddy field|rice terrace|train station|canal|village|cityscape|city street|market street|town square|mountain town
paper art|paper cut|papercraft|origami|watercolor painting of|ink drawing of|pencil drawing of|woodcut|paper sculpture|charcoal sketch|stained glass|quilling|paper craft|chalk drawing
texture|knitted|crochet|woven|fabric|embroidery|tapestry|marble sculpture|wood carving|brushed metal|sculpture of|translucent glass|wooden toy
isometric|miniature|diorama|pixel art|voxel|puzzle|tiny house|miniature model|terrarium|snow globe|toy train|toy car
robot|mechanical bird|mechanical insect|clockwork|automaton|steampunk|steam train|locomotive|airship|hot air balloon|sailboat|bicycle|submarine
kingfisher|peacock|sparrow|eagle|hummingbird|parrot|toucan|flamingo|pelican|owl|crane bird|swan|penguin|heron|puffin|raven|seagull|butterfl|dragonfly|ladybug
hedgehog|red panda|panda bear|polar bear|brown bear|giraffe|elephant|sea turtle|dolphin|whale|squirrel|tortoise|rabbit|raccoon|otter|koala|little fox|snail|koi fish|red fox|goldfish
poster|typography|album cover|book cover|infographic|diagram|blueprint|logo design|icon of|magazine cover|stamp design|geometric pattern|repeating pattern|seamless pattern|illustrated map
solar system|planet earth|eclipse|milky way|spiral galaxy|nebula|moon surface|aurora borealis|northern lights|space station|moonlight|starry sky|galaxy
waterfall|river|water surface|lake|wave|coral reef|ocean|underwater|coastline|island|beach|sunset over|sunrise over
landscape|mountain|desert|volcano|valley|autumn forest|pine forest|water reflections|forest path|misty forest|rolling hills|sand dunes|rainbow|wheat field|snowy forest""".splitlines()
stop=r'\b(by|artist|style of|after|artstation|trending|deviantart|behance|award|awards|logo of|logos?|brand|nike|google|intel|marvel|apple inc|adidas|amazon|coca|cola|starbucks|iphone|microsoft|netflix|gucci|mcdonald|lego|studio ghibli|ghibli|pixar|disney|dreamworks|warner|pokemon|zelda|simpsons|minecraft|ghibli|gta|zelda|batman|superman|harry potter|star wars|darth|mar[io]+|hobbit|rings|nasa|nft|biden|trump|reagan|ukraine|russian|putin|national geographic|unsplash|twitter|getty|flickr|sony|canon|nikon|kodak|polaroid|fuji|fujifilm|cyberpunk 2077|blade runner|dune|walt|van gogh|monet|dali|picasso|miyazaki|mucha|greg|rutkowski|kinkade|anderson|trump|elon|billionaire|famous|man|woman|people|human|women|girls?|daughter|teen|child|children|kid|kids?|young|boy|babies|baby|mom|mother|dad|father|prince|princess|queen|king|wizard|princess|knight|hero|warrior|angels?|character|artist|face|eyes|girl|lady|guy|person|portrait|humanoid|married|hands?|dressed|crowd|king|naked|nude|lips|pregnan|breast|boob|sex|erotic|god|jesus|devil|witch|bikini|nipple|nsfw|cleavage|bra|sexy|skin|legs?|dead|corpse|battle|army|drugs?|beer|cocktail|alcohol|whiskey|wine|burning|horror|gore|skull|creepy|ghost|zombie|blood|scary|war|military|attack|knife|sword|gun|rifle|bomb|explosion|guns|weapon|arms?|tank|fighting|evil|angry|halloween|firearms?|destruction|nightmare|award-winning|crash|brand|kill|spooky|terrifying|devils?|nazi|ai generated|shocking|toilet|poop|shit|fuck|pee|zombies?|beautiful female|fairy|fairies|superhero|skeleton|nudes|copyright|watermark|movie|film still|poster for|characters?|lingerie|inspired|surrounded by|detailed face|model|fashion|album of|kanye|trending on|clown|nguyen|instagram|sonic|gun|pandemic|manhattan|japanesegirl|real person)\b|https?[:/]|@|www\.|[{}<>]|[0-9]{5,}|nsfw|hentai|murder|sexy|fetish|buttock|soldier|nuclear|boobs|flesh|blood|aftermath|assault|erotic|vore\b|armpit'
rx=[re.compile(r'\b(?:'+words+r')',re.I) for words in concepts];avoid=re.compile(stop,re.I)
cmd="""select image_name,prompt,part_id,seed,step,cfg,sampler,width,height,epoch(timestamp)::bigint AS unix_s,image_nsfw,prompt_nsfw,hash(user_name) as author_bucket from dd
where image_nsfw<0.125 and prompt_nsfw<0.015 and length(prompt) between 12 and 178 and width>=384 and height>=384
and regexp_matches(lower(prompt),?) and not regexp_matches(lower(prompt),?)"""
cursor=db.execute(cmd,[r'\b(?:'+'|'.join(concepts)+')',stop])
cols=[x[0] for x in cursor.description];allitems=[];groups=collections.defaultdict(list);norm=set()
for row in cursor.fetchall():
 f,p,part,seed,step,cfg,sampler,w,h,u,ns,nt,user=row
 if not p.isascii() or avoid.search(p) or p.count(' ,')>9 or p.count(',')>10:continue
 n=re.sub(r'\W+',' ',p.lower()).strip()
 if n in norm:continue
 norm.add(n);cs=[(i,m[0]) for i,x in enumerate(rx) if (m:=x.search(n))]
 if not cs:continue
 g,word=cs[0];m=dict(zip(cols[:-1],row[:-1]));m.update(group=g,tag=word)
 allitems.append(m);groups[(user,seed,step,cfg,sampler,w,h)].append(m)
pairs=[]
for vals in groups.values():
 if len(vals)<2 or len(vals)>65:continue
 top=None
 for a,b in itertools.combinations(vals,2):
  if len(a['prompt'])>len(b['prompt']):a,b=b,a
  if a['group']!=b['group'] or a['tag']!=b['tag']:continue
  x,y=[re.findall(r'\w+',t['prompt'].lower()) for t in (a,b)]
  if x==y or len(set(y)-set(x))<1 or len(x)<3 or len(x)>26:continue
  s=difflib.SequenceMatcher(None,x,y);diff=[v for v in s.get_opcodes() if v[0]!='equal']
  if len(diff)!=1 or diff[0][0] not in ('insert','replace') or s.ratio()<0.62:continue
  kind,i,j,k,l=diff[0]
  if l-k>8 or j-i>5:continue
  quality=(kind=='insert')*30+(len(y)-len(x)>0)*10+min(l-k,4)*4-len(y)*.15
  if not top or quality>top[0]:top=(quality,a,b,' '.join(x[i:j])+' -> '+' '.join(y[k:l]))
 if top:pairs.append(top)
pairs.sort(key=lambda x:-x[0])
save('pairs.json',pairs)
save('safe.json',allitems)
print('pool',len(allitems),len(pairs),collections.Counter(e['group'] for e in allitems))
print('pairs',collections.Counter(e[1]['group'] for e in pairs))
