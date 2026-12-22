"""Vector kitchen and bench patterns. Run from the project root with ReportLab 4.4.3."""
from pathlib import Path
import math,json
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth

ROOT=Path(__file__).resolve().parents[1]
out=ROOT/'output/pdf'
out.mkdir(parents=True,exist_ok=True)
c=Canvas(str(out/'Fifteen-Lanterns.pdf'),pagesize=A4,invariant=1)
c.setTitle("Fifteen Lanterns | Kitchen and optical workshop")
c.setAuthor("Sweet Signals")
teal='#0E5C5B'
dark='#102D37'
red='#A63643'
pale='#F4F0E7'
gold='#D3842B'
blue='#DDEEEA'
gray='#467079'
C=HexColor
W,H=A4
sig=json.loads((ROOT/'results/signal.json').read_bytes())
def txt(x,y,s,sz=10,font='Helvetica',color=dark,align='left'):
    c.setFont(font,sz)
    c.setFillColor(C(color))
    fn={'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}
    fn[align](x*mm,H-y*mm,s)
def line(x,y,a,b,color=teal,lw=.6):
    c.setStrokeColor(C(color))
    c.setLineWidth(lw)
    c.line(x*mm,H-y*mm,a*mm,H-b*mm)
def box(x,y,w,h,col):
    c.setFillColor(C(col))
    c.rect(x*mm,H-(y+h)*mm,w*mm,h*mm,fill=1,stroke=0)
def para(x,y,w,s,size=10.5,lead=5.1,col=dark):
    row=''
    for a in s.split():
        test=(row+' '+a).strip()
        if stringWidth(test,'Helvetica',size)>w*mm:
            txt(x,y,row,size,color=col)
            row=a
            y+=lead
        else:row=test
    txt(x,y,row,size,color=col)
    return y
def head(no,title,sub):
    col=teal if no<3 else red
    txt(16,17,"S W E E T   S I G N A L S     /     0"+str(no),9,'Helvetica-Bold',col)
    txt(194,17,("KITCHEN    /    TWO TRIOS" if no<3 else "OPTICAL BENCH    /    DO NOT EAT"),9,'Helvetica-Bold',col,'right')
    line(16,21,194,21,col,1.1)
    txt(16,36,title,29,'Times-Bold',dark)
    txt(16,45,sub,11,'Times-Italic',col)
    line(16,276,194,276,col)
    txt(16,283,"THE KEEPER OF SWEET STREET     /     AURORA",8,'Helvetica-Bold',col)
    txt(194,283,'github.com/PaulTiffany/SweetSignals   /   workshop',8,'Helvetica',col,'right')
def section(y,n,t,s):
    txt(16,y,n,12,'Helvetica-Bold',red)
    txt(30,y,t,15,'Times-Bold',teal)
    return para(30,y+6.4,162,s)
def bar(y):
    for x in (16,66):line(x,y-2,x,y+2,dark,1)
    line(16,y,66,y,dark,1)
    txt(72,y+1,"50 mm    /    Print at actual size. Disable fit to page.",9,'Helvetica-Bold')
    txt(194,y+1,"A4",9,'Helvetica-Bold',teal,'right')
def butterfly(cx,cy,positions,fill,window,refs=False,bench=False):
    p=c.beginPath()
    for i in range(782):
        a=(i if i<391 else 781-i)/5-39
        x=abs(a)
        edge=4+2*math.exp(-(x/3)**2)
        if i<391:
            v=edge+15*math.exp(-((x-25)/14)**2)+(1.85*math.exp(-((x-10)/5.2)**2) if refs else 0)
        else:
            v=-edge-8*math.exp(-((x-15)/12)**2)
        (p.moveTo if i==0 else p.lineTo)((cx+a)*mm,H-(cy-v)*mm)
    p.close()
    c.setFillColor(C(fill))
    c.setStrokeColor(C(dark))
    c.setLineWidth(.55)
    c.drawPath(p,fill=1,stroke=1)
    for sign in [-1,1]:
        for x,y in [(x,0) for x in positions]+([(11,6),(31,6)] if refs else []):
            c.setFillColor(C(window if not y else red))
            c.circle((cx+x*sign)*mm,H-(cy-y)*mm,(1.45 if bench else 2)*mm,fill=1,stroke=1)
            if bench:c.circle((cx+x*sign)*mm,H-(cy-y)*mm,2.73*mm,fill=0,stroke=1)
    line(cx,cy-3,cx,cy+3,dark,1.0)
    for x in [-44,44]:line(cx+x-2,cy,cx+x+2,cy,dark,.5)
    line(cx,cy+14,cx,cy+17,dark,.5)
def check(y,end):
    assert y<end, (y,end)

head(1,"Fifteen Lanterns","A Christmas flight for two. One voice, an answer, then the first voice again.")
box(16,53,178,43,pale)
txt(21,62,"FOR THE TWO COLORS",9,'Helvetica-Bold',teal)
txt(107,62,"FOR THE SIX WINGS",9,'Helvetica-Bold',teal)
check(para(21,69,78,"100 g water, 18 g sugar, 2.0 g pure agar powder. Separately weigh 40 g clear apple juice and 40 g red grape juice. Both juices must be pasteurized.",10),94)
check(para(107,69,80,"60 g ready-to-roll ivory fondant. A pinch of icing sugar for the mat. Two level heatproof trays with flat 120 x 140 mm bases. A 0.1 g scale, rolling guides and 4 mm round piping tip.",10),94)
check(section(106,"01","Set out two colors","Wash hands, tools and surfaces. Check ingredient labels for allergens. Use kitchen tools only. Warm the juices separately to about 50 C. Adults handle hot liquids and cutting. Keep paper, inks, printed tools and all bench equipment away from the food."),136)
check(section(138,"02","Make a clear gel","Mix agar with sugar, whisk into the cold water and bring to a full boil. Stir at a low boil for 2 minutes until smooth. Off heat, replace evaporation with freshly boiled water to restore 120 g of base. Stir 60 g into each warm juice. Immediately pour 70 g per tray. Aim for a 4 mm layer. Use the rest for set tests."),171)
check(section(174,"03","Cut a window in the snow","Chill covered at 4 C or below until a test square lifts cleanly, about 45 to 90 minutes. If it slumps, stop and see the troubleshooting notes. Roll fondant 1.5 to 2 mm thick. Use page 2 to cut two of each veil. Punch on a mat before lifting. Cut four solid gel silhouettes from apple and two from grape."),206)
check(section(210,"04","Serve the return","Blot the cold gel and slide the pierced fondant onto it just before serving. Plate apple, grape, apple for each person. Serve cold by spoon. Keep chilled until plating. Discard after 2 hours out of refrigeration, or 1 hour above 32 C. Skip firm gels for anyone who has difficulty swallowing."),243)
box(16,248,178,20,blue)
check(para(21,255,168,"Development recipe. Untested in a kitchen. The five openings on each wing show timing through position. The gel does not release flavors on a clock. See the workshop guide for checks, sources and substitutions.",9.6,4.6),268)
c.showPage()

head(2,"Two voices in sugar","The five centers follow the real intervals within each call. Read each wing from the body out.")
bar(57)
for j,r in enumerate(sig['dialogue']):
    y=90+54*j
    pos=[6+28*t for t in r['phase']]
    butterfly(60,y,pos,pale,[gold,red,gold][j])
    txt(111,y-13,["01    Apple","02    Red grape","03    Apple returns"][j],15,"Times-Bold",teal)
    txt(111,y-5,f"Voice {r['label']}     /     {r['duration']:.3f} seconds",10,'Helvetica-Bold')
    txt(111,y+3,"Center offsets in mm, left and right",9,'Helvetica',gray)
    txt(111,y+10,'   '.join(f"{x:.2f}" for x in pos),10.4,'Helvetica-Bold',dark)
    line(16,y+22,194,y+22,gray,.4)
txt(16,232,"Make two of each. Use the colored circles only on the fondant.",13,'Times-Bold',teal)
check(para(16,240,175,"Check the 50 mm bar with a ruler. Use the outlines under a clean, clear food-grade mat as an optical guide, with the print on the dry side. Never cut through the mat. Use a blunt fondant tool. For opaque sheets, mark the midpoint on a separate food-safe ruler, then use the offsets above. Each silhouette is 78 mm across. Punch ten 4 mm holes in each fondant layer. Leave each gel layer whole."),269)
c.showPage()

head(3,"Make the paired press","Bench samples only. The drawing shows where to trim a pressed sheet. No printed parts belong in the kitchen.")
bar(57)
for j,(kind,refs) in enumerate([("Ten windows",False),("Four added references",True)]):
    y=92+54*j
    butterfly(60,y,sig['x_mm'],blue,teal,refs,True)
    txt(111,y-13,kind,15,'Times-Bold',red)
    txt(111,y-5,"78 mm span    /    3.60 mm body",10,'Helvetica-Bold')
    check(para(111,y+3,80,["Use for the patterned plate and the constant control. Small solid circles show the flat bottom of each recess.","Red centers sit at 11 and 31 mm on both sides, 6 mm above the row. Keep this side uppermost on both plates."][j],9.5,4.6),y+18)
txt(16,175,"Opposing faces at the first station",14,'Times-Bold',teal)
txt(194,175,"SECTION    /    5 x SCALE",9,"Helvetica-Bold",gray,'right')
x=43
y=211
box(16,y-29,54,20,dark)
box(16,y+9,54,20,dark)
box(16,y-9,54,18,pale)
for side in (1,-1):
    p=c.beginPath()
    for i in range(81):
        r=(i-40)*.07
        k=max(0,min(1,(abs(r)-1.45)/1.28))
        v=1.5*(1-k*k*(3-2*k))
        (p.moveTo if i==0 else p.lineTo)((x+5*r)*mm,H-(y+side*(9-5*v))*mm)
    p.close()
    c.setFillColor(C(teal))
    c.drawPath(p,fill=1,stroke=0)
line(43,211,77,211,red,1)
txt(77,193,"4.00 mm backing on each plate",10,'Helvetica-Bold')
txt(77,203,"1.50 mm rise on each face",10,'Helvetica-Bold',teal)
txt(80,212,"0.60 mm sugar left between tips",10,'Helvetica-Bold',red)
txt(77,223,"3.60 mm gap between flat faces",10,'Helvetica-Bold')
txt(77,233,"11.60 mm nominal outside stack",10,'Helvetica-Bold')
check(para(16,251,175,"Make two copies of one plate. Turn one over left to right. Place rigid 3.60 mm stops outside the sheet. Align long and short edges before pressing. The recesses are blind. Do not punch through. Check thickness on a sacrificial section before testing. See workshop/README.md.",10,4.8),271)
c.showPage()
c.save()
