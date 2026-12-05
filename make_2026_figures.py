"""Build vector publication figures from the model replay JSON and the supplied device frame.
No generated raster charts. Device frame is the author's supplied transparent asset.
"""
from pathlib import Path
from PIL import Image
from xml.etree import ElementTree as ET
from html import escape
import json,base64,re,io,math
ROOT=Path(__file__).parent; DOC=ROOT/'docs'; NS='http://www.w3.org/2000/svg'; ET.register_namespace('',NS)
# The frame is a transparent original supplied by the author, retained unmodified.
frame=DOC/'macbook-frame.webp'
if not frame.exists(): raise SystemExit('Place the author-supplied frame in docs/macbook-frame.webp')
def uri(p):return 'data:image/'+('svg+xml' if p.suffix=='.svg' else p.suffix[1:])+';base64,'+base64.b64encode(p.read_bytes()).decode()
def txt(x,y,v,size=22,bold=False,mono=False,color='#171717',anchor='start'):
 return f'<text x="{x}" y="{y}" font-size="{size}" font-family="{"monospace" if mono else "Arial,Helvetica,sans-serif"}" font-weight="{600 if bold else 400}" fill="{color}" text-anchor="{anchor}">{escape(str(v))}</text>'
def rule(x1,y,x2):return f'<path d="M{x1} {y}H{x2}" stroke="#d6d6d6" fill="none"/>'
def val(n):return f'{n/100:,.2f}'
def svg(w,h,body,title):return f'<svg xmlns="{NS}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title><rect width="{w}" height="{h}" fill="white"/>{body}</svg>'
def chart(data,x,y,w,h):
 e=ET.fromstring(data['chart']);e.set('x',str(x));e.set('y',str(y));e.set('width',str(w));e.set('height',str(h));e.set('preserveAspectRatio','xMidYMid meet')
 for node in list(e):
  if node.tag.endswith('circle') and node.get('fill-opacity')=='0': e.remove(node)
  else: node.attrib.pop('tabindex',None)
 return ET.tostring(e,encoding='unicode')
