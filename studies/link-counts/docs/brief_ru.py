"""Generate a two-page Russian guide. See README for the two required fonts."""
from pathlib import Path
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
c=Canvas('Link-Counts-RU.pdf',pagesize=A4,invariant=True,initialFontName='Regular')
c.setTitle('Точная ошибка в размерностях от 3 до 79')
c.setAuthor('Artem Prianishnikov')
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

def head(page,title):
    rect(0,0,w,h,'#FCFCF9')
    rect(L,30,7,7,green)
    txt(L+15,37,'SQUARE SINKS    /    РАБОТА 06',9,green,1)
    txt(R,37,'31.12.2026    /    ДЛЯ ПРОВЕРКИ',9,muted,1,'r')
    ln(L,49,R,49,green,1)
    txt(L,85,title,24,ink,1)
    ln(L,789,R,789)
    txt(L,806,'Артём Прянишников    /    Исследовательская записка',9,muted)
    txt(R,806,str(page)+'    /    2',9,green,1,'r')

def block(bottom,y,*args):
    end=para(L,y,W,*args)
    assert end<=bottom,(end,bottom,args[0][:20])

head(1,'Ошибка в размерностях от 3 до 79')
block(162,105,'Пусть в каждой грани гиперкуба есть ровно один сток. Разложимость означает, что в каждой грани с рёбрами найдётся ось, вдоль которой все стрелки направлены одинаково. Как точно можно проверить это свойство при ограниченном числе измерений?',11.1,14.4)
block(227,167,'Выбираем ровно <b>q</b> рёбер вслепую. Затем узнаём их направления и стоки всех квадратов. Выбор и ответ могут быть случайными. Ищем наименьшую вероятность ошибки на самом трудном допустимом входе.',11.1,14.4)
rect(L,229,W,107,'#E1F2EC',8)
txt(L+15,251,'ТОЧНЫЙ ОТВЕТ    /    ОТ  0  ДО  M/2  ИЗМЕРЕНИЙ',9.4,green,1)
txt(L+15,289,'R = (M − q) / (2M)',24,ink,1)
txt(L+15,315,'M — число рёбер куба',11,muted)
ln(292,245,292,319,'#B3D4CA')
para(310,261,223,'При измерении 40% рёбер ошибка равна <b>30%</b>. Если измерить ровно половину, она равна <b>25%</b>.',11.1,15.2)
txt(L,375,'Почему это точное значение',16,ink,1)
block(445,389,'Два допустимых куба с разными ответами могут отличаться направлением одного ребра. Если оно пропущено, наблюдения совпадут. Самое редко выбираемое ребро пропускают с вероятностью не меньше 1 − q/M. Отсюда следует нижняя граница.',11.1,14.5)
block(518,451,'Труднее построить способ измерений, который достигает границы сразу на всех входах. В работе 05 мы покрыли начало диапазона. Здесь мы расширяем интервал у половины рёбер, учитывая, как после проекции распределены связи с отрицательными ответами.',11.1,14.5)
txt(L,545,'Что меняется при переходе к 80',16,ink,1)
txt(L,570,'Фрагмент шкалы измерений от 45 до 50% рёбер',10,muted)
a,b=473/1024,134564197/286560736
f=lambda p:L+W*(p-.45)/.05
rect(L,587,f(a)-L,14,green)
rect(f(a),587,f(b)-f(a),14,'#F5CDB8')
rect(f(b),587,R-f(b),14,green)
for p,label in [(.45,'45%'),(a,'46,1914%'),(b,'46,9584%'),(.5,'50%')]:
    ln(f(p),582,f(p),606,ink,.65)
    align='l' if p==.45 else 'r' if p==.5 else 'c'
    txt(f(p),621,label,9.7,muted,1,align)
block(693,642,'В размерности 80 остаётся открытый интервал шириной около <b>0,767 процентного пункта</b> (светлая полоса). Обе границы уже покрыты. Эта пауза в доказательстве сама по себе ничего не говорит об истинности формулы внутри интервала.',11,14.5)
rect(L,707,W,62,'#F2F1EC',6)
para(L+13,720,W-26,'<b>Статус.</b> Доказательство для размерностей от 3 до 79 опирается на конечные сертификаты. Универсальная гипотеза остаётся открытой. Работа подготовлена для независимой проверки.',10.3,13.2,muted)
c.showPage()

head(2,'Как закрыть пробел в размерности 50')
block(161,105,'Удобно описывать бюджет числом <b>h = n − 1 − 2nq/M</b>. В размерности 50 прежний пробел целиком помещается между h = 41/16 и h = 45/16. Для всего отрезка достаточно одной схемы с регулируемым числом измерений.',11.1,14.6)
rect(L,175,W,166,'#E1F2EC',8)
for i in range(16):
    x=L+16+(i%4)*34
    y=191+(i//4)*34
    rect(x,y,30,30,green if i<15 else white,3)
    txt(x+15,y+19,'45' if i<15 else '0',10,white if i<15 else rust,1,'c')
txt(210,205,'16 блоков случайной грани',14,ink,1)
para(210,218,325,'Выбираем случайную 49-мерную грань и измеряем в ней все рёбра вдоль четырёх случайных осей. Их биты делят грань на 16 блоков. В 15 блоках измеряем все 45 оставшихся направлений. В одном случайном блоке пропускаем все 45.',10.8,14.4)
txt(210,320,'Числа на рисунке — измеренные направления внутри блока.',9,muted)
block(425,362,'Для этой схемы h = 45/16. Затем измеряем случайную долю <b>(45/16 − h)/2</b> рёбер между двумя половинами куба, максимум одну восьмую. Число таких рёбер целое для любого допустимого бюджета. Это даёт все нужные промежуточные значения.',11.1,14.7)
txt(L,457,'Почему достаточно двух концов отрезка',16,ink,1)
block(542,474,'После получения стоков варианты ответов сводятся к выбору корня в дереве. В нём каждая ось встречается не более одного раза. Поэтому вычисляемая оценка линейно зависит от доли измеренных рёбер между половинами. Обе крайние оценки доказаны вручную на странице 5 английской записки.',11.1,14.6)
txt(L,568,'Что можно проверить отдельно',16,ink,1)
block(648,583,'<b>Без таблиц.</b> Для любой размерности n от 16 формула верна при −1 ≤ h ≤ 2 + 1/(2K), где K — наименьшее нечётное число, строго большее округлённого вверх двоичного логарифма n. Это часть диапазона у половины рёбер.',11,14.5)
block(714,649,'<b>По сертификатам.</b> Программа verify.py проверяет 1 418 отрезков в размерностях 50–100. Для каждого она пересчитывает оценки при всех допустимых числах связей. Всего проверено 202 488 неравенств в точной арифметике.',11,14.5)
ln(L,719,R,719)
block(784,732,'Обоснования и источники приведены в английской статье. Работа открыта для независимой проверки.',9.8,13.1,muted)
c.showPage()
c.save()
