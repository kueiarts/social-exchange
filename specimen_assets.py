"""Original deterministic SVGs, no third-party images or external fonts."""
from pathlib import Path
from math import sin,cos,pi
from random import Random

PALETTES={'field':('#e5e9df','#425c4f','#9eae94'), 'signal':('#e9e4db','#805c40','#beaa82'), 'moss':('#e3e5e9','#3f5369','#9aadc0'), 'orbit':('#eee3df','#875e59','#c1a19a'), 'private':('#e7e7e5','#555753','#a3a4a0'),'member':('#e9e9e7','#272927','#999b96')}
def svg(w,h,body):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{body}</svg>'
def circle(x,y,r,c,**kw):return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{c}" '+ ' '.join(f'{k.replace("_","-")}="{v}"' for k,v in kw.items())+'/>'
def generate_specimens(out):
 out=Path(out);out.mkdir(exist_ok=True)
 for k,(bg,ink,mid) in PALETTES.items():
  # Profile identities: individual fields, not reused post thumbnails.
  mark={'field':f'<path d="M25 75V25H75M38 75V38H75M51 75V51H75" fill="none" stroke="{bg}" stroke-width="4"/>', 'signal':f'<path d="M23 38H77M23 50H62M23 62H48" stroke="{bg}" stroke-width="5"/>', 'moss':''.join(circle(x,y,5,bg) for x,y in [(35,35),(55,30),(65,49),(46,52),(34,68),(60,70)]),'orbit':f'<ellipse cx="50" cy="50" rx="29" ry="16" transform="rotate(-38 50 50)" fill="none" stroke="{bg}" stroke-width="3"/>'+circle(50,50,6,bg),'private':f'<rect x="33" y="42" width="34" height="29" rx="2" fill="none" stroke="{bg}" stroke-width="3"/><path d="M40 42V34a10 10 0 0 1 20 0V42" fill="none" stroke="{bg}" stroke-width="3"/>','member':f'<path d="M25 75L50 25L75 75M36 54H64" fill="none" stroke="{bg}" stroke-width="3"/>'}[k]
  (out/f'{k}-avatar.svg').write_text(svg(100,100,f'<rect width="100" height="100" fill="{ink}"/>'+mark))
  if k in ('member','private'):continue
  for v in range(1,6):
   rng=Random(100*v+list(PALETTES).index(k));body=f'<rect width="480" height="360" fill="{bg}"/>'
   if k=='field':
    # Structural striations: changing amplitude, direction, and spacing.
    for i in range(23):
     pts=' '.join(f'{x},{45+i*11+20*sin(x/(28+v*9)+i*.20+v):.2f}' for x in range(25,457,5))
     body+=f'<polyline points="{pts}" fill="none" stroke="{ink}" stroke-width="{.65+v*.14}" opacity="{.52+i/60:.2f}"/>'
   elif k=='signal':
    # Signal spectra and raster partitions.
    for i in range(32):
     x=24+i*13.5; h=20+abs(sin(i*.31+v)*cos(i*.12-v))*220
     body+=f'<rect x="{x:.2f}" y="{300-h:.2f}" width="{5+v}" height="{h:.2f}" fill="{ink if i%3 else mid}" opacity="{.48+.42*rng.random():.2f}"/>'
    body+=f'<path d="M24 300H456" stroke="{ink}" stroke-width="1"/>'
   elif k=='moss':
    # Layered cellular aggregates in different distributions.
    for i in range(145):
     a=rng.random()*2*pi;r=(rng.random()**.64)*(105+v*6);x=240+r*cos(a)*1.37;y=172+r*sin(a)*.79
     body+=circle(x,y,2+rng.random()*(3+v*1.1),ink if i%3 else mid,opacity=f'{.2+rng.random()*.52:.2f}')
   else:
    # Orbital envelopes, off-centre intersections and moving phase.
    for i in range(13):
     body+=f'<ellipse cx="{240+10*sin(i+v):.2f}" cy="{168+9*cos(i+v):.2f}" rx="{78+i*8}" ry="{25+i*5}" transform="rotate({v*17+i*8-42} 240 168)" fill="none" stroke="{ink}" stroke-width="1.15" opacity="{.4+i*.04:.2f}"/>'
    body+=circle(240+90*cos(v),168+80*sin(v),8,ink)
   body+=f'<path d="M24 324H456" stroke="{ink}" stroke-width=".7"/><text x="24" y="343" fill="{ink}" font-family="monospace" font-size="11">{k.upper()} / SPECIMEN {v:02}</text><text x="456" y="343" text-anchor="end" fill="{ink}" font-family="monospace" font-size="10">SYNTHETIC</text>'
   (out/f'{k}-post-{v}.svg').write_text(svg(480,360,body))
