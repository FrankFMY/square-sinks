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
c=Canvas('Cube-Risk-RU.pdf',pagesize=A4,invariant=True,initialFontName='Regular')
c.setTitle('Оптимальная ошибка на гиперкубе')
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

def head(page,title):
    rect(0,0,w,h,'#FCFCF9')
    rect(L,30,7,7,green)
    txt(L+15,37,'SQUARE SINKS    /    ОБЩАЯ ФОРМУЛА',9,green,1)
    txt(R,37,'30.12.2026    /    ДЛЯ ПРОВЕРКИ',9,muted,1,'r')
    ln(L,49,R,49,green,1)
    txt(L,85,title,24,ink,1)
    ln(L,789,R,789)
    txt(L,806,'Артём Прянишников    /    Исследовательская записка',9,muted)
    txt(R,806,str(page)+'    /    2',9,green,1,'r')

def block(bottom,y,*args):
    end=para(L,y,W,*args)
    assert end<=bottom,(end,bottom,args[0][:20])

head(1,'Оптимальная ошибка на гиперкубе')
block(169,101,'У каждой грани есть ровно один сток — вершина, из которой внутри грани не выходит ни одна стрелка. Нужно понять, разложима ли ориентация куба. Для этого в каждой грани с рёбрами должна найтись ось, по которой все стрелки направлены в одну сторону.',11,14.4)
block(228,157,'Мы заранее выбираем <b>q</b> рёбер. Затем видим их направления и стоки всех квадратов. Выбор рёбер и ответ можно рандомизировать. Ищем наименьшую вероятность ошибки на самом трудном допустимом входе.',11,14.4)
rect(L,215,W,92,'#E3F2EF',7)
txt(L+15,239,'ИЗМЕРЯЕМ РОВНО ПОЛОВИНУ РЁБЕР',9,green,1)
txt(L+13,285,'25%',34,green,1)
ln(L+128,250,L+128,291,'#94BCB4',.9)
para(L+146,246,W-163,'Такова точная ошибка при любой размерности от трёх. Выберите случайную ось и одну из двух половин куба. Проверьте все рёбра в ней и половину рёбер между двумя половинами.',10.4,13.4)
txt(L,337,'Когда работает простая формула',16,ink,1)
block(393,348,'Пусть <b>n ≥ 3</b> — размерность, <b>N = 2^n</b> — число вершин, <b>M = nN/2</b> — число рёбер. Пропущено <b>m = M − q</b> рёбер. Для любой схемы ошибка в худшем случае не меньше <b>m/(2M)</b>. На двух отрезках эта граница достигается.',10.8,14)
for i,(a,b) in enumerate([('В начале','от 0 до целой части nM / [4(n − 1)]'),('Вблизи половины','от (n − 1)N / 4 до M / 2 включительно')]):
    y=414+i*23
    ln(L,y-14,R,y-14)
    txt(L+1,y,a,10.6,green,1)
    txt(L+153,y,b,10.6,ink,1)
ln(L,446,R,446)
txt(L,472,'Какие бюджеты уже решены',14,ink,1)
txt(R,471,'По горизонтали — доля измеренных рёбер',9,muted,0,'r')
a=L+65
d=R-a
for i in range(5):
    txt(a+d*i/4,493,str(25*i)+'%',9,muted,0,'c' if i<4 else 'r')
for j,(n,pieces) in enumerate([
    (5,[(0,1)]),
    (6,[(0,.5),(184/192,1)]),
    (7,[(0,.5),(440/448,1)]),
    (8,[(0,292/1024),(448/1024,.5),(1020/1024,1)])]):
    y=504+j*23
    txt(L+2,y+9,'n = '+str(n),10,ink,1)
    rect(a,y,d,10,'#DFE6E4',2)
    for x,z in pieces:
        rect(a+x*d,y,(z-x)*d,10,green,0)
for i in [1,2,3]:
    ln(a+i*d/4,498,a+i*d/4,588,'#9EB4B1',.5)
for x,col,t in [(L,green,'Точный результат'),(L+173,'#CBD6D3','Есть доказанные границы')]:
    rect(x,600,10,9,col,1)
    txt(x+16,608,t,9.5,muted)
