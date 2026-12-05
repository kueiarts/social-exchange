"""Reproducible public release captures; model replay, not Instagram history."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont,ImageOps
import mimetypes,os,json,hashlib,io
ROOT=Path(__file__).parent;SITE=ROOT/'site';DOC=ROOT/'docs';BASE='https://public-preview.invalid/social-exchange/'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest=[]
def record(name,kind,viewport=None,padding=72):
 p=DOC/name
 manifest.append(dict(file=name,source='site/index.html',index_sha256=sha(SITE/'index.html'),viewport_css=viewport,device_scale_factor=2,padding_css=padding,size_px=list(Image.open(p).size),sha256=sha(p),source_state=kind,font='Arial/system fallback'))
def padded(raw,name):
 im=Image.open(io.BytesIO(raw)).convert('RGB');ImageOps.expand(im,border=144,fill='white').save(DOC/name)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox']);errors=[]
 def boot(w=1200,h=960,terminal=False):
  p=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2);p.set_default_timeout(6000);p.on('pageerror',lambda e:errors.append(str(e)))
  def route(r):
   from urllib.parse import urlsplit,unquote
   if not r.request.url.startswith(BASE):return r.abort()
   f=SITE/(unquote(urlsplit(r.request.url).path.removeprefix('/social-exchange/')) or 'index.html');return r.fulfill(status=200,body=f.read_bytes(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f.is_file() else r.fulfill(status=404,body='Not found')
  p.route('**/*',route);x=(SITE/'index.html').read_text().replace('<head>','<head><base href="'+BASE+'">',1)
  if terminal:x=x.replace("new URLSearchParams(location.search).get('presentation')==='terminal'",'true')
  p.set_content(x);return p
 def join(p,artist=False):
  p.evaluate("document.getElementById('exampleWeek').click()")
  if artist:p.fill('#joinUsername','elizguei');p.evaluate("document.getElementById('demoAudience').readOnly=false");p.fill('#demoAudience','5270')
  p.check('#termsConsent');p.click('#acceptMembership');p.wait_for_function('exampleActive && !examplePending');p.evaluate("go('portfolio')")
  assert p.evaluate('s.cash+s.reserve+s.burned===s.initialCash+1000000')
 p=boot();padded(p.locator('.hero').screenshot(),'public-introduction.png');record('public-introduction.png','Public release masthead; no wallet or external query',[1200,960]);p.click('#exampleTop');padded(p.locator('#membership').screenshot(),'demo-membership.png');record('demo-membership.png','One-week entry form, consent still required; numerical input and suggested counts',[1200,960]);p.click('#exitExample');p.evaluate("go('home')");join(p)
 p.screenshot(path='/tmp/se089-portfolio-full.png',full_page=True)
 # Portfolio body contains the real calculated chart, allocation and KPI, not a static mockup.
 padded(p.locator('#portfolioBody').screenshot(),'example-portfolio.png');record('example-portfolio.png','Actual rendered one-week sample; eight dates (entry plus seven simulated days), six closing orders and three holdings.',[1200,960]);
 p.evaluate("go('feed')");p.wait_for_function('feedLoaded');padded(p.locator('#feed').screenshot(),'demo-feed.png');record('demo-feed.png','Actual public example Feed with original fictional publications',[1200,960]);
 # Capture the real rendered narrow terminal after replay with a self-chosen artist handle.
 q=boot(420,1050,True);join(q,True);q.evaluate("go('portfolio');window.scrollTo(0,0)");q.locator('#portfolioBody').screenshot(path='/tmp/se089-terminal-artist.png');
 # Validate the eight research diagrams, including SVG text bounds and viewport width.
 p.evaluate("go('about')");issues=p.evaluate('''()=>Array.from(document.querySelectorAll('#about figure svg')).flatMap((svg,i)=>Array.from(svg.querySelectorAll('text')).map(t=>{let b=t.getBBox(),v=svg.viewBox.baseVal;return b.x<-.5||b.y<-.5||b.x+b.width>v.width+.5||b.y+b.height>v.height+.5?[i+1,t.textContent,b.x,b.y,b.width,b.height]:null}).filter(Boolean))''');print('SVG bounds:',issues);assert not issues,issues
 for w in [320,390,768,1200,1440]:
  p.set_viewport_size({'width':w,'height':960});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),w
  for page in ['market','feed','portfolio','about']:
   p.evaluate(f"go('{page}')");assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(w,page)
 p.close();q.close();assert not errors,errors;b.close()
# Deliberate exception to the series no-device-mockup rule: an explicitly labelled context composition.
# Screen profile is a schematic, not a screenshot; actual UI panel pixels come from the public demo.
term=Image.open('/tmp/se089-terminal-artist.png').convert('RGB');W,H=2600,1730;im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';mono='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
f=lambda n,kind=font:ImageFont.truetype(kind,n)
# Minimal silver laptop, frontal projection, no decorative shadow.
d.rounded_rectangle((140,70,2460,1510),radius=62,fill='#c9c9c7',outline='#a9a9a8',width=2);d.rounded_rectangle((150,80,2450,1500),radius=55,fill='#202020');d.rounded_rectangle((174,111,2426,1474),radius=19,fill='#ffffff');d.ellipse((1292,89,1308,105),fill='#676767')
# Screen left: schematic social profile. Monochrome light surface preserves legibility.
x,y=176,113;screenw=2248;screenh=1358;panelw=590;leftw=screenw-panelw;d.rectangle((x,y,x+leftw,y+screenh),fill='#f8f8f6');d.rectangle((x,y,x+screenw,y+62),fill='#ededeb');d.text((x+25,y+19),'●  ●  ●',font=f(20),fill='#818181');d.text((x+170,y+16),'Social profile / interface reconstruction',font=f(25,mono),fill='#555555');d.text((x+leftw+20,y+18),'SOCIAL EXCHANGE',font=f(22,mono),fill='#333333')
# Profile header: anonymise images but explicitly use artist-supplied handle and observed values.
d.line((x+120,y+62,x+120,y+screenh),fill='#d8d8d8',width=2)
for i,symbol in enumerate(['⌂','○','+','◇']):d.text((x+42,y+116+i*100),symbol,font=f(38),fill='#414141')
px=x+200;py=y+137;d.ellipse((px,py,px+180,py+180),fill='#e2e5df');d.text((px+90,py+90),'YK',font=f(55,bold),fill='#526d65',anchor='mm')
d.text((px+232,py+5),'@elizguei',font=f(49,bold),fill='#171717');d.text((px+235,py+69),'81 posts     5,270 followers     748 following',font=f(29),fill='#333333');d.text((px+235,py+122),'BioArt · Speculative & Critical Design · New Media',font=f(25),fill='#333333');d.text((px+235,py+165),'API snapshot / 05 Dec 2026',font=f(21,mono),fill='#777777');d.line((px,py+222,x+leftw-56,py+222),fill='#bcbcbc',width=2)
d.text((px,py+255),'ILLUSTRATIVE PUBLICATION TILES',font=f(21,mono),fill='#666666')
# Draw original abstract tiles as illustrative stand-ins, not artist's actual posts.
import cairosvg
for j,asset in enumerate(['field-post-1','signal-post-3','moss-post-2','orbit-post-4','field-post-5','moss-post-5']):
 tile=Image.open(io.BytesIO(cairosvg.svg2png(url=str(SITE/'demo-assets'/f'{asset}.svg'),output_width=394))).convert('RGB');tile=ImageOps.fit(tile,(394,340));im.paste(tile,(px+(j%3)*410,py+300+(j//3)*355))
# Right panel exactly rendered, preserve aspect, crop after 1,050 CSS px.
res=term.resize((panelw,round(term.height*panelw/term.width)),Image.Resampling.LANCZOS);panelarea=screenh-182;d.text((x+leftw+22,y+87),'Portfolio.',font=f(36,bold),fill='#171717');d.text((x+leftw+22,y+134),'@elizguei / SIMULATED SC',font=f(20,mono),fill='#656565');d.line((x+leftw+16,y+174,x+screenw-16,y+174),fill='#d6d6d6',width=2);im.paste(res.crop((0,0,panelw,min(res.height,panelarea))),(x+leftw,y+182));d.line((x+leftw,y+62,x+leftw,y+screenh),fill='#b5b5b5',width=2)
# Laptop keyboard base silhouette.
d.polygon([(140,1510),(2460,1510),(2560,1574),(2520,1600),(80,1600),(40,1574)],fill='#c7c7c5');d.line((40,1574,2560,1574),fill='#999999',width=2);d.rounded_rectangle((1140,1510,1460,1531),radius=10,fill='#adadab');d.text((1300,1650),'INTERFACE CONTEXT / OBSERVED PROFILE SNAPSHOT + SCRIPTED SEVEN-DAY MARKET',font=f(23,mono),fill='#656565',anchor='mm')
im.save(DOC/'macbook-context.png');record('macbook-context.png','Explicit laptop mockup: artist-supplied handle and API snapshot 5270 followers, 748 following, 81 posts; schematic profile with original stand-in artwork; actual rendered demo portfolio after synthetic replay, not live Instagram or historical data.',[420,1050],0)
old=json.loads((DOC/'capture-manifest.json').read_text());(DOC/'capture-manifest.json').write_text(json.dumps([x for x in old if x['file'] not in {m['file'] for m in manifest}]+manifest,indent=2)+'\n')
print('Capture complete:',[x['file'] for x in manifest])
