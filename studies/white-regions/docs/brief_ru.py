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
c=Canvas('White-Regions-RU.pdf',pagesize=A4,invariant=True,initialFontName='Regular')
c.setTitle('Как измерять границы белых областей')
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

def head(page,title):
    rect(0,0,w,h,'#FCFCF9')
    rect(L,30,7,7,green)
    txt(L+15,37,'SQUARE SINKS    /    РАБОТА 08',9,green,1)
    txt(R,37,'31.12.2026    /    ДЛЯ ПРОВЕРКИ',9,muted,1,'r')
    ln(L,49,R,49,green,1)
    txt(L,85,title,24,ink,1)
    ln(L,789,R,789)
    txt(L,806,'Артём Прянишников    /    Исследовательская записка',9,muted)
    txt(R,806,str(page)+'    /    2',9,green,1,'r')

def block(bottom,y,*args):
    end=para(L,y,W,*args)
    assert end<=bottom,(end,bottom,args[0][:20])

head(1,'Сколько рёбер можно пропустить')
block(174,106,'Выбираем q из M рёбер гиперкуба заранее. Затем получаем их направления и стоки всех квадратов. В каждой грани по условию ровно один сток. Нужно понять, есть ли в каждой грани с рёбрами хотя бы одна ось, вдоль которой все стрелки направлены одинаково. Это свойство называют <b>разложимостью</b>.')
block(230,176,'Иногда ответ меняется при развороте одного ребра, а все стоки квадратов остаются прежними. Если это ребро пропущено, два входа не различить. Отсюда следует нижняя граница. Новая работа показывает, когда её можно достичь.')
rect(L,235,W,98,'#E1F2EC',8)
txt(L+15,258,'МИНИМАЛЬНАЯ ОШИБКА В ХУДШЕМ СЛУЧАЕ',9,green,1)
txt(L+15,291,'R = (M − q) / (2M)',23,green,1)
txt(L+15,316,'Для всех бюджетов от нуля до половины рёбер в размерностях от 3 до 114.',11,ink)
txt(L,367,'Где работает формула',16,ink,1)
for y,a,b in [(389,'3–114','Вся первая половина доказана аналитически. В доказательстве нет таблиц деревьев и перебора вариантов выборки.'),
              (443,'115–119','Вся первая половина закрыта при использовании прежних компьютерных сертификатов для части малых бюджетов.'),
              (497,'Любое n ≥ 3','Аналитически закрыты доли до 43,75%, от 46,8725% до 46,875% и полоса от ½ − 13/(8n) до ½ с учётом допустимых бюджетов.')]:
    ln(L,y-7,R,y-7)
    txt(L,y+11,a,12,green,1)
    assert para(L+108,y,W-108,b,10.8,14)<=y+45
txt(L,575,'Что изменилось на конкретном примере',15,ink,1)
block(644,590,'При n = 96 и измерении примерно 47% рёбер раньше получались границы 26,50–26,59%. Теперь доказана точная формула. Для выбранного целого числа измерений ошибка при округлении равна <b>26,50%</b>.')
rect(L,652,W,103,'#F9ECE3',7)
txt(L+14,677,'ПЕРВЫЙ ПРОБЕЛ В ОБЪЕДИНЁННОМ РЕЗУЛЬТАТЕ',9,rust,1)
txt(L+14,702,'n = 120     ·     7213/15360 < q/M < 1442797/3072000',13,rust,1)
assert para(L+14,714,W-28,'Остаётся промежуток шириной около 0,0064 процентного пункта по доле измерений. Он указывает, где заканчивается доказательство.',10.5,13)<=749
c.showPage()

head(2,'Как устроена новая выборка')
block(158,105,'Теорема 8 работы 07 исключила схемы, у которых при фиксированной доле измерений ниже половины почти весь объём приходится на всё более крупные проекции. В работе 08 проверены два способа обойти это ограничение.')
txt(L,181,'1    Измеряем половину рёбер на границах',15,ink,1)
# A slice of a facet split into 16 equal cells with two touching subcubes.
rect(L,206,152,152,'#E2F3ED')
rect(L+76,206,76,152,ink)
rect(L+76,206,38,38,'#9ADAC4')
rect(L+114,206,19,38,'#51B8A0')
for u,v,a,b in [(76,38,76,152),(76,38,133,38),(133,0,133,38),(114,0,114,38)]:
    ln(L+u,206+v,L+a,206+b,rust,2)
txt(L+38,291,'½',16,green,1,'c')
txt(L+114,302,'Остаток',10,white,1,'c')
assert para(L+171,202,W-171,'Половину куба оставляем белой. В другой половине выбираем два соседних подкуба. На рисунке они занимают 1/8 и 1/16 правой части. Оранжевые линии показывают границы, включая общую сторону подкубов.',10.8,14)<=282
assert para(L+171,287,W-171,'На каждой оси независимо выбираем ровно половину граничных рёбер. Оставшиеся измерения проводим в тёмной области. При n = 10 из 5120 рёбер можно выбрать 2048 и получить ошибку 30%.',10.8,14)<=364
block(450,377,'В дереве возможных ответов каждая ось встречается только один раз. Поэтому для области с d выходами вероятность нужного сочетания решений на границе равна 1/2ᵈ. Суммарную гарантию удалось оценить через максимальную степень дерева. Подробный вывод дан на страницах 3–5 английского текста.')
txt(L,476,'2    Сочетаем блоки разной глубины',15,ink,1)
block(568,494,'Во второй схеме целиком измеряем рёбра, разделяющие блоки. Часть блоков сохраняет от пяти до восьми осей проекции. Для них выводим оценки через выпуклость. На остальных участках регулируем число измерений. Полученные интервалы перекрываются вплоть до размерности 114 без прежних сертификатов.')
rect(L,573,W,114,'#F9ECE3',7)
txt(L+14,596,'ПОЧЕМУ ЗАДАЧА ОСТАЁТСЯ ОТКРЫТОЙ',9,rust,1)
assert para(L+14,607,W-28,'Теорема 7 проверяет любую схему по измерениям в соседних вершинах. При n = 120 схема по чётности семи битов даёт ошибку выше 26,6530% при любом правиле ответа. Другая схема даёт не более 26,520183% при том же бюджете. Оптимум пока неизвестен. Расчёт приведён на странице 15.',10.6,14)<=681
block(768,703,'<b>Статус.</b> Черновик для независимой проверки. Артём Прянишников поставил задачу и предложил изменить стратегию после теоремы 8. ChatGPT разработал математические аргументы, написал и выполнил проверки, подготовил текст. Код и доказательства доступны в репозитории FrankFMY/square-sinks.',10.2,13,muted)
c.linkURL('https://github.com/FrankFMY/square-sinks/tree/main/studies/white-regions',(L,h-770,R,h-702),relative=0,thickness=0)
c.save()
