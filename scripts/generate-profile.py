from PIL import Image,ImageDraw,ImageFont,ImageOps
import math,random,os,json,urllib.request,datetime,io
from pathlib import Path
os.chdir(Path(__file__).resolve().parent.parent / 'profile-assets')
def fetch(url):
 req=urllib.request.Request(url,headers={'User-Agent':'profile-generator'})
 with urllib.request.urlopen(req,timeout=20) as response: return response.read()
user='umairx25'
repos=[r for r in json.loads(fetch('https://api.github.com/users/'+user+'/repos?per_page=100&type=owner')) if not r.get('private', True)]
events=json.loads(fetch('https://api.github.com/users/'+user+'/events/public?per_page=100'))
public_names={r['full_name'] for r in repos}
commits=[(e['repo']['name'].rsplit('/',1)[-1],c['message'].splitlines()[0]) for e in events if e['type']=='PushEvent' and e.get('repo',{}).get('name') in public_names for c in e.get('payload',{}).get('commits',[]) if c.get('message')]
if not commits:
 for repo in repos[:8]:
  try:
   commits += [(repo['name'],c['commit']['message'].splitlines()[0]) for c in json.loads(fetch(repo['commits_url'].replace('{/sha}','')+'?per_page=3'))]
  except Exception: pass
weather=json.loads(fetch('https://api.open-meteo.com/v1/forecast?latitude=43.65&longitude=-79.38&current=weather_code,is_day'))['current']
avatar=Image.open(io.BytesIO(fetch('https://github.com/'+user+'.png'))).convert('RGB')

W='#f1f6ff';G='#48e681';M='#a6b2c2';D='#151c26'
def box(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),c)
def book_spine(x,bottom,w,h,color,highlight,shadow):
 top=bottom-h
 box(x,top,w,h,'#101521')
 box(x+1,top,w-2,h,shadow)
 box(x+1,top+1,w-4,h-3,color)
 box(x+2,top+1,1,h-4,highlight)
 box(x+3,top+1,w-6,1,highlight)
 for y in (top+5,bottom-7):
  box(x+1,y,w-2,2,shadow)
  box(x+2,y,w-5,1,'#e6bd78')
  box(x+2,y+2,w-5,1,highlight)

