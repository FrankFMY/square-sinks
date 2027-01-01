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
rows=list(csv.DictReader((Path(__file__).resolve().parents[1]/'data'/'curve.csv').open()))
c=Canvas('gain.pdf',pagesize=(458,169),initialFontName='Regular',invariant=1)
c.setAuthor('Artem Prianishnikov')
c.setTitle('Error reduction and minimum support')
label(4,156,'Error reduction over uniform sampling',ink,9,True)
label(208,156,'percentage points',slate)
for j in range(4):
    y=71+23*j
    label(7,y-3,str(j))
    line(20,y,449,y,'#CEDCDD')
x=lambda q: 21+5.32*q
y=lambda q: 71+2300*float(F(rows[q]['uniform_gain']))
area=c.beginPath()
area.moveTo(x(0),71)
for q in range(81):area.lineTo(x(q),y(q))
area.close()
c.setFillColor(HexColor('#DEF1EF'))
c.drawPath(area,fill=1,stroke=0)
for i in range(80):
    line(x(i),y(i),x(i+1),y(i+1),sea,1.8)
for q in (23,47,78):
    c.setFillColor(HexColor(sea))
    c.circle(x(q),y(q),2.6,fill=1,stroke=0)
label(x(47)+6,143,'q = 47',sea,8,True)
label(4,49,'Fewest distinct omission patterns',ink,9,True)
for i,t in enumerate(('one','two','three')):
    c.setFillColor(HexColor(['#C9DADB',sea,rust][i]))
    c.rect(244+55*i,49,9,7,stroke=0,fill=1)
    label(257+55*i,49,t)
for i,r in enumerate(rows):
    c.setFillColor(HexColor(['','#C9DADB',sea,rust][int(r['patterns'])]))
    c.rect(x(i)-2.4,29,4.82,12,stroke=0,fill=1)
for i in range(0,81,10):
    line(x(i),26,x(i),23,slate)
    label(x(i),14,str(i),center=True)
label(234,2,'Edges measured, q',ink,8,True,True)
c.showPage()
c.save()
c=Canvas('families.pdf',pagesize=(458,94),initialFontName='Regular',invariant=1)
c.setAuthor('Artem Prianishnikov')
c.setTitle('Witnesses for three distinct lower bounds')
for k,(name,pos,edges,n) in enumerate([
    ('3', [(0,0),(-38,-17),(0,21),(38,-17)], [(0,1),(0,2),(0,3)],1),
    ('21',[(-18,0),(19,0),(-47,-19),(-47,19),(49,0)],[(0,1),(0,2),(0,3),(1,4)],2),
    ('201',[(-26,0),(0,0),(26,0),(-52,-19),(-52,19),(54,0)],[(0,1),(1,2),(0,3),(0,4),(2,5)],3)]):
    xx=75+k*154
    c.setFillColor(HexColor('#ECF5F4'))
    c.roundRect(xx-73,2,146,90,6,stroke=0,fill=1)
    label(xx,75,'Type '+name,sea,9,True,True)
    for a,b in edges:
        line(xx+pos[a][0],41+pos[a][1],xx+pos[b][0],41+pos[b][1],sea if b<n else rust,1.6)
    for i,(dx,dy) in enumerate(pos):
        c.setFillColor(HexColor(ink if i<n else '#FFFFFF'))
        c.setStrokeColor(HexColor(ink))
        c.setLineWidth(1)
        c.circle(xx+dx,41+dy,4.1,fill=1,stroke=1)
c.showPage()
c.save()
