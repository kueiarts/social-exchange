from playwright.sync_api import sync_playwright
from pathlib import Path
import mimetypes,json
root=Path(__file__).resolve().parent;site=root/'site';base='https://public-preview.invalid/social-exchange/'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);errors=[]
 def boot(w=1200,artist=False):
  p=b.new_page(viewport={'width':w,'height':1000},device_scale_factor=2);p.on('pageerror',lambda e:errors.append(str(e)))
  def route(r):
   from urllib.parse import urlsplit
   if not r.request.url.startswith(base):return r.abort()
   f=site/(urlsplit(r.request.url).path.removeprefix('/social-exchange/') or 'index.html');return r.fulfill(status=200,body=f.read_bytes(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f.is_file() else r.fulfill(status=404,body='Not found')
  p.route('**/*',route);x=(site/'index.html').read_text().replace('<head>','<head><base href="'+base+'">',1)
  if artist:x=x.replace("new URLSearchParams(location.search).get('presentation')==='terminal'",'true')
  p.set_content(x);p.evaluate("document.getElementById('exampleWeek').click()")
  if artist:p.fill('#joinUsername','elizguei');p.evaluate("document.getElementById('demoAudience').readOnly=false");p.fill('#demoAudience','5270')
  p.check('#termsConsent');p.click('#acceptMembership');p.wait_for_function('exampleActive && !examplePending && !replaying');p.evaluate("go('portfolio')");return p
 for artist in [False,True]:
  p=boot(420 if artist else 1200,artist);tag='artist' if artist else 'example';p.locator('#portfolioBody').screenshot(path=f'/tmp/se090-{tag}.png');data=p.evaluate('''()=>({history:exampleDisplaySeries(),initial:s.initialCash,value:total(),cash:s.cash,burned:s.burned,stats:investmentStats(),holdings:assets().filter(a=>a.units>0).map(a=>({handle:a.profile.handle,units:a.units,value:a.units*mid(a),pnl:a.units*mid(a)-a.cost,realised:a.realised,div:a.div})),chart:document.querySelector('.capitalhistory svg').outerHTML,allocation:document.querySelector('.allocation-svg')?.outerHTML,log:s.log,dates:assets().map(a=>({h:a.profile.handle,bars:a.bars.length,fills:executionBars(a).length,activity:a.activity2026?.records.length||0}))})''');(Path('/tmp')/f'se090-{tag}.json').write_text(json.dumps(data)); print(tag,data['stats'],data['dates']);print('extrema',min(x['value'] for x in data['history']),max(x['value'] for x in data['history']),[x['value'] for x in data['history'][::30]])
  if not artist:
   p.evaluate("go('market');selected='9000011';view=s.accounts[selected].profile;range=0;renderDetail()")
   for kind in ['followers','reference','execution','activity']:
    p.evaluate(f"terminalChart='{kind}';renderDetail()")
    print(kind,p.locator('#detail svg').count(),p.locator('#detail .compact-history').inner_text()[:220]);p.locator('#detail').screenshot(path=f'/tmp/se090-{kind}.png')
   for w in [320,390,768,1200,1440]:
    p.set_viewport_size({'width':w,'height':960})
    for pg in ['market','feed','portfolio','about']:
     p.evaluate(f"go('{pg}')");assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(w,pg)
  p.close()
 print('errors',errors);assert not errors
 b.close()
