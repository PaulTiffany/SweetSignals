"""Build the README illustrations from public evidence. See production/ART.md."""
from pathlib import Path
from math import sin,cos,pi,exp
import random, sys, csv, json
from html import escape


HERE=Path(__file__).resolve().parent
OUT=HERE/'art'
OUT.mkdir(exist_ok=True)
data=HERE.parent/'results'
sig=json.loads((data/'signal.json').read_bytes())
events=list(csv.DictReader((HERE/'cues.csv').read_text().splitlines()))
rnd=random.Random(1112026)
def write(name,src):
    (OUT/(name+'.svg')).write_bytes((src.strip()+'\n').encode())
def document(w,h,title,desc,content):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>
{content}
</svg>'''
def gradient(name,colors,radial=False,xy='x2="0" y2="1"'):
    g='radialGradient' if radial else 'linearGradient'
    return f'<{g} id="{name}" {"" if radial else xy}>'+''.join(f'<stop offset="{o}" stop-color="#{cl}" stop-opacity="{a}"/>' for o,cl,a in colors)+f'</{g}>'
def lg(name,*colors):
    return gradient(name,[(round(i/(len(colors)-1),3),v,1) for i,v in enumerate(colors)])
def glow(name,c):
    return gradient(name,[(0,c,1),(.19,c,.55),(.53,c,.14),(1,c,0)],True)
def circle(x,y,r,c,a=1):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" opacity="{a:.2f}"/>'
def use(key,x,y,k=1,attrs=""):
    return f'<use xlink:href="#{key}" transform="translate({x:.1f} {y:.1f}) scale({k:.3f})" {attrs}/>'
def p(d,fill='none',s='none',w=1,a=1):
    return f'<path d="{d}" fill="{fill}" stroke="{s}" stroke-width="{w}" opacity="{a:.2f}"/>'
def label(x,y,t,size,color='#fff2ca',anchor='middle',weight=600,tracking=0):
    return f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{tracking}" fill="{color}">{escape(t)}</text>'
def pts(xy):
    return 'M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in xy)
def word(text,italic,weight):
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    font=TTFont(Path(sys.argv[1])/('italic.ttf' if italic else 'roman.ttf'))
    instantiateVariableFont(font,{'opsz':95,'wght':weight,'SOFT':74,'WONK':1},inplace=True)
    glyphs=font.getGlyphSet()
    cmap=font.getBestCmap()
    pen=SVGPathPen(glyphs,ntos=lambda n:f'{n:.1f}'.rstrip('0').rstrip('.'))
    x=0
    for ch in text:
        g=glyphs[cmap[ord(ch)]]
        scale=160/font['head'].unitsPerEm
        g.draw(TransformPen(pen,(scale,0,0,-scale,x,0)))
        x+=g.width*scale-3
    return pen.getCommands(),x
def title():
    a,w=word('Sweet',False,715)
    b,v=word('Signals',True,660)
    k=978/(w+v+36)
    left=700-k*(w+v+36)/2
    shape=f'<path d="{a}"/><path transform="translate({w+36:.1f} 0)" d="{b}"/>'
    return f'''<g transform="translate({left:.1f},218) scale({k:.4f})" stroke-linejoin="round">
<defs><g id="letters">{shape}</g></defs>
<use xlink:href="#letters" transform="translate(0 6)" fill="#0b1736" stroke="#0b1736" stroke-width="9" opacity=".72"/>
<use xlink:href="#letters" transform="translate(0 4)" fill="#ab5533" stroke="#bb7443" stroke-width="2"/>
<use xlink:href="#letters" fill="url(#type)" stroke="none"/></g>'''
def fir(x,y,h,dark,snow):
    out=[f'<g transform="translate({x:.1f} {y:.1f}) scale({h/100:.2f})">',p("M-2 0H2V-83H-2Z",dark)]
    for j in range(5):
        y0=-100+j*14
        r=9+j*3.6
        out.append(f'<g transform="translate(0 {y0}) scale({r/18:.2f} 1)">')
        out.append(p('M0 0Q-3 16-21 33L-9 32L-12 36L-3 33L2 37L10 34L18 35L14 32L22 33Q6 16 0 0',dark))
        out.append(p('M0 0Q-4 18-21 33Q-11 31-4 23L-5 28L2 19Q7 25 15 26Q4 15 0 0',snow))
        out.append('</g>')
    return ''.join(out)+'</g>'
def build_header():
    fixed='''<path id="star" d="M0-14Q1-2 10 0Q1 1 0 14Q-1 1-10 0Q-1-1 0-14" fill="#fff4c7"/>
