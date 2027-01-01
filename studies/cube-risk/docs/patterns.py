"""Generate the figure PDFs from exact data. Requires ReportLab."""
import csv
from fractions import Fraction as F
from pathlib import Path
import reportlab
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

for face,file in [('Regular','Vera.ttf'),('Bold','VeraBd.ttf')]:
    pdfmetrics.registerFont(TTFont(face,str(Path(reportlab.__file__).parent/'fonts'/file)))
ink='#152D39'
slate='#385461'
sea='#006B66'
rust='#A63F22'
def label(x,y,t,col=slate,sz=8,bold=False,center=False):
    c.setFont('Bold' if bold else 'Regular',sz)
    c.setFillColor(HexColor(col))
    (c.drawCentredString if center else c.drawString)(x,y,t)
def line(x,y,a,b,col,lw=.5):
    c.setStrokeColor(HexColor(col))
    c.setLineWidth(lw)
    c.line(x,y,a,b)
c=Canvas('patterns.pdf',pagesize=(458,100),initialFontName='Regular',invariant=1)
c.setAuthor('Artem Prianishnikov')
c.setTitle('Two optimal omission patterns in dimension six')
for x,t,col,bg,points,edges in [
    (113,'Probability 2/3     Four spokes',sea,'#E7F5F2',[(0,0),(-48,0),(48,0),(0,21),(0,-21)],[(0,i) for i in range(1,5)]),
    (345,'Probability 1/3     One square',rust,'#FCF0E7',[(-34,-20),(15,-20),(34,20),(-15,20)],[(0,1),(1,2),(2,3),(3,0)])]:
    c.setFillColor(HexColor(bg))
    c.roundRect(x-111,2,222,96,7,stroke=0,fill=1)
    label(x,79,t,col,9,True,True)
    for i,j in edges:
        line(x+points[i][0],40+points[i][1],x+points[j][0],40+points[j][1],col,2)
    for a,b in points:
        c.setFillColor(HexColor(ink))
        c.circle(x+a,40+b,3.8,stroke=0,fill=1)
c.showPage()
c.save()