def metrics(data,x,y,w):
 v=data['stats']; items=[('TOTAL RETURN',f"{v['ret']:+.2f}%"),('WIN RATE',f"{v['win']*100:.1f}%"),('INVESTMENT SCORE',f"{v['score']}/100"),('HOLDINGS',str(len(data['holdings'])))]
 return ''.join(txt(x+(i%2)*w/2,y+(i//2)*78,k,16,mono=True,color='#656565')+txt(x+(i%2)*w/2,y+32+(i//2)*78,v,30) for i,(k,v) in enumerate(items))
artist=json.loads(Path('/tmp/se090-artist.json').read_text());example=json.loads(Path('/tmp/se090-example.json').read_text());
# Frame is drawn last, over the interface. Its original alpha channel preserves notch and rounded corners.
body='<defs><clipPath id="screen"><rect x="239" y="157" width="1570" height="1015" rx="18"/></clipPath></defs><g clip-path="url(#screen)"><rect x="239" y="157" width="1570" height="1015" fill="white"/><rect x="239" y="157" width="1570" height="62" fill="#ededeb"/><rect x="239" y="219" width="1110" height="953" fill="#f8f8f6"/>'
body+=txt(267,202,'●  ●  ●',18,color='#888888')+txt(375,202,'PROFILE / INTERFACE RECONSTRUCTION',19,mono=True,color='#656565')+txt(1775,202,'SOCIAL EXCHANGE',19,mono=True,color='#656565',anchor='end')
body+='<path d="M302 219V1172 M1349 219V1172" stroke="#d6d6d6"/>'
for i,v in enumerate(['⌂','○','+','◇']):body+=txt(270,300+i*72,v,28,anchor='middle')
body+='<circle cx="413" cy="338" r="70" fill="#e2e5df"/>'+txt(413,352,'YK',39,True,color='#526d65',anchor='middle')
body+=txt(512,305,'@elizguei',37,True)+txt(512,350,'81 posts   ·   5,270 followers   ·   748 following',21)+txt(512,383,'BioArt · Speculative & Critical Design · New Media',19)+txt(512,416,'API SNAPSHOT / 05 DEC 2026',16,mono=True,color='#656565')+rule(332,460,1319)+txt(332,493,'ILLUSTRATIVE PUBLICATION TILES',16,mono=True,color='#656565')
for j,name in enumerate(['field-post-1','signal-post-3','moss-post-2','orbit-post-4','field-post-5','moss-post-5']):
 body+=f'<image href="{uri(ROOT/"site"/"demo-assets"/(name+".svg"))}" x="{332+j%3*329}" y="{518+j//3*296}" width="312" height="280" preserveAspectRatio="xMidYMid meet"/>'
body+=txt(1375,265,'Portfolio.',34,True)+txt(1375,294,'@elizguei / SIMULATED SC',17,mono=True,color='#656565')+rule(1375,320,1783)+txt(1390,353,'Exchange',17,color='#656565')+txt(1534,353,'Watchlist',17,color='#656565')+txt(1677,353,'Portfolio',17)+f'<path d="M1658 369H1783" stroke="#171717" stroke-width="2"/>'+rule(1375,383,1783)
body+=txt(1375,422,'Portfolio history',20)+txt(1375,473,val(artist['value'])+' SC',37,True)+txt(1375,506,f"{artist['stats']['ret']:+.2f}% since simulated entry",18,color='#526d65')+chart(artist,1364,530,425,284)+rule(1375,829,1783)+metrics(artist,1375,866,408)+rule(1375,1018,1783)+txt(1375,1050,'01 JAN – 05 DEC 2026',16,mono=True,color='#656565')+txt(1375,1076,'SCRIPTED MARKET / NO CASH VALUE',14,mono=True,color='#656565')+txt(1375,1110,'No historical Instagram data inferred.',15,color='#656565')+'</g>'
body+=f'<image href="{uri(frame)}" width="2048" height="1331"/>'+txt(1024,1375,'INTERFACE CONTEXT / OBSERVED PROFILE SNAPSHOT + SCRIPTED 2026 MARKET',22,mono=True,color='#656565',anchor='middle')
(DOC/'macbook-context.svg').write_text(svg(2048,1402,body,'Illustrative MacBook context: supplied device frame, artist profile snapshot and computed synthetic 2026 portfolio.'))
# Fig. C is a vector publication specimen of actual replay output, not an invented dashboard.
d=example; body=txt(36,34,'SOCIAL EXCHANGE / EXAMPLE',17,mono=True,color='#656565')+txt(1084,34,'2026 / PORTFOLIO STATEMENT',17,mono=True,color='#656565',anchor='end')+rule(36,48,1084)+txt(36,103,'Portfolio history.',42,True)+txt(36,150,val(d['value'])+' SC',39)+txt(1084,150,f"{d['stats']['ret']:+.2f}% TOTAL RETURN",20,mono=True,color='#526d65',anchor='end')+chart(d,20,162,1080,305)+rule(36,480,1084)
v=d['stats'];items=[('TOTAL RETURN',f"{v['ret']:+.2f}%"),('WIN RATE',f"{v['win']*100:.1f}%"),('INVESTMENT SCORE',f"{v['score']}/100"),('HOLDINGS',str(len(d['holdings'])))];body+=''.join(txt(36+i*267,513,k,16,mono=True,color='#656565')+txt(36+i*267,548,v,30) for i,(k,v) in enumerate(items))+rule(36,568,1084)+txt(36,606,'Investment allocation.',29,True)
colors=['#526d65','#a89a83','#67758b'];holdings=d['holdings'];total=sum(v['value'] for v in holdings);off=0
# Explicit arc paths: dash patterns can repeat unexpectedly in SVG/PDF renderers.
def ring_arc(cx,cy,r,start,frac):
 a=start*math.tau-math.pi/2;b=a+frac*math.tau
 def xy(t):return f'{cx+r*math.cos(t):.6f} {cy+r*math.sin(t):.6f}'
 if frac>=1-1e-10:return f'M {xy(a)} A {r} {r} 0 1 1 {xy(a+math.pi)} A {r} {r} 0 1 1 {xy(a)}'
 return f'M {xy(a)} A {r} {r} 0 {int(frac>.5)} 1 {xy(b)}'
for i,h in enumerate(holdings):
 frac=h['value']/total;body+=f'<path d="{ring_arc(150,732,78,off,frac)}" fill="none" stroke="{colors[i]}" stroke-width="35"/>';off+=frac
body+=txt(150,733,len(holdings),30,True,anchor='middle')+txt(150,758,'HOLDINGS',14,mono=True,color='#656565',anchor='middle')
for x,k in [(270,'ACCOUNT'),(645,'UNITS'),(770,'WEIGHT'),(927,'VALUE / SC'),(1084,'P/L / SC')]:body+=txt(x,649,k,15,mono=True,color='#656565',anchor='start' if x==270 else 'end')
for i,h in enumerate(holdings):
 y=692+51*i;body+=f'<rect x="270" y="{y-15}" width="13" height="13" fill="{colors[i]}"/>'+txt(294,y,'@'+h['handle'],22)+txt(645,y,h['units'],21,anchor='end')+txt(770,y,f"{100*h['value']/total:.1f}%",21,anchor='end')+txt(927,y,val(h['value']),21,anchor='end')+txt(1084,y,('+' if h['pnl']>0 else '')+val(h['pnl']),21,color='#526d65' if h['pnl']>=0 else '#a26358',anchor='end')+rule(270,y+17,1084)
body+=rule(36,844,1084)+txt(36,876,'2026 / DATA PROVENANCE',15,mono=True,color='#656565')+txt(36,904,'339 daily valuations · 01 Jan–05 Dec 2026 · synthetic scenario',20)+txt(36,930,'Allocation excludes available SC. Model outcomes, not historical Instagram data.',17,color='#656565')
(DOC/'example-portfolio.svg').write_text(svg(1120,950,body,'2026 synthetic portfolio specimen: model-generated closing values, returns and holdings.'))
print('Created SVG figures from calculated replay: ',val(d['value']),val(artist['value']))
# Fig. C / D share one editorial grid and the same calculated 2026 replay.
# The original combined specimen remains available for archival reference only.
W,H=760,570
left,right=24,736
head=lambda n,t: txt(left,28,'FIG. '+n+' / 2026 EXAMPLE',14,mono=True,color='#656565')+txt(right,28,t,14,mono=True,color='#656565',anchor='end')+rule(left,43,right)
c=head('C','PORTFOLIO HISTORY')+txt(left,86,'Portfolio history.',34,True)+txt(left,132,val(d['value'])+' SC',34)+txt(right,130,f"{v['ret']:+.2f}% TOTAL RETURN",17,mono=True,color='#526d65',anchor='end')
# Plot the actual 339 daily valuations; no synthetic interpolation or smoothing.
history=d['history']; values=[p['value']/100 for p in history]; lo=math.floor(min(values)/20)*20; hi=math.ceil(max(values)/20)*20
if hi==lo:hi=lo+20
x0,x1,y0,y1=83,729,185,391
from datetime import datetime
stamp=lambda s:datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
ts=[stamp(p['at']) for p in history]; x=lambda t:x0+(x1-x0)*(t-ts[0])/max(1,ts[-1]-ts[0]); y=lambda z:y1-(y1-y0)*(z-lo)/(hi-lo)
c+=txt(x0,166,'SC / UTC',13,mono=True,color='#656565')
step=(hi-lo)/4
for i in range(5):
 z=lo+i*step; yy=y(z); c+=rule(x0,yy,x1)+txt(x0-10,yy+5,f'{z:,.0f}',15,color='#656565',anchor='end')
c+='<polyline points="'+' '.join(f'{x(t):.2f},{y(z):.2f}' for t,z in zip(ts,values))+'" stroke="#526d65" stroke-width="2" fill="none" stroke-linejoin="round"/>'
for i in (0,len(history)-1):c+=f'<circle cx="{x(ts[i]):.2f}" cy="{y(values[i]):.2f}" r="3.5" fill="#526d65"/>'
for i in (0,84,168,252,len(history)-1):c+=txt(x(ts[i]),416,history[i]['date'][5:],14,mono=True,color='#656565',anchor='start' if i==0 else 'end' if i==len(history)-1 else 'middle')
c+=rule(left,438,right)
for i,(k,value) in enumerate(items):
 xx=left+i*180;c+=txt(xx,465,k,13,mono=True,color='#656565')+txt(xx,496,value,27)
c+=rule(left,515,right)+txt(left,541,'339 DAILY VALUATIONS / 01 JAN–05 DEC 2026',13,mono=True,color='#656565')+txt(left,560,'Synthetic market outcomes; not historical Instagram data.',15,color='#656565')
(DOC/'example-history.svg').write_text(svg(W,H,c,'Fig. C: daily simulated 2026 portfolio history and performance metrics.'))
b=head('D','INVESTMENT ALLOCATION')+txt(left,86,'Investment allocation.',34,True)+txt(left,123,val(total)+' SC',28)+txt(right,121,'INVESTED VALUE / EXCLUDES CASH',14,mono=True,color='#656565',anchor='end')
off=0
for i,h in enumerate(holdings):
 frac=h['value']/total;b+=f'<path d="{ring_arc(132,236,76,off,frac)}" fill="none" stroke="{colors[i]}" stroke-width="33"/>';off+=frac
b+=txt(132,238,len(holdings),32,True,anchor='middle')+txt(132,260,'HOLDINGS',13,mono=True,color='#656565',anchor='middle')
for i,h in enumerate(holdings):
 yy=182+i*57;b+=f'<rect x="267" y="{yy-15}" width="13" height="13" fill="{colors[i]}"/>'+txt(294,yy,'@'+h['handle'],21)+txt(right,yy,f"{100*h['value']/total:.1f}%",22,anchor='end')+rule(267,yy+18,right)
b+=rule(left,343,right)
for xx,k in [(left,'ACCOUNT'),(376,'UNITS'),(550,'VALUE / SC'),(right,'P/L / SC')]:b+=txt(xx,367,k,14,mono=True,color='#656565',anchor='start' if xx==left else 'end')
for i,h in enumerate(holdings):
 yy=401+i*39;b+=txt(left,yy,'@'+h['handle'],20)+txt(376,yy,h['units'],20,anchor='end')+txt(550,yy,val(h['value']),20,anchor='end')+txt(right,yy,('+' if h['pnl']>0 else '')+val(h['pnl']),20,color='#526d65' if h['pnl']>=0 else '#a26358',anchor='end')+rule(left,yy+12,right)
b+=rule(left,515,right)+txt(left,541,'MARKET MARK / 05 DEC 2026',13,mono=True,color='#656565')+txt(left,560,'P/L is unrealised; allocation excludes available SC.',15,color='#656565')
(DOC/'example-allocation.svg').write_text(svg(W,H,b,'Fig. D: computed investment weights, positions and unrealised profit or loss.'))
