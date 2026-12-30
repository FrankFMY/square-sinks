"""Generate a two-page Russian guide. See README for the two required fonts."""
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
c=Canvas('Five-Bit-RU.pdf',pagesize=A4,invariant=True,initialFontName='Regular')
c.setTitle('Сколько измерений экономит выбор рёбер?')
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

from fractions import Fraction as F
import csv
rows=list(csv.DictReader((Path(__file__).resolve().parents[1]/'data'/'curve.csv').open()))
def budget(which,r):
    return min(int(d['q']) for d in rows if F(d[which])<=r)
rect(0,0,w,h,'#FCFCF9')
rect(L,30,7,7,green)
txt(L+15,37,'SQUARE SINKS    /    ПЯТИМЕРНЫЙ КУБ',9,green,1)
txt(R,37,'30.12.2026    /    ДЛЯ ПРОВЕРКИ',9,muted,1,'r')
ln(L,49,R,49,green,1)
txt(L,86,'Сколько измерений можно сэкономить?',24,ink,1)
para(L,100,W,'В пятимерном кубе 80 рёбер со стрелками. У каждой грани есть ровно одна вершина, из которой стрелки внутри грани не выходят. Её называют стоком. Нужно узнать, есть ли в каждой грани с рёбрами хотя бы одна ось, вдоль которой все стрелки направлены в одну сторону.',11,14.4)
para(L,168,W,'<b>Условие опыта.</b> Сначала выбираем, какие стрелки измерить. Затем получаем их направления и список стоков всех 80 квадратов. Сравниваем методы по вероятности ошибиться на самом трудном допустимом входе. У обоих методов правило ответа оптимально для их способа выбора рёбер.',11,14.4)
rect(L,238,W,87,'#E7F3F0',7)
txt(L+16,277,'48',30,green,1)
txt(L+56,276,'вместо',12,muted)
txt(L+102,277,'53',30,ink,1)
txt(L+17,305,'измерений из 80',10,muted,1)
ln(L+169,254,L+169,310,'#A9C9C6',.8)
para(L+187,254,W-203,'При допустимой ошибке <b>20%</b> можно сэкономить пять измерений. Каждое ребро при фиксированном бюджете проверяют одинаково часто. Выигрыш даёт подбор рёбер, которые пропускают вместе.',10.25,13.2)
txt(L,355,'Минимальное число измерений',15,ink,1)
txt(L,377,'Предел ошибки',9,muted,1)
for x,t,col in [(L+167,'Оптимальный выбор',green),(L+317,'Равномерный выбор',rust)]:
    rect(x,370,7,7,col,1)
    txt(x+12,377,t,9,col,1)
for k,(lab,r) in enumerate([('25%',F(1,4)),('20%',F(1,5)),('15%',F(3,20)),('10%',F(1,10)),('5%',F(1,20)),('1%',F(1,100))]):
    y=397+k*25
    txt(L+1,y+4,lab,11,ink,1)
    for off,key,col in [(-5,'minimax',green),(3,'uniform',rust)]:
        n=budget(key,r)
        rect(L+80,y+off,4.35*n,5,col,1)
    txt(R-35,y+4,str(budget('minimax',r)),11,green,1,'r')
    txt(R-1,y+4,str(budget('uniform',r)),11,rust,1,'r')
ln(L,540,R,540)
txt(L,566,'Когда одной схемы уже мало',15,ink,1)
para(L,577,W,'Схема задаёт набор пропущенных рёбер. Повороты и отражения куба считаются той же схемой. Цифра в каждой ячейке показывает, сколько разных схем необходимо и достаточно чередовать случайным образом для достижения точного оптимума.',10.5,13.5)
txt(L,641,'Измерений',9.5,muted,1)
txt(L,664,'Схем',10.5,ink,1)
for i,q in enumerate(range(49,64)):
    num=int(rows[q]['patterns'])
    x=L+94+i*28.2
    txt(x+12,641,str(q),9.2,muted,0,'c')
    rect(x,648,24,23,['','#E0EAE9',green,rust][num],3)
    txt(x+12,664,str(num),11,white if num>1 else ink,1,'c')