block(681,625,'Для размерностей от 3 до 7 удалось закрыть ещё и промежуток между отрезками. На всей первой половине графика точная ошибка равна <b>m/(2M)</b>. При <b>n = 8</b> вопрос о промежутке между 292 и 448 измерениями пока открыт в этой работе.',10.8,14.1)
txt(L,702,'Насколько хороша оценка для больших кубов?',14,ink,1)
block(780,715,'Обозначим через B целую часть 2N/3. При любом бюджете превышение над <b>m/(2M)</b> не больше <b>(B + n − 2)/(4nN)</b>. Для n = 10 это менее 1,685 процентного пункта, для n = 100 — менее 0,167 пункта. Когда риск мал, относительное отклонение всё же может быть большим.',10.8,14.1)
c.showPage()

head(2,'Что меняется у последнего ребра')
block(161,101,'Для одного пропуска базовая оценка даёт <b>1/(2M)</b>. Точное значение равно <b>(n − 2) / [(n − 1)M]</b>. Для n = 100 отношение равно 196/99, то есть почти двум. Даже очень точное в абсолютных единицах приближение здесь легко истолковать неверно.',11,14.5)
rect(L,164,W,95,'#E3F2EF',7)
txt(L+15,187,'КОГДА ПРОПУСКОВ МАЛО',9,green,1)
txt(L+15,215,'R = (m / M) × (n − 2) / (n − 2 + m)',17.5,ink,1)
para(L+15,224,W-30,'Формула верна для m = 1 при n ≥ 3, для m = 2 при n ≥ 7, для m = 3 при n ≥ 10 и для m ≥ 3 при n ≥ m² + 2. Пропускаем рёбра у одной случайной вершины.',10,12.5)
txt(L,290,'Пример, где нужны две разные фигуры',15.8,ink,1)
block(345,301,'Возьмём <b>n = 6</b> и измерим <b>188 рёбер из 192</b>. На рисунках показаны четыре пропуска. Сначала выбираем фигуру с указанной вероятностью, затем случайно переставляем оси и отражаем координаты куба.',10.8,14)
for j,(col,title) in enumerate([(green,'2/3   ·   Четыре луча'),(rust,'1/3   ·   Квадрат')]):
    x=L+j*(W+10)/2
    rect(x,353,(W-10)/2,99,['#E3F2EF','#FBEBDF'][j],7)
    a=x+(W-10)/4
    txt(a,373,title,11,col,1,'c')
    if not j:
        shape(a,411,[(0,0),(0,24),(0,-24),(35,0),(-35,0)],[(0,i) for i in range(1,5)],col,1)
    else:
        shape(a,411,[(-14,-21),(28,-21),(14,21),(-28,21)],[(0,1),(1,2),(2,3),(3,0)],col,0)
block(521,464,'Оптимум равен <b>11/864 ≈ 1,273%</b>. Обе схемы по отдельности хуже. Базовая граница даёт лишь <b>1/96 ≈ 1,042%</b>. С девятой размерности при тех же четырёх пропусках достаточно одной схемы с четырьмя лучами. На странице 10 приведено решение для любого n ≥ 3.',10.8,14)
txt(L,536,'Как точная формула работает в общем случае',15.5,ink,1)
block(607,548,'Стоки квадратов позволяют свести неизвестность к выбору корня в дереве. Измеренное ребро разрезает дерево. Корни в одной оставшейся компоненте дают одинаковые наблюдения. При заданных вероятностях корней лучшая стратегия отвечает в пользу более вероятного исхода внутри каждой компоненты.',10.8,14)
block(676,616,'Мы доказали, что любое дерево из полученного списка можно реализовать на кубе. Поэтому худший случай можно искать по этим деревьям. В таблице A каждая строка задаёт дерево и веса его корней, каждый столбец — рисунок пропусков. Число в ячейке равно средней ошибке при таком испытании.',10.8,14)
block(728,681,'Для смеси столбцов с вероятностями p берём наибольшую из ошибок по строкам и минимизируем её по p. На страницах 4–5 английской записки тот же ответ выражен через конечный список определителей. Размер списка может быть огромным.',10.8,14)
ln(L,735,R,735)
block(785,744,'Проект инициировал и направлял Артём Прянишников. ChatGPT разработал математическую формулировку, доказательства и код, выполнил расчёты и подготовил материалы. Работа требует независимой проверки. Научный приоритет не установлен.',9,11.3,muted)
c.showPage()
c.save()