<path id="flake" d="M0-7V7M-6-3.5L6 3.5M6-3.5L-6 3.5" stroke="#fae6ac" stroke-width="1.3"/>
<clipPath id="round"><rect width="1400" height="570" rx="24"/></clipPath>
<linearGradient id="type" x2="0" y2="1"><stop stop-color="#fffce3"/><stop offset=".56" stop-color="#ffeba6"/><stop offset="1" stop-color="#ffbd68"/></linearGradient>'''
    glowdefs=glow('halo','ffc859')+glow('aqua','38f9db')+glow('peach','ff9475')+glow('night','061732')
    defs=fixed+glowdefs+lg('heaven','06102e','102457','205181','cb7891','ffbe89')+lg('ocean','254b75','103864','062c49','04182f')+lg('stone','ffe5cc','bdadc4')+lg('blush','ff775b','b42a48')+lg('coast','182e55','101933')
    defs+=gradient('haze',[(0,'5cffe2',0),(.48,'4dffdc',.34),(.83,'65ffcb',.58),(1,'eaffdf',0)])
    defs+=gradient('beam',[(0,'ffba63',.5),(1,'fff0a6',0)],False,'x2="1" y2="0"')
    s=[f'<defs>{defs}</defs><g clip-path="url(#round)">', '<rect width="1400" height="400" fill="url(#heaven)"/>']
    # Curtains of aurora. Short and long folds share a horizon.
    for side in [0,1]:
        s.append(f'<g transform="translate({side*1400} 0) scale({1-2*side} 1)">')
        for j in range(130):
            x=j*5
            y=105+108*sin(x/185+side*.4)+31*cos(x/53+side)-x*.08
            h=255+95*cos(x/82)+rnd.uniform(-14,14)
            opacity=(1-j/135)**1.3*rnd.uniform(.32,.86)
            d=f'M{x-68} {y-h:.0f}q80 120 68 {h:.0f}l11 0q22 -120 -60 {-h:.0f}Z'
            s.append(p(d,'url(#haze)',a=opacity))
        s.append('</g>')
    s.append('<ellipse cx="700" cy="162" rx="658" ry="310" fill="url(#night)" opacity=".89"/>')
    for i in range(188):
        x,y=rnd.randrange(1400),rnd.randrange(342)
        if 489<x<910 and 41<y<74:y-=32
        r=rnd.choice([.65,1.1,1.4,1.8,2.3])
        s.append(circle(x,y,r,'#ffe7c4',rnd.uniform(.25,.9)))
    for i,(x,y,k) in enumerate([(83,103,.9),(200,57,.5),(327,77,.66),(531,265,.56),(912,76,.54),(1164,254,.9),(1281,205,.52),(1343,69,.72),(973,241,.6),(43,324,.55),(472,64,.47),(1104,39,.42),(1222,201,.63),(256,262,.6)]):
        s+=[circle(x,y,28*k,'url(#halo)',.5),use('star',x,y,k)]
    s.extend([circle(1269,102,92,'url(#halo)',.42),p("M1297 127A44 44 0 1 1 1254 60A42 42 0 0 0 1297 127","#fff0ae")])
    # Three snow-covered ranges.
    for z in range(3):
        top=[]
        for x in range(-40,1441,24):
            y=298+z*23+32*sin(x/254-.62)-21*cos(x/111+z*.8)+rnd.randrange(-19,17)
            top.append((x,min(y,373)))
        s.append(p(pts(top)+'L1450 395H-50Z',['#7e7da5','#4b6192','#253f72'][z]))
        for j in range(1,len(top)-1):
            x,y=top[j]
            if top[j-1][1]>y and top[j+1][1]>y:
                d=pts([top[j-1],top[j],top[j+1],(x+7,y+14),(x+3,y+10),(x-2,y+19),(x-7,y+11)])
                s.append(p(d+'Z',['#fdd7c4','#d4bfd3','#95aacc'][z]))
    s+=['<rect y="378" width="1400" height="200" fill="url(#ocean)"/>',p('M0 378H1400',s='#ffd192',w=2,a=.72)]
    for x,y,k in [(0,389,1),(1400,388,-1)]:
        s.append(f'<g transform="translate({x} {y}) scale({k} 1)">')
        s.append(p('M0-50L77-44L196-23L224-29L307-11L369-5L391 1H0Z','#142b55'))
        for i in range(34):
            b=rnd.randrange(0,350)
            s.append(fir(b,-47+b*.135,rnd.uniform(18,95)*(1-b/390), '#182e56','#6186a0'))
        s.append('</g>')
    for j in range(160):
        x=rnd.randrange(1400)
        y=rnd.randrange(382,570)
        s.append(p(f'M{x} {y}q{rnd.randint(8,21)} -3 {rnd.randint(25,103)} 0','none',rnd.choice(['#5ce4df','#8bafe0','#c4a4df']),rnd.choice([.8,1.2,2]),rnd.uniform(.06,.36)))
    for j in range(34):
        y=384+4.1*j
        x=534+rnd.uniform(-55,55)
        r=rnd.uniform(6,58)
        s.append(p(f'M{x-r:.0f} {y:.0f}q{r:.0f} -3 {2*r:.0f} 0','none','#ffbc7a',rnd.choice([1,2.4]),.6*(1-j/40)))
    s.append(p('M574 440Q733 437 881 466T1168 452T1440 463V580H-20V455Q169 499 352 464T574 440','#092641',a=.65))
    s.append(p('M140 225L717 303L677 348L140 238Z','url(#beam)'))
    s.append(p('M-10 376L100 356L175 349L208 363L244 372L281 402L86 420L-4 426Z','url(#coast)'))
    s.append(p('M-10 376L100 356L175 349L208 363L244 372L259 386L189 372L165 378L127 371L78 387L24 381Z','#c1d9eb'))
    s.append(lighthouse())
    s.append(title())
    s.append(label(700,63,'THE  SUGAR  SINGULARITY',20,'#ffdfab',tracking=6).replace('y="63"','y="66"'))
    s.append(p('M370 59H473M927 59H1030','none','#f1c18a',1.4))
    s.append(whales())
    s.append(score())
    s.append('</g>')
    write('sweet-signals',document(1400,570,'Sweet Signals','A candy-striped lighthouse, two whales and fifteen lights above a winter sea. Each group of five comes from a measured coda.', ''.join(s)))
def lighthouse():
    return '''<g transform="translate(138 225)">