def stacked_book(x,y,w,h,color,light,shade,label,lettering):
 box(x,y,w,h,'#101521')
 box(x+1,y,w-1,h-1,shade)
 box(x+1,y+1,w-11,h-3,color)
 box(x+2,y+1,w-3,1,light)
 box(x+w-9,y+3,8,h-6,'#eee0bf')
 for line in range(y+5,y+h-3,3):box(x+w-9,line,8,1,'#baa786')
 for edge in (x+5,x+w-16):box(edge,y+2,2,h-5,'#c59856')
 d.text((x+(w-9)//2,y+h//2-1),label,lettering,font=load_font(10,'Arial Bold'),anchor='mm')
def load_font(n,f):
 font_path='/System/Library/Fonts/Supplemental/'+f+'.ttf'
 if not os.path.exists(font_path): font_path='/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if 'Bold' in f else '')+'.ttf'
 return ImageFont.truetype(font_path,n)
def txt(x,y,s,n,c=W,f='Arial Bold'):
 d.text((x,y),s,c,font=load_font(n,f),anchor='lt')
def mono(x,y,s,n,c=M):txt(x,y,s,n,c,'Courier New Bold')
def fit_mono(s,width,n):
 font=load_font(n,'Courier New Bold')
 if d.textbbox((0,0),s,font=font)[2] <= width: return s
 suffix='...'
 while s and d.textbbox((0,0),s+suffix,font=font)[2] > width: s=s[:-1]
 return s.rstrip()+suffix
def wrap_mono(s,width,n,max_lines=2):
 font=load_font(n,'Courier New Bold')
 lines=[]
 while s:
  if d.textbbox((0,0),s,font=font)[2] <= width:
   lines.append(s)
   break
  prefix=''
  for char in s:
   if d.textbbox((0,0),prefix+char,font=font)[2] > width: break
   prefix+=char
  break_at=prefix.rfind(' ')
  if break_at > 0:
   lines.append(prefix[:break_at])
   s=s[break_at:].lstrip()
  else:
   lines.append(prefix)
   s=s[len(prefix):]
  if len(lines)==max_lines:
   if s: lines[-1]=fit_mono(lines[-1]+'...',width,n)
   break
 return lines
def pix(x,y,s,k,c=G):
 for a in s:
  bits=dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789>','7e1111117e 7f49494936 3e41414122 7f4141221c 7f49494941 7f09090901 3e41495172 7f0808087f 41417f4141 204040403f 7f08142241 7f40404040 7f020c027f 7f0408107f 3e4141413e 7f09090906 3e4151215e 7f09192946 4649494931 01017f0101 3f4040403f 1f2040201f 7f2018207f 6314081463 0304780403 6151494543 3e4141413e 00427f4000 6251494946 2241494936 1814127f10 2745454539 3e49494930 0171090503 3649494936 064949493e 0041221408'.split())).get(a,'')
  for i,v in enumerate(bytes.fromhex(bits)):
   for j in range(7):
    if v>>j&1:box(x+i*k,y+j*k,k,k,c)
  x+=6*k
frames=[]
for t in range(48):
 im=Image.new('RGB',(700,352),'#1c2131');d=ImageDraw.Draw(im)
 for x in range(0,700,52):box(x,0,26,284,'#202637')
 ink='#0e1420';wood='#724b32';cream='#f6ead3'
 box(26,36,166,138,ink)
 for x in [32,112]:
  for y in [42,108]:box(x,y,74,60,'#151e32')
 for i,(x,y) in enumerate([(51,64),(69,131),(132,54),(149,131),(91,79),(173,153)]):box(x,y,3,3,[W,'#596682','#aabed5'][(i+t//8)%3])
 if weather['is_day']:
  d.ellipse((139,55,159,75),fill='#ffd469')
 else:
  box(139,63,20,20,cream);box(146,59,16,17,'#151e32')
 if weather['weather_code'] >= 3:
  box(115,82,38,8,'#9daabb');box(122,76,22,8,'#9daabb')
 if weather['weather_code'] >= 51:
  for x in range(116,160,9):box(x,96+(t%4)*2,2,6,'#80b9db')
 # CN Tower silhouette in the left window pane.
 box(66,61,3,8,'#aab4c4')
 box(65,69,5,30,'#65758c')
 box(58,99,19,4,'#aab4c4')
 box(61,103,13,5,'#8191a7')
 box(65,108,5,55,'#65758c')
 box(62,163,11,5,'#8191a7')
 box(32,102,74,6,ink)
 box(19,172,180,10,wood)
 box(232,30,236,43,ink);box(235,33,230,37,cream);pix(253,41,'UMAIR ARHAM',3,'#342619')
 d.ellipse((584,25,634,75),ink);d.ellipse((588,29,630,71),cream)
 d.line([(599,43),(609,50),(622,38)],'#33261b',3)
 for y in (139,197):
  box(540,y,142,10,'#432b22')
  box(540,y,142,7,wood)
  box(540,y,142,2,'#ad7750')
  for dx,length in [(5,19),(38,9),(82,23),(123,13)]:
   box(540+dx,y+4,length,1,'#603c29')
  box(546,y,128,1,'#503427')
 language_books=[
  (22,42,'#263e5d','#536a81','#18283b'),
  (19,51,'#f4d858','#ffec9a','#987c26'),
  (19,46,'#3178c6','#75a9db','#1b4d85'),
  (20,49,'#12b8cc','#77d9e3','#087f92'),
  (22,40,'#b66b22','#e7a65c','#784316'),
 ]
 x=549
 for i,(w,h,color,highlight,shadow) in enumerate(language_books):
  book_spine(x,139,w,h,color,highlight,shadow)
  cx=x+w//2;cy=139-h//2
  if i==0:
   box(cx-7,cy-2,10,5,'#ffd43b');box(cx-4,cy-6,8,6,'#ffd43b')
   box(cx-3,cy,10,5,'#4996d4');box(cx-4,cy+2,8,5,'#4996d4')
   box(cx-2,cy-5,2,2,W);box(cx,cy+4,2,2,W)
  elif i<4:
   pix(cx-5,cy-4,['','JS','TS','GO'][i],1,D if i==1 else W)
  else:
   for dx in (-3,1):box(cx+dx,cy-8,2,5,cream)
   box(cx-6,cy-1,10,6,cream);box(cx+4,cy,3,4,cream)
   box(cx+4,cy+1,2,2,shadow);box(cx-7,cy+6,13,1,cream)
  x+=w
 # A slim volume leaning against the row.
 for j in range(43):
  xx=x+j//4
  box(xx,96+j,11,1,ink)
  box(xx+1,96+j,8,1,'#dfb274' if j in (4,5,36,37) else '#934537')
  box(xx+2,96+j,1,1,'#c67356')
 book_spine(549,197,11,37,'#974938','#c67650','#532e2a')
 book_spine(560,197,26,46,'#173b67','#527397','#102947')
 d.polygon([(567,162),(578,162),(578,171),(573,176),(567,171)],fill=W)
 txt(570,164,'U',8,'#173b67')
 txt(563,179,'UofT',8,W)
 book_spine(586,197,10,41,'#926532','#d8a35a','#553921')
 stacked_book(599,176,76,21,'#f1f3ee','#ffffff','#a1aba4','remeda.ai','#155c4a')
 stacked_book(602,157,69,19,'#175b43','#4d8b70','#103c2c','CBRE',W)
 box(0,280,700,72,'#392b25')
 for y in range(280,352,18):
  box(0,y,700,3,'#30231f')
  for x in range(y%127,700,146):box(x,y,5,18,'#30231f')
 for x in [222,480]:box(x,225,10,55,wood)
 box(210,208,294,19,wood);box(210,221,294,6,'#543727')
 d.polygon([(224,120),(258,120),(292,207),(196,207)],'#36373b')
 box(237,116,7,92,'#525154');box(221,106,40,16,'#ffd469')
 box(262,87,192,115,'#434b5b');box(268,93,180,103,'#0d1c33');box(334,202,48,6,'#555a61')
 lines=['$ recent commits']
 for repo,message in commits[:7]:
  lines.extend(wrap_mono(f'{repo}: {message}',170,10))
 if len(lines)<2: lines+=['No recent public commits']
 for i in range(9):
  y=97+13*i-t%6*2;j=(i+t//6)%len(lines)
  if 94<=y<=187:mono(274,y,lines[j],10,G if j else W)
 box(459,187,22,21,'#be1e2d');box(457,184,26,4,cream);box(462,194,16,5,cream);box(465,195,10,2,'#be1e2d')
 box(370,238,10,47,'#373e49');box(348,233,58,9,'#373e49');box(394,192,9,45,'#373e49');box(379,184,32,16,'#373e49')
 box(130,195,6,60,'#358748')
 for i in range(4):box(110 if i%2 else 136,203+i*9,20,8,'#31a357')
 box(115,252,37,33,'#a35e3e');box(111,248,45,6,'#76432b')
 cat='#a6adb4';box(560,265,53,20,cat);box(598,256,21,18,cat)
 for x in [598,613]:box(x,251,6,6,cat)
 box(614,262,3,3,ink);box(566,271,26,4,'#69727b')
 for i in range(6):box(556-4*i,274+int(i*math.sin(t*math.pi/24)),5,6,'#69727b')
 for x in [570,580,590]:box(x,265,4,9,'#69727b')
 box(602,257,4,7,'#69727b')
 frames.append(im)
frames[0].save('studio.gif',save_all=True,append_images=frames[1:],duration=175,loop=0)
def panel(w,h):
 global im,d
 im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),22,D,'#29313c',2)
panel(1400,352);pix(52,50,'> ABOUT',3);txt(52,114,'Umair Arham',49);txt(52,180,'Software & AI engineer with experience in applied AI and backend roles.',26,W,'Arial');txt(52,220,'Building efficient, local-first AI products and developer tools.',26,W,'Arial');mono(52,294,'Toronto, Canada   /   @umairx25',22)
box(1150,76,200,200,W);box(1155,81,190,190,D);im.paste(ImageOps.fit(avatar,(45,45)).resize((180,180),0),(1160,86));im.save('about.png')
query={'query':'query($login:String!){ user(login:$login){ repositories(ownerAffiliations:OWNER,first:100,privacy:PUBLIC){nodes{stargazerCount}} } search(query:"author:umairx25 type:pr is:public", type:ISSUE){issueCount} }','variables':{'login':user}}
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps(query).encode(),headers={'Authorization':'Bearer '+os.getenv('GITHUB_TOKEN',''),'Content-Type':'application/json','User-Agent':'profile-generator'})
with urllib.request.urlopen(req,timeout=20) as response: data=json.load(response)['data']
counts=[str(len(commits)),str(data['search']['issueCount']),str(sum(r['stargazerCount'] for r in data['user']['repositories']['nodes'])),str(len(repos))]
panel(1400,140)
for i,(a,b) in enumerate(zip(counts,['RECENT COMMITS','PULL REQS','STARS','REPOS'])):
 x=46+i*340;pix(x,24,a,7,W);pix(x,93,b,3,M)
im.save('stats.png')
