"""Generate a one-page Russian guide. See README for the two required fonts."""
from pathlib import Path
import math
import os
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

fonts=Path(os.environ.get("PLEX_DIR","/usr/share/fonts/truetype/artifacts/ibm-plex-sans"))
for name,file in [('Regular','IBMPlexSans_400Regular.ttf'),('Bold','IBMPlexSans_700Bold.ttf')]:
    fm.registerFont(TTFont(name,str(fonts/file)))
fm.registerFontFamily('Regular',normal='Regular',bold='Bold')
w,h=A4
c=Canvas('Edge-Queries-RU.pdf',pagesize=A4,invariant=True,initialFontName='Regular')
c.setTitle('Какие пять измерений можно пропустить?')
c.setAuthor('Square Sinks | FrankFMY')
ink='#132F3D'
green='#006860'
rust='#AC4622'
muted='#3C5664'
white='#FFFFFF'
L,R=40,w-40
W=R-L

def rect(x,y,a,b,color,r=0):
    c.setFillColor(HexColor(color))
    c.roundRect(x,h-y-b,a,b,r,stroke=0,fill=1)

def txt(x,y,text,size=10,color=ink,bold=0,align='l'):
    font='Bold' if bold else 'Regular'
    c.setFont(font,size)
    c.setFillColor(HexColor(color))
    fn={'l':c.drawString,'r':c.drawRightString,'c':c.drawCentredString}[align]
    fn(x,h-y,text)

def para(x,y,width,t,size=11,lead=14.5,color=ink):
    style=ParagraphStyle('p',fontName='Regular',fontSize=size,leading=lead,textColor=HexColor(color))
    p=Paragraph(t,style)
    _,b=p.wrap(width,1000)
    p.drawOn(c,x,h-y-b)
    return y+b

def ln(x,y,X,Y,color='#BCD1D3',lw=.6):
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(lw)
    c.line(x,h-y,X,h-Y)

def shape(cx,cy,pts,links,col,centres):
    for i,j in links:
        ln(cx+pts[i][0],cy+pts[i][1],cx+pts[j][0],cy+pts[j][1],col,2)
    for i,(x,y) in enumerate(pts):
        c.setFillColor(HexColor(ink if i<centres else white))
        c.setStrokeColor(HexColor(ink))
        c.setLineWidth(1)
        c.circle(cx+x,h-cy-y,3.8,stroke=1,fill=1)

rect(0,0,w,h,'#FCFCF9')
rect(L,30,7,7,green)
txt(L+15,37,'SQUARE SINKS    /    ПРОДОЛЖЕНИЕ ИССЛЕДОВАНИЯ',9,green,1)
txt(R,37,'30.12.2026    /    ЧЕРНОВИК',9,muted,1,'r')
ln(L,48,R,48)
txt(L,86,'Какие пять измерений',29,ink,1)
txt(L,118,'можно пропустить?',29,ink,1)
bottom=para(L,132,W,'У пяти битов 32 возможных состояния. Если менять один бит за раз, получится 80 пар соседних состояний. У каждой пары есть стрелка. Заранее можно выбрать 75 стрелок, направления которых мы узнаем. Остальные пять придётся пропустить.',11.7,15.4)
assert bottom<188,bottom
bottom=para(L,191,W,'Позже мы получим полную таблицу стоков всех 80 квадратов. Сток — вершина, из которой внутри грани не выходит ни одна стрелка. Рассматриваем системы с единственным стоком на каждой грани. Задача — определить, останется ли при любой неполной фиксации битов хотя бы один свободный бит, который всегда указывает в одну сторону.',11.1,14.4,muted)
assert bottom<265,bottom
txt(L,285,'Три способа выбрать пропуски',17,ink,1)
txt(R,285,'ХУДШАЯ ВЕРОЯТНОСТЬ ОШИБКИ',8.4,muted,1,'r')
for j,(name,err,lab) in enumerate([('Пять случайных рёбер без повторов',2927/65728,'4,45%'),('Все пять рёбер у одной случайной вершины',3/80,'3,75%'),('Смесь двух схем, показанных ниже',107/3040,'3,52%')]):
    y=310+j*28
    txt(L,y,name,10.8,ink,j==2)
    rect(L+260,y-8,181,8,'#ECF0EE',2)
    rect(L+260,y-8,181*err/.05,8,[rust,'#778E94',green][j],2)
    txt(R,y,lab,12,green if j==2 else ink,1,'r')
txt(L,389,'Во всех трёх случаях любое конкретное ребро пропускается с одинаковой вероятностью 1/16.',10.4,muted)
txt(L,404,'Результат меняется из-за того, какие рёбра пропускаются вместе.',10.4,muted,1)
half=(W-12)/2
for i,(title,pale,col) in enumerate([('4 шанса из 19','#E6F3EE',green),('15 шансов из 19','#FBEDE2',rust)]):
    x=L+i*(half+12)
    rect(x,421,half,147,pale,7)
    txt(x+half/2,444,title,13,col,1,'c')
    if not i:
        shape(x+half/2,486,[(0,0)]+[(52*math.sin(2*t*math.pi/5),28*math.cos(2*t*math.pi/5)) for t in range(5)],[(0,j) for j in range(1,6)],col,1)
        msg='Выбрать вершину случайно и пропустить все пять её рёбер.'
    else:
        shape(x+half/2,486,[(-24,0),(24,0),(-66,-20),(-66,20),(66,-20),(66,20)],[(0,1),(0,2),(0,3),(1,4),(1,5)],col,2)
        msg='Пропустить случайное ребро и ещё по два у его концов. Все пять осей различны.'
    end=para(x+11,519,half-22,msg,10.2,12.7)
    assert end<566,end
bottom=para(L,580,W,'На рисунке показаны только пропущенные рёбра. Во второй схеме четыре оставшиеся оси случайно делятся поровну между концами. После получения таблицы правило решения учитывает, какие варианты ещё возможны. Точные вероятности приведены на странице 6 английской записки.',10.4,13.8,muted)
assert bottom<646,bottom
rect(L,651,W,81,ink,7)
txt(L+14,674,'107 / 3040     ≈     3,52%',17,white,1)
end=para(L+14,683,W-28,'По расчёту это минимальная ошибка в худшем случае при таком порядке измерений. Для нижней границы проверены все 24 040 016 наборов пропусков. Для верхней — правила решения на четырёх типах деревьев с тремя решающими рёбрами и случаи с меньшим их числом.',9.8,12.3,white)
assert end<730,end
end=para(L,747,W,'Артём Прянишников инициировал исследование и предложил случайные испытания. Для математической постановки, доказательств, кода, вычислений и текста он использовал ChatGPT. Независимой рецензии пока нет. Научный приоритет не установлен.',9.7,12.8,muted)
assert end<793,end
ln(L,796,R,796)
txt(L,812,'Дискретная математика    /    Краткое объяснение',9,muted)
txt(R,812,'01   /   01',9,green,1,'r')
c.showPage()
c.save()
