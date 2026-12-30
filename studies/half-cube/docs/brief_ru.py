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
c=Canvas('Half-Cube-RU.pdf',pagesize=A4,invariant=True,initialFontName='Regular')
c.setTitle('Точная ошибка до половины измерений')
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
    txt(L+15,37,'SQUARE SINKS    /    ПЕРВАЯ ПОЛОВИНА',9,green,1)
    txt(R,37,'31.12.2026    /    ДЛЯ ПРОВЕРКИ',9,muted,1,'r')
    ln(L,49,R,49,green,1)
    txt(L,85,title,24,ink,1)
    ln(L,789,R,789)
    txt(L,806,'Артём Прянишников    /    Исследовательская записка',9,muted)
    txt(R,806,str(page)+'    /    2',9,green,1,'r')

def block(bottom,y,*args):
    end=para(L,y,W,*args)
    assert end<=bottom,(end,bottom,args[0][:20])

head(1,'Когда известна точная ошибка')
block(169,104,'На рёбрах куба стоят стрелки. В каждой грани есть ровно один сток. Нужно понять, есть ли в каждой грани с рёбрами хотя бы одна ось, вдоль которой все стрелки направлены одинаково. Такое свойство называют <b>разложимостью</b>.',11.4,15.2)
block(240,166,'Сначала выбираем ровно <b>q</b> рёбер. Только затем узнаём их направления и получаем стоки всех квадратов. Выбор рёбер и ответ можно рандомизировать. Нас интересует минимальная вероятность ошибки на самом трудном допустимом входе.',11.4,15.2)

rect(L,229,W,107,'#E1F2EC',8)
txt(L+15,251,'ТОЧНЫЙ РЕЗУЛЬТАТ   /   ПРИ  0 ≤ q ≤ M/2',10,green,1)
txt(L+15,289,'R = (M − q) / (2M)',24,ink,1)
txt(L+15,315,'M — число рёбер куба',10.8,muted)
ln(292,245,292,319,'#B3D4CA')
txt(310,268,'Для всех размерностей 3–49',12,green,1)
txt(310,289,'и ещё для 51, 53, 55, 57 и 59.',11.5,ink)
txt(310,313,'В общем случае вопрос открыт.',10.8,rust,1)

txt(L,373,'Что изменилось в размерности 8',16,ink,1)
block(439,384,'У куба 1 024 ребра. Раньше в первой половине оставались 155 бюджетов без точного ответа. Теперь для каждого числа от 0 до 512 есть и нижняя граница, и стратегия, которая её достигает.',11.3,15)
# The endpoints mark integer budgets q, on a uniform half-range scale.
xx=lambda q: L+W*q/512
rect(L,450,W,13,'#B4D7CE',3)
rect(xx(292.5),450,xx(447.5)-xx(292.5),13,green)
for q,label,alignment in [(0,'0','l'),(292.5,'293','c'),(447.5,'447','c'),(512,'512','r')]:
    ln(xx(q),445,xx(q),468,ink,.65)
    txt(xx(q),483,label,10,muted,1,alignment)
txt(L,506,'Зелёным выделен закрытый диапазон от 293 до 447 измерений.',10,green,1)
rect(L,526,W,65,'#EFF2F4',6)
txt(L+14,548,'При 301 измерении пропущено 723 ребра из 1 024.',11.3,ink,1)
txt(L+14,573,'Минимальная ошибка равна 723 / 2 048 ≈ 35,303%.',12.4,green,1)
txt(L,625,'Что верно в любой размерности от трёх',15.8,ink,1)
block(695,637,'Обозначим долю измеренных рёбер через <b>p = q / M</b>. Формула действует от нуля до <b>473 / 1 024</b> включительно, то есть примерно до <b>46,1914%</b> всех рёбер. Отдельное доказательство охватывает участок <b>от (n − 3) / (2n) до 1/2</b>.',11.2,15.3)
block(775,703,'Там, где участки пересекаются или их соединяют дополнительные конструкции, первая половина решена полностью. За пределами установленных интервалов формула остаётся нижней границей.',11.2,15.3)
c.showPage()

head(2,'Как устроена проверка')
txt(L,122,'01    Почему меньше ошибки не получить',14.2,green,1)
block(205,136,'Есть два допустимых входа с одинаковыми стоками квадратов и противоположными правильными ответами. Они различаются направлением одного ребра. Можно расположить его там, где шанс измерения минимален. Когда это ребро пропущено, хотя бы в среднем по паре придётся ошибаться в половине случаев.',11.1,14.7)
txt(L,231,'02    Как достичь этой границы',14.2,green,1)
block(308,243,'После получения стоков задача сводится к поиску положения корня на дереве. Каждое измеренное ребро делит множество возможных корней. Вершинам, которые остаются неразличимыми, нужен один и тот же ответ.',11.1,14.9)
block(377,302,'В первой конструкции мы смотрим только на несколько координат. Для полученного малого дерева проверяем, что можно согласованно распределить вероятности ответов. Один сертификат подходит сразу для всех достаточно больших кубов.',11.1,14.9)
block(444,367,'Во второй конструкции делим грань на блоки и пропускаем в них разное число направлений. Удаётся доказать общую оценку и при этом точно соблюдать бюджет в каждом запуске.',11.1,14.9)

rect(L,432,W,72,'#E1F2EC',6)
for x,val,cap in [(L+15,'23','схемы измерений'),(L+173,'3 380','пар схем и деревьев'),(L+349,'632 502','ненулевых веса')]:
    txt(x,463,val,17,green,1)
    txt(x,485,cap,10,muted)
txt(L,536,'03    Где простая стратегия ломается',14.2,rust,1)
block(608,547,'В размерности 33 взять случайную грань и измерить в ней десять полных направлений недостаточно. Оптимум равен 14/33. Для этой стратегии даже лучший способ ответа ошибается чаще как минимум на 0,0038 процентного пункта.',11.1,14.8)
txt(L,631,'04    Первый оставшийся пробел',14.2,green,1)
block(701,643,'При <b>n = 50</b> сертификаты пока не охватывают <b>473/1 024 &lt; p &lt; 206 927/446 592</b>. Ширина интервала около 0,143 процентного пункта. Чтобы опровергнуть общую гипотезу, пришлось бы исключить все допустимые стратегии хотя бы для одного бюджета.',11.1,14.8)
ln(L,708,R,708)
block(785,718,'<b>Статус работы.</b> Артём Прянишников инициировал исследование, задал его направление и предложил случайные проверки. ChatGPT разработал математические аргументы, написал и выполнил код, подготовил тексты. Внешней экспертизы пока не было. Приоритет результата не установлен.',9.8,12.6,muted)
c.showPage()
c.save()