<path d="M-24 21H22L37 138Q0 144-36 138Z" fill="url(#stone)"/>
<path fill="url(#blush)" d="M-26 39L24 27L27 52L-29 66ZM-31 92L30 76L33 101L-34 119Z"/>
<path fill="#0a1c46" opacity=".36" d="M-24 21H-2L-15 141L-36 138Z"/>
<path fill="#121e3f" d="M-36 10H36L30 22L21 27H-22L-31 22ZM-41 5H41V14H-41ZM-27 143V119Q-18 104-9 119V143Z"/>
<path d="M-16 64v13M8 83V95M12 47V37" stroke="#1e2e55" stroke-width="7" stroke-linecap="round"/>
<path d="M-18 64v10M6 82V92M10 47V37" stroke="#ffe6a0" stroke-width="3" stroke-linecap="round"/>
<circle cy="-9" r="99" fill="url(#halo)" opacity=".85"/>
<path d="M-24 5V-29H24V5Z" fill="#ffc066" stroke="#142540" stroke-width="4"/>
<path d="M-11-27V6M11-27V6M-38 6V-5H38V6" stroke="#333250" fill="none" stroke-width="3"/>
<path d="M-33-27Q-19-43 0-50Q19-43 33-27Z" fill="#c34648"/>
<path d="M-34-27Q-15-46 0-50Q7-49 23-34L4-37L-11-30L-19-33Z" fill="#fff1d1"/>
<path d="M-32-26H32M0-46V-68" stroke="#132443" stroke-width="5" stroke-linecap="round"/>
<path d="M1-68Q12-76 28-70L20-64L28-57Q19-61 1-56Z" fill="#fc5b51"/>
<circle cy="-10" r="46" fill="url(#halo)"/>
<use xlink:href="#star" transform="translate(0 -11) scale(1.7)"/>
</g>'''
def whales():
    # The calf's scarf, fluke and flipper stay separate in silhouette.
    a='''<defs>
