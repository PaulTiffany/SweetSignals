"""Generate a data figure from the three published coda times."""
from pathlib import Path
import json, math
ROOT=Path(__file__).resolve().parents[1]
calls=json.loads((ROOT/'results/signal.json').read_bytes())['dialogue']
s=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="302" viewBox="0 0 900 302" role="img" aria-label="Three measured groups of five pulses above the corresponding sugar window positions"><rect width="900" height="302" rx="18" fill="#0b2634"/>']
def text(x,y,a,col,size=18):
    s.append(f'<text x="{x}" y="{y}" fill="{col}" font-family="Georgia,serif" font-size="{size}" text-anchor="middle">{a}</text>')
def path(d,color,width=1,fill="none"):
    s.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"/>')
def circle(x,y,r,color):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{color}"/>')
text(450,34,"F I F T E E N   L A N T E R N S","#fff5d9",19)
path('M50 89H850','#45888c')
for k in range(6):
    xx=50+160*k
    path(f'M{xx} 85v8','#72a8a0')
    text(xx,114,str(k)+' s','#abd8ce',13)
for j,r in enumerate(calls):
    cx=159+j*291
    hue=['#ffd47d','#fe8f96','#ffd47d'][j]
    pts=[]
    for i in range(158):
        u=(i if i<79 else 157-i)-39
        a=abs(u)
        height=4+2*math.exp(-(a/3)**2)
        if i<79:v=height+15*math.exp(-((a-25)/14)**2)
        else:v=-height-8*math.exp(-((a-15)/12)**2)
        pts.append(f'{cx+3*u:.2f},{192-3*v:.2f}')
    path('M'+'L'.join(pts)+'Z',hue,1.4,'#143f4d')
    path(f'M{cx} 177v31',hue,3)
    for phase in r['phase']:
        t=r['onset']-calls[0]['onset']+phase*r['duration']
        a=50+160*t
        path(f'M{a:.2f} 86v-23',hue,2)
        circle(a,61,4.8,hue)
        for side in (-1,1):
            circle(cx+side*(6+28*phase)*3,192,6,hue)
    text(cx,259,['Apple','Red grape','Apple returns'][j],hue,21)
    text(cx,281,f"{r['duration']:.3f} s", '#bcded5',15)
s.append('</svg>')
(ROOT/'production/lanterns.svg').write_bytes(('\n'.join(s)+'\n').encode())