para(L,686,W,'<b>Что удалось проверить.</b> Для каждого из 81 бюджетов есть стратегия и совпадающая нижняя оценка ошибки. Самый большой выигрыш при одинаковом числе измерений достигается на 47 рёбрах. Ошибка снижается с 23,42% до 20,625%.',10.5,13.6)
para(L,741,W,'Границы относятся к этой математической задаче. Вычислительное доказательство, код и точные дроби открыты для независимой проверки. Научный приоритет не установлен.',9.4,12.4,muted)
ln(L,782,R,782,green)
txt(L,801,'Артём Прянишников  /  инициатива, руководство проектом и идея случайных проверок',8.4,muted)
txt(L,814,'ChatGPT  /  математическая формализация, доказательства, программирование, расчёты и текст',8.4,muted)
c.showPage()

rect(0,0,w,h,'#FCFCF9')
rect(L,30,7,7,green)
txt(L+15,37,'SQUARE SINKS    /    ОБЩЕЕ ПРАВИЛО',9,green,1)
txt(R,37,'30.12.2026    /    ДЛЯ ПРОВЕРКИ',9,muted,1,'r')
ln(L,49,R,49,green,1)
txt(L,86,'Какие два ребра стоит пропустить?',23,ink,1)
para(L,101,W,'Представь, что из 80 рёбер можно проверить 78. Остаётся выбрать два пропуска. Если дать всем парам равные шансы, только в 8 случаях из 79 у второго ребра окажется общая вершина с первым. Оптимальная стратегия для этого бюджета всегда оставляет пару с общей вершиной.',11,14.4)
for x,col,bg,t,e in [(L,rust,'#F9EBE4','Любая пара равновероятна','1,8513%'),(L+W/2+6,green,'#E7F3F0','Только смежные пары','1,6406%')]:
    rect(x,173,W/2-6,99,bg,6)
    txt(x+13,195,t,10,col,1)
    txt(x+13,232,e,21,ink,1)
    txt(x+13,253,'максимальная ошибка',9,muted)
    if col==green:
        pts=[(0,0),(-25,20),(25,20)]
        links=[(0,1),(0,2)]
    else:
        pts=[(-25,0),(8,0),(-7,21),(26,21)]
        links=[(0,1),(2,3)]
    shape(x+195,218,pts,links,col,0)
txt(L,304,'Что сохраняется в любой размерности от четырёх',15,ink,1)
para(L,317,W,'Для проверки разложимости куба есть точный порог. До него равномерный выбор оптимален. Выше него можно сделать лучше, пока остаются хотя бы два пропуска. Когда пропуск один или их нет, равномерный выбор снова оптимален.',10.7,14.1)
hdr=[('Размерность',L+3),('Всего рёбер',L+127),('Диапазон измерений до порога',L+245)]
for t,x in hdr:txt(x,381,t,9.3,muted,1)
ln(L,389,R,389,green)
gr=list(csv.DictReader((Path(__file__).resolve().parents[1]/'data'/'criterion.csv').open()))
for i,r in enumerate(gr):
    y=405+19*i
    if i==1: rect(L-3,y-13,W+6,18,'#E7F3F0',2)
    for k,t in enumerate([r['n'],f"{int(r['edges']):,}".replace(',',' '),'от 0 до '+r['last_initial_uniform_q_D3']+' включительно']):
        txt(hdr[k][1],y,t,10.1,green if i==1 else ink,i==1)
ln(L,548,R,548)
txt(L,577,'Как улучшить равномерный выбор',15,ink,1)
para(L,589,W,'Внутри диапазона, где равномерная стратегия проигрывает, достаточно иногда заранее оставлять без проверки два случайных смежных ребра. Остальные пропуски выбираются равномерно, а правило ответа подстраивается под эту схему. Для достаточно малой положительной вероятности такой замены улучшение строгое.',10.6,14.1)
para(L,664,W,'<b>Граница вывода.</b> Общее доказательство определяет, когда равномерный выбор можно улучшить. Для произвольной размерности точный выигрыш и лучшая схема из него не следуют. Для пятимерного куба мы вычислили оба ответа.',10.6,14.1)
para(L,727,W,'Общее доказательство приведено на страницах 8–10 английской записки. Для размерностей 4–11 код отдельно сверяет расчёты на 147 420 сочетаниях параметров, включая другие пороги размерности проверяемых граней.',9.4,12.4,muted)
ln(L,782,R,782,green)
txt(L,801,'Артём Прянишников  /  инициатива, руководство проектом и идея случайных проверок',8.4,muted)
txt(L,814,'ChatGPT  /  математическая формализация, доказательства, программирование, расчёты и текст',8.4,muted)
c.showPage()
c.save()
