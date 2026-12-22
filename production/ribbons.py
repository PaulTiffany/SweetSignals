"""Draw the 25 meetings and a matching paper model from the public timing record."""
from pathlib import Path
import json
root=Path(__file__).resolve().parent
rows=json.loads((root.parent/"results/signal.json").read_bytes())["dialogue"]
a,b=[row["phase"] for row in rows[:2]]
assert all(len(r)==5 and r[0]==0 and r[-1]==1 and sorted(r)==r for r in [a,b])
pairs=sorted(((u+v)/2,(u-v)/2,i,j) for i,u in enumerate(a) for j,v in enumerate(b))
mean=sum(p[0] for p in pairs)/len(pairs)
assert sum(p[0]==.5 for p in pairs)==2
for sign,expected in ((1,a),(-1,b)):
    projection=sorted(t+sign*x for t,x,_,_ in pairs)
    assert all(abs(u-expected[i//5])<1e-12 for i,u in enumerate(projection))
daughter=[(l[0]+r[0])/2 for l in pairs for r in pairs]
variance=sum((p[0]-mean)**2 for p in pairs)/25
assert abs(sum((q-mean)**2 for q in daughter)/625-variance/2)<1e-12
def emit(name,parts):
    (root/"art"/(name+".svg")).write_bytes(("\n".join(parts)+"\n</svg>\n").encode())
gold="#ffd393"
mint="#82e4d4"
def label(x,y,size,txt,col=gold,font="Georgia,serif",anchor="middle"):
    return f'<text x="{x}" y="{y}" font-family="{font}" fill="{col}" font-size="{size}" text-anchor="{anchor}">{txt}</text>'
# Both coordinates have a range of one. One family descends to the left, one to the right.
s=['''<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc" width="960" height="664" viewBox="0 0 960 664">
<title id="title">A duet for two ribbons</title>
<desc id="desc">Time runs down the page. Each of five gold paths meets each of five green ones. The first and last notes meet in pairs on opposite edges at nine seconds.</desc>
<defs>
<radialGradient id="ocean"><stop stop-color="#21405b"/><stop offset="1" stop-color="#0a142c"/></radialGradient>
<radialGradient id="bloom"><stop stop-color="#fff6d1"/><stop offset=".2" stop-color="#ffc763" stop-opacity=".63"/><stop offset="1" stop-color="#ffac56" stop-opacity="0"/></radialGradient>
<path id="spark" d="M0-16 Q1-2 12 0 Q1 1 0 16 Q-1 1-12 0 Q-1-1 0-16" fill="#fff6cf"/>
<style>
@keyframes echo {0%{opacity:1} 6%,100%{opacity:0}}
@keyframes fall {0%{transform:translateY(0);opacity:0} 1%,88%{opacity:1} 90%,100%{transform:translateY(480px);opacity:0}}
.hot,.line {opacity:0}
@media(prefers-reduced-motion:no-preference){.hot{animation:echo 20s linear infinite}.line{animation:fall 20s linear infinite}}
</style>
</defs>
<rect width="960" height="664" rx="24" fill="url(#ocean)"/>
<rect x="12" y="12" width="936" height="640" rx="18" fill="none" stroke="#ffd292" opacity=".42"/>''']
for j in range(200):
    x=24+(j*951.371)%909
    y=29+(j*337.736)%608
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{.6+(j%8)*.13:.2f}" fill="#f6e0a7" opacity=".35"/>')
s.extend([label(480,55,32,"Five taps each. Twenty-five duets.","#fff4d8"),
          label(480,628,28,"Cinnamon    ×    Vanilla",gold),
          label(146,292,30,"−½",gold),label(814,292,30,"+½",gold)])
for i in range(19):
    y=92+i*480/18
    for x in (90,870):
        s.append(f'<path stroke="#b4cdd9" d="M{x-5} {y:.3f}h10" opacity=".4"/>')
    if i%9==0:
        s.append(label(85,round(y)+9,26,str(i)+" s",gold if i==9 else "#c5d7e2"))
        s.append(f'<path stroke="#ffd392" stroke-dasharray="4 9" d="M122 {y:.1f}h716" opacity=".5"/>')
for k,(r,c) in enumerate(((a,gold),(b,mint))):
    for u in r:
        def x(t): return 480+668*(u-t)*(1-2*k)
        bottom=(u+1)/2
        s.append(f'<path stroke="{c}" stroke-width="3.4" opacity=".79" d="M{x(u/2):.3f} {92+240*u:.3f}L{x(bottom):.3f} {92+480*bottom:.3f}"/>')
s.append('<path class="line" d="M115 92H845" stroke="#fff7cb" stroke-width="2"/>')
for t,x,i,j in pairs:
    px,py=480+668*x,92+480*t
    s.append(f'<g transform="translate({px:.4f} {py:.4f})"><circle r="18" fill="url(#bloom)"/><circle r="6" fill="#fffde4" stroke="#ffcb70" stroke-width="1.6"/>')
    if t==.5:s.append('<circle r="23" fill="none" stroke="#fff2bf" stroke-width="2"/><use href="#spark"/>')
    s.append(f'<g class="hot" style="animation-delay:{18*t:.6f}s"><circle r="65" fill="url(#bloom)"/><use href="#spark" transform="scale(2)"/></g></g>')
emit("duet",s)
s=['''<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc" width="175mm" height="77mm" viewBox="0 0 175 77">
<title id="title">Cinnamon and Vanilla · two ribbons at actual size</title>
<desc id="desc">Two 165 by 24 millimeter masks with five pinhole targets each. The first runs forwards. The second is reversed. A separate bar measures 50 millimeters.</desc>''']
for j,r in enumerate([a,b]):
    y=4+j*29
    s.append(f'<g transform="translate(5 {y})"><rect width="165" height="24" fill="{["#612331","#124448"][j]}"/>')
    s.append(label(5,6.5,4.3,["Cinnamon","Vanilla"][j],"#fff5ce",anchor="start"))
    s.append(label(160,20,3.9,["hold still","slide right →"][j],"#fff5ce",anchor="end"))
    s.append('<path d="M55 0v4 M110 0v4 M55 24v-4 M110 24v-4" stroke="#fff7d0" stroke-width=".4"/>')
    for u in r:
        s.append(f'<circle cx="{55+55*(1-u if j else u):.5f}" cy="12" r=".7" fill="white"/>')
    s.append("</g>")
s.extend(['<path stroke="#0a142c" stroke-width=".38" d="M5 67h50M5 65v4M55 65v4"/>',label(30,74,3.7,"50 mm","#14223b"),
         label(170,69,4,"Once Around the Island   ·   Sweet Signals","#222232",anchor="end")])
emit("ribbons",s)
print(f"{len(pairs)} meetings. Mean {mean:.9f}. Beam at {136.84+(0.5-mean)*5.36:.6f} seconds.")
