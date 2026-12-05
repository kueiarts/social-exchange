from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit,unquote
from PIL import Image,ImageOps
import mimetypes,io
ROOT=Path(__file__).resolve().parent;SITE=ROOT/'site';BASE='https://public-preview.invalid/social-exchange/'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':960},device_scale_factor=2);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 def route(r):
  if not r.request.url.startswith(BASE):return r.abort()
  f=SITE/(unquote(urlsplit(r.request.url).path).removeprefix('/social-exchange/') or 'index.html')
  return r.fulfill(status=200,body=f.read_bytes(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f.is_file() else r.fulfill(status=404,body='Not found')
 p.route('**/*',route);p.set_content((SITE/'index.html').read_text().replace('<head>','<head><base href="'+BASE+'">',1));g=p.locator('.example-figures');g.wait_for();p.wait_for_function("Array.from(document.querySelectorAll('.example-figures img')).every(i=>i.complete && i.naturalWidth>0)")
 for w in [1440,1200,1024,801,800,390,320]:
  p.set_viewport_size({'width':w,'height':960});a,c=g.locator('figure').all();r=a.bounding_box();s=c.bounding_box();assert abs(r['width']-s['width'])<1;assert (abs(r['y']-s['y'])<1 and s['x']>r['x']) if w>800 else (s['y']>r['y'] and abs(r['x']-s['x'])<1);assert p.evaluate('document.documentElement.scrollWidth<=innerWidth');print(w,round(r['width']), 'pair' if w>800 else 'stack')
  if w in [1440,390]:
   im=Image.open(io.BytesIO(g.screenshot()));im=ImageOps.expand(im,border=144,fill='white');im.save(ROOT/'docs'/('example-figure-web.png' if w==1440 else 'example-figure-mobile.png'))
 assert not errors,errors;b.close()
