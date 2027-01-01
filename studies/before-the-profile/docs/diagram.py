"""Regenerate the two omission patterns as vector graphics."""
from pathlib import Path
import math
import reportlab
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

for face,file in [('Regular','Vera.ttf'),('Bold','VeraBd.ttf')]:
    pdfmetrics.registerFont(TTFont(face,str(Path(reportlab.__file__).parent/'fonts'/file)))
canvas=Canvas('masks.pdf',pagesize=(458,118),initialFontName='Regular',invariant=1)
canvas.setAuthor('Artem Prianishnikov')
canvas.setTitle('Five omitted edges')
ink='#152D39'
def plot(mid,title,colour,pale,vertices,links):
    canvas.setFillColor(HexColor(pale))
    canvas.roundRect(mid-111,2,222,114,7,stroke=0,fill=1)
    canvas.setFont('Bold',10)
    canvas.setFillColor(HexColor(colour))
    canvas.drawCentredString(mid,97,title)
    for i,j in links:
        a,b=vertices[i],vertices[j]
        canvas.setStrokeColor(HexColor(colour))
        canvas.setLineWidth(2.2)
        canvas.line(mid+a[0],52+a[1],mid+b[0],52+b[1])
    for i,(x,y) in enumerate(vertices):
        canvas.setStrokeColor(HexColor(ink))
        canvas.setLineWidth(1.2)
        canvas.setFillColor(HexColor(ink if i==0 or (i==1 and mid>200) else '#FFFFFF'))
        canvas.circle(mid+x,52+y,4,stroke=1,fill=1)
plot(113,'4 / 19     One centre','#006B66','#ECF6F4',
     [(0,0)]+[(59*math.sin(2*i*math.pi/5),30*math.cos(2*i*math.pi/5)) for i in range(5)],
     [(0,j) for j in range(1,6)])
plot(345,'15 / 19     Two centres','#9B3D24','#FCF0E7',
     [(-25,0),(25,0),(-65,-25),(-65,25),(65,-25),(65,25)],
     [(0,1),(0,2),(0,3),(1,4),(1,5)])
canvas.showPage()
canvas.save()

# Trees of hard inputs for the five-dimensional lower bound.
canvas=Canvas('witnesses.pdf',pagesize=(458,98),initialFontName='Regular',invariant=1)
canvas.setAuthor('Artem Prianishnikov')
canvas.setTitle('Two input families with a shared profile per family')
def draw(x0,label,points,pos,lines,names):
    canvas.setFillColor(HexColor('#F4F7F9'))
    canvas.roundRect(x0,2,223,94,6,fill=1,stroke=0)
    canvas.setFillColor(HexColor(ink))
    canvas.setFont('Bold',9)
    canvas.drawCentredString(x0+111,80,label)
    for u,v in lines:
        x,y=points[u];xx,yy=points[v]
        canvas.setLineWidth(1.6)
        canvas.setStrokeColor(HexColor('#45717C'))
        canvas.line(x0+x,y,x0+xx,yy)
    for i,((x,y),s) in enumerate(zip(points,names)):
        canvas.setFillColor(HexColor('#006B66' if i<pos else '#A63F22'))
        if i<pos:
            canvas.circle(x0+x,y,10,fill=1,stroke=0)
        else:
            canvas.roundRect(x0+x-13,y-8,26,16,2,fill=1,stroke=0)
        canvas.setFillColor(HexColor('#FFFFFF'))
        canvas.setFont('Bold',8)
        canvas.drawCentredString(x0+x,y-3,s)
draw(1,'Family I    /    centre weight 2',[(100,41),(46,60),(46,22),(167,41)],1,[(0,1),(0,2),(0,3)],['0','C','D','E'])
draw(234,'Family II    /    equal weights',[(83,41),(138,41),(30,60),(30,22),(191,41)],2,[(0,1),(0,2),(0,3),(1,4)],['0','B','C','D','BE'])
canvas.showPage()
canvas.save()