<linearGradient id="skin" x1="0" y1="0" x2=".13" y2="1"><stop stop-color="#60e0dc"/><stop offset=".25" stop-color="#2a9aaf"/><stop offset=".7" stop-color="#2467a3"/><stop offset="1" stop-color="#183561"/></linearGradient>
<g id="whale">
<path d="M125 18Q180 30 169 49Q163 56 122 36" fill="#0f456d"/>
<path d="M4 10C-8 -38 44 -75 124 -47C150 -40 173 -18 202 -15Q224 -17 229 -27Q248 -22 252 -7C278 0 304 3 321 -18Q330 -29 333 -45Q313 -68 284 -62Q318 -86 341 -58Q364 -85 398 -70Q367 -66 347 -36C337 14 267 49 162 56C62 69 6 55 4 10Z" fill="url(#skin)" stroke="#092642" stroke-width="3"/>
<path d="M5 14C12 47 67 48 106 41Q187 56 272 31Q217 63 111 61C42 62 8 46 5 14Z" fill="#afdad4"/>
<path d="M12 20Q27 36 61 27" stroke="#132d4a" fill="none" stroke-width="3" stroke-linecap="round"/>
<path d="M14-19Q28-52 85-53Q115-52 136-40Q62-61 14-19M302-68Q324-75 341-58Q321-70 302-68Z" fill="#b5fff5"/>
<ellipse cx="98" cy="19" rx="14" ry="7" fill="#ed9294" opacity=".84"/>
<circle cx="83" cy="6" r="9" fill="#052238"/><circle cx="80" cy="3" r="3.25" fill="#fff9d9"/>
<path d="M143 26Q166 64 196 69Q218 65 190 49Q171 36 168 25" fill="#1c5187" stroke="#08274c" stroke-width="2"/>
<path d="M150 33Q188 69 199 65Q163 49 162 30" fill="#45b5c5"/>
<g fill="#aaffee"><circle cx="189" cy="4" r="4.5"/><circle cx="207" cy="8" r="4"/><circle cx="225" cy="11" r="3.75"/><circle cx="243" cy="13" r="3.5"/><circle cx="261" cy="13" r="3"/></g>
</g></defs>
<g transform="translate(874 443) rotate(-7)">
<use xlink:href="#whale"/>
</g>
<g transform="translate(615 479) scale(.61) rotate(-12)">
<use xlink:href="#whale"/>
<path d="M147 -32Q193 -74 254 -57T346 -63Q315 -21 257 -30Q202 -47 162 -10" fill="url(#blush)" stroke="#742337" stroke-width="3"/>
<path d="M285-50L280-28M306-50L301-33" stroke="#ffe2a2" stroke-width="7"/>
<path d="M128-45Q148-57 168-25Q164 39 130 65Q109 70 96 58Q138 4 128-45Z" fill="url(#blush)" stroke="#8e2b42" stroke-width="3"/>
<path d="M141-41Q149 2 110 61" fill="none" stroke="#ffd591" stroke-width="5"/>
</g>'''
    s=[a]
    for i in range(36):
        x=rnd.randint(600,1300)
        y=538-.09*(x-680)+rnd.uniform(-23,18)
        s.append(p(f'M{x} {y:.1f}q17 -3 43 -1','none','#69cabc',1.7,rnd.uniform(.1,.49)))
    for x,y,f in [(563,490,1.15),(592,444,.5),(1304,324,.9),(1007,500,.6),(435,412,.45),(119,481,.42),(551,519,.7)]:
        s.append(use('star',x,y,f))
    return ''.join(s)
def score():
    at=[float(e['feature_s'])-float(events[0]['feature_s']) for e in events]
    duration=at[-1]+2.4
    def xy(t):
        return 264+931*t/at[-1],298+21*sin(2*pi*t/at[-1]-.65)+7*sin(3*pi*t/at[-1])
    s=[p(pts([xy(i*at[-1]/150) for i in range(151)]),'none','#fff1b5',1.7,.64)]
    css=['<style>@media (prefers-reduced-motion:no-preference){']
    for j,t in enumerate(at):
        x,y=xy(t)
        hue='#ffac99' if j//5==1 else '#fff3ae'
        r=('peach' if j//5==1 else 'halo')
        s+=[circle(x,y,25,'url(#'+r+')',.85),circle(x,y,7.4,'#172344'),circle(x,y,5.5,hue)]
        k=100*(1.0+t)/duration
        css.append(f'@keyframes n{j}{{0%,{k-1.45:.4f}%,{k+2.1:.4f}%,100%{{opacity:0}}{k:.4f}%{{opacity:1}}}}#n{j}{{animation:n{j} {duration:.6f}s linear infinite}}')
        s.append(f'<g id="n{j}" opacity="0">'+circle(x,y,54,'url(#'+r+')')+use('star',x,y,1.55)+'</g>')
    return ''.join(css)+'}</style>'+''.join(s)

# The plate and error chart use the published data too.
def plate():
    defs=lg('cloth','0c333a','0a212c')+lg('rim','ffeab3','b7793f','efc378')+lg('ivory','fffef4','f7e9c6','fffaeb')
    defs+=lg('dish','416c6b','174347','205055','376360')
    defs+=lg('gold','ffe587','fdba30','cd6717','853413')+lg('ruby','ff9290','e94366','b71f4c','780d38')
    defs+=lg('goldHole','bd4905','f7ac10','ffe580')+lg('rubyHole','7e0d25','d3224c','ff8c82')
    defs+=glow('frost','fff5c5')
    defs+='<path id="leaf" d="M0 0 Q-8 -10 0 -20 Q8 -10 0 0Z" fill="#c9b679"/>'
    xstep=3.38
    line=[]
    for j in range(314):
        x=(j if j<157 else 313-j)/2-39
        a=abs(x)
        height=4+2*exp(-(a/3)**2)
        h=(height+15*exp(-((a-25)/14)**2)) if j<157 else -(height+8*exp(-((a-15)/12)**2))
        line.append((x*xstep,-h*xstep))
    defs+=f'<path id="wing" d="{pts(line)}Z" stroke-linejoin="round"/>'
    s=[f'<defs>{defs}</defs><rect width="1140" height="409" rx="20" fill="url(#cloth)"/>']
    rand=random.Random(2026)
    for j in range(170):
        x=rand.randrange(1140)
        y=rand.randrange(409)
        s.append(circle(x,y,rand.uniform(.6,1.4),'#debb76',rand.uniform(.1,.7)))
    for i,r in enumerate(sig['dialogue']):
        hue='ruby' if i==1 else 'gold'
        s.append(f'<g transform="translate({190+380*i} 173)">')
        for y,radius,col in [(8,161,'#091b22'),(0,161,'url(#rim)'),(0,158,'#0e3039'),(0,153,'#ab855a'),(0,152,'url(#dish)'),(0,143,'#bfa36b'),(0,142,'#0c3941'),(0,137,'#16434a')]:
            s.append(circle(0,y,radius,col))
        ornament=[]
        for j in range(48):
            a=2*pi*j/48
            ornament.append(circle(148*cos(a),148*sin(a),1.45,'#cfbf86',.92))
        for y,flip in [(-89,-1),(89,1)]:
            ornament.append(f'<g transform="translate(0 {y}) scale(1 {flip})">')
            for m in [-1,1]:
                ornament.append(f'<g transform="scale({m} 1)">')
                ornament.append(p('M0 22q35 1 60-17','none','#ddbe7b',1.4))
                for j in range(4):
                    ornament.append(f'<use xlink:href="#leaf" transform="translate({14*j+10} {22-j*j*1.33}) rotate({24-j*5}) scale(.64)"/>')
                    ornament.append(circle(14*j+13,27-j*j*1.4,2.6,'#ffc477' if j%2 else '#f16a58'))
                ornament.append('</g>')
            ornament.append(p('M0-10Q2 1 12 3Q2 4 0 16Q-2 4-12 3Q-2 1 0-10Z','#ffe9ae')+'</g>')
        s+=ornament
        s.append('<g transform="translate(0 8)">')
        for dy,col in [(15,'#052a31'),(10,'url(#'+hue+')'),(4,'#dfb071'),(0,'url(#ivory)')]:
            s.append(f'<use xlink:href="#wing" y="{dy}" fill="{col}" stroke="{("#fffae7" if dy==0 else "#73472d")}" stroke-width="1.3"/>')
        for _ in range(78):
            x=rand.uniform(-121,121)
            a=abs(x)/xstep
            y=rand.uniform(-8-36*exp(-((a-25)/14)**2),8+18*exp(-((a-15)/12)**2))
            s.append(circle(x,y,rand.uniform(.4,1.25),'#d79945',rand.uniform(.22,.48)))
        for phase in r['phase']:
            for sign in (-1,1):
                x=sign*(6+28*phase)*xstep
                s+=[circle(x,.9,8.1,'#fffefa'),circle(x,0,2*xstep,'url(#'+hue+'Hole)'),circle(x-1.9,-1.8,1.45,'#ffffce',.85)]
        s.append('</g></g>')
        s.append(label(190+380*i,381,['Apple','Red grape','Apple'][i],34,'#ffe2a7',tracking=.2))
    write('lanterns',document(1140,409,'Fifteen Lanterns','Serving illustration. Each fruit gel butterfly carries one five-click coda mirrored left to right. The two apple patterns differ by less than a millimeter.', ''.join(s)))

def section():
    s=['<defs>',lg('paper','fff9e9','ffe9cc'),lg('gel','d86421','ffb834','e6761c'),lg('steel','0f3a53','296681'),'</defs>']
    s+=['<rect width="1040" height="318" rx="20" fill="url(#paper)"/>']
    xs=sig['x_mm']
    center=159
    def surface(i):
        h=sig['web_mm'][i]
        y=46
        b=(3.6-h)*y/2
        a=(xs[i]-xs[0])*28+128
        return f'H{a-76.44:.2f}c35.84 0 0 {b:.3f} 35.84 {b:.3f}h81.2c35.84 0 0 {-b:.3f} 35.84 {-b:.3f}'
    face='M0 -82.8'+''.join(surface(j) for j in range(5))+'H1040V-104H0Z'
    s.append(f'<g transform="translate(0 {center})"><rect y="-87" width="1040" height="174" fill="url(#gel)"/>')
    for sign in [-1,1]:
        s.append(f'<g transform="scale(1 {sign})">'+p(face,'url(#steel)','#ffe6a9',2.5)+'</g>')
    for i,x in enumerate(xs):
        a=(x-xs[0])*28+128
        h=sig['web_mm'][i]*23
        s.append(p(f'M{a} {-h:.2f}V{h:.2f}m-9 0h18M{a-9} {-h:.2f}h18','none','#512219',3.2))
        s.append(label(a,-119,'0'+str(i+1),30,'#123947',tracking=1))
        s.append(label(a,141,f"{h/23:.2f} mm",32,'#123947'))
    s.append('</g>')
    write('cross-section',document(1040,318,'Five thicknesses in one wing','Diagram, vertically exaggerated. Two press faces leave webs of 0.60, 1.20, 1.75, 2.20 and 2.60 millimeters.', ''.join(s)))

def chart():
    stats=json.loads((data/'SS-03/results.json').read_bytes())['scores']['rhythm_pp']
    s=['<rect width="1080" height="408" rx="20" fill="#0d2939"/>']
    x=lambda v:round(564+1120*v,2)
    for i in (-.3,-.15,0,.15,.3):
        a=x(i)
        s.append(p(f'M{a} 148V203M{a} 282V337',s='#fff3ce' if i==0 else '#366074',w=2.1 if i==0 else 1))
        s.append(label(a,378,f'{i:+.2f}'.replace('-','−') if i else '0',29,'#c4dfe3',weight=400))
    s.append(label(177,55,'Less accurate',30,'#ffc6b1','start'))
    s.append(label(951,55,'More accurate',30,'#99edda','end'))
    s.append(label(564,55,'No gain',27,'#fff2c9'))
    for j,(name,txt,c) in enumerate([('all','Add the adjacent call','#8bebca'),('older_minus_recent','Replace an older call with the adjacent call','#ffba88')]):
        row=stats[name]
        a,b=map(x,row['interval'])
        m=x(row['gain'])
        y=176+134*j
        s.append(label(43,y-44,txt,30,'#ffffff','start'))
        s.append(label(1034,y-44,f"{row['gain']:+.3f}".replace('-','−'),32,c,'end',700))
        s.append(p(f'M{a} {y}H{b}M{a} {y-11}v22M{b} {y-11}v22',s=c,w=5))
        s.append(circle(m,y,16,c)+circle(m,y,6,'#0d2939'))
    write('rhythm',document(1080,408,'Does the adjacent call help?', 'Change in prediction error, in percentage points of the call span. Gains are positive. Both 95 percent bootstrap ranges include zero.', ''.join(s)))
if __name__=='__main__':
    build_header()
    plate()
    section()
    chart()
