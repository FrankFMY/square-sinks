"""Draw the exact example graphs as vector PDF figures. Requires ReportLab."""
import math
from pathlib import Path
import reportlab
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"experiments"))
from verify import witness,labels,decode,inspect
for f,t in [('R','Vera.ttf'), ('B','VeraBd.ttf')]:
    pdfmetrics.registerFont(TTFont(f,str(Path(reportlab.__file__).parent/'fonts'/t)))
ink='#152B38'; shade='#47606A'; sea='#006B66'; red='#AA4224'; pale='#E7F5F0'; apricot='#FCEADB'
def start(name,h):
    global c
    c=Canvas(name,pagesize=(470,h),invariant=True,initialFontName="R")
    c.setAuthor('Artem Prianishnikov')
    c.setTitle(name[:-4].replace('-',' ').title())
def text(x,y,s,size=9,col=ink,bold=False,center=True):
    c.setFillColor(HexColor(col)); c.setFont('B' if bold else 'R',size)
    (c.drawCentredString if center else c.drawString)(x,y,s)
def line(a,b,col,w=1.3,dash=None):
    c.setStrokeColor(HexColor(col));c.setLineWidth(w);c.setDash(dash or [])
    c.line(*a,*b);c.setDash([])
def arrow(a,b,col,w):
    x,y=a; dx,dy=b[0]-x,b[1]-y
    z=math.hypot(dx,dy); dx/=z;dy/=z
    start=(x+dx*4,y+dy*4)
    end=(b[0]-dx*5,b[1]-dy*5)
    line(start,end,col,w)
    x,y=end
    p=c.beginPath();p.moveTo(x,y)
    p.lineTo(x-6*dx-3.1*dy,y-6*dy+3.1*dx)
    p.lineTo(x-6*dx+3.1*dy,y-6*dy-3.1*dx)
    p.close();c.setFillColor(HexColor(col));c.drawPath(p,fill=1,stroke=0)
def dot(x,y,r,col,fill='#FFFFFF'):
    c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor(col));c.setLineWidth(1.25)
    c.circle(x,y,r,stroke=1,fill=1)
def rubric(x,y,t,col=ink):
    text(x,y,t,8.5,col,True)
def cube():
    start('two-cubes.pdf',159)
    a=witness(3,3)
    idx=decode(3,inspect(3,a)[0])
    assert idx[0]==a and len(idx)==4
    for panel,r in enumerate([0,4]):
        off=panel*240+39
        def pos(v):
            return off+(v&1)*98+((v>>2)&1)*51,23+((v>>1)&1)*65+((v>>2)&1)*34
        law=idx[r]
        assert bool(inspect(3,law)[1])==bool(panel)
        for (x,d),y in law.items():
            col=red if x==0 and d==4 else (sea if d==4 else '#768995')
            arrow(pos(y^d),pos(y),col,2.4 if d==4 else 1.15)
        for x in range(8):
            u,v=pos(x)
            dot(u,v,3.8,ink,ink if x==r else '#FFFFFF')
            left=not (x&1)
            text(u+(-16 if left else 16),v-2.9,format(x,'03b')[::-1],8.4,ink,x==r)
        rubric(off+74,143,('A    COMBED IN COORDINATE 3','B    NO COMBED COORDINATE')[panel],sea if panel==0 else red)
    line((235,12),(235,151),'#D4E1E2',0.75)
    c.save()
def tree():
    start('five-roots.pdf',116)
    a=witness(4,3); data,_=inspect(4,a)
    idx=decode(4,data); lab=labels(4,3)
    pts={4:(67,89),8:(67,27),0:(170,58),2:(286,58),3:(400,58)}
    assert lab=={0:0,2:0,3:0,4:3,8:3}
    for x,y in [(4,0),(8,0),(0,2),(2,3)]:
        assert sum(idx[x][e]!=idx[y][e] for e in a)==1
        color=red if lab[x]!=lab[y] else sea
        (u,v),(s,t)=pts[x],pts[y]
        line((u,v),(s,t),color,1.8,[4,3] if color==red else [])
        xx,yy=(u+s)/2,(v+t)/2
        text(xx,yy+(6 if v>=t else -12),'axis '+str((x^y).bit_length()),8.8,color)
    for x,(u,v) in pts.items():
        bad=bool(lab[x])
        c.setFillColor(HexColor(apricot if bad else pale)); c.setLineWidth(1.1)
        c.setStrokeColor(HexColor(red if bad else sea))
        c.roundRect(u-25,v-11.5,50,23,1 if bad else 11.5,stroke=1,fill=1)
        text(u,v-3.4,format(x,'04b')[::-1],10,red if bad else sea,True)
        text(u,v-22,'fails' if bad else 'passes',8.5,red if bad else sea)
    c.save()
if __name__=='__main__':
    cube()
    tree()
