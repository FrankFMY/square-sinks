"""Generate the Russian two-page explanation. Set PLEX_DIR for IBM Plex Sans."""
import os, math
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"experiments"))
from verify import witness,inspect,decode,edges
fonts=Path(os.environ.get("PLEX_DIR","/usr/share/fonts/truetype/artifacts/ibm-plex-sans"))
for name,file in [('Regular','IBMPlexSans_400Regular.ttf'),('Bold','IBMPlexSans_700Bold.ttf')]:
    fm.registerFont(TTFont(name,str(fonts/file)))
fm.registerFontFamily('Regular',normal='Regular',bold='Bold')
W,H=A4
L=44;R=W-L;D=R-L
c=Canvas('One-Bit-RU.pdf',pagesize=A4,invariant=True,initialFontName='Regular')
c.setTitle('Шесть совпадений и один решающий бит')
c.setSubject('Проверяемый пример из дискретной математики. Рабочая версия для обсуждения.')
c.setAuthor('Square Sinks | FrankFMY')
ink='#142B3A'; muted='#405669'; green='#006D64'; pale='#E7F4EE'; clay='#A73F21'; peach='#FBEDE6';rule='#C3D7D7'; paper='#FCFBF7'
def block(x,y,w,h,fill,r=0):
    c.setFillColor(HexColor(fill));c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
def tx(x,y,txt,s=10,color=ink,bold=False,align='l'):
    c.setFillColor(HexColor(color));c.setFont('Bold' if bold else 'Regular',s)
    {'l':c.drawString,'r':c.drawRightString,'c':c.drawCentredString}[align](x,H-y,txt)
def seg(x,y,xx,yy,col=rule,th=.7):
    c.setStrokeColor(HexColor(col));c.setLineWidth(th)
    c.line(x,H-y,xx,H-yy)
def para(x,y,w,t,s=12,leading=16,col=ink):
    ps=ParagraphStyle('p',fontName='Regular',fontSize=s,textColor=HexColor(col),leading=leading,
                      spaceAfter=0,spaceBefore=0,allowWidows=True,allowOrphans=True)
    p=Paragraph(t,ps); _,h=p.wrap(w,H)
    p.drawOn(c,x,H-y-h)
    return y+h
def base(p,tag):
    block(0,0,W,H,paper)
    block(L,28,8,8,green)
    tx(L+15,36,'SQUARE SINKS    /    ДИСКРЕТНАЯ МАТЕМАТИКА',9,green,True)
    tx(R,36,tag,9,muted,True,'r')
    seg(L,47,R,47)
    seg(L,791,R,791)
    tx(L,810,'Артём Прянишников    /    Руководитель проекта    /    Материал для обсуждения',9,muted)
    tx(R,810,'0%d   /   02'%p,9,green,True,'r')
def bits3(v):return format(v,'03b')[::-1]
A=witness(3,3)
profile,bad=inspect(3,A)
variants=decode(3,profile)
B=variants[4]
assert len(variants)==4 and inspect(3,B)==(profile,3)
def formula(x,d,second):
    a,b,c=map(int,bits3(x))
    return (not(b and c),not a or c,(a or b) if second else 1)[d.bit_length()-1]
for v,law in enumerate((A,B)):
    for x,d in edges(3):
        assert (law[x,d]&d!=0)==formula(x,d,v)
        assert formula(x,d,v)==formula(x|d,d,v)
for root,law in variants.items():
    assert bool(inspect(3,law)[1])==(root==4)
    assert (law[0,4]==0)==(root==4)
base(1,'01    /    ОПЫТ')
tx(L,94,'Шесть совпадений',36,ink,True)
tx(L,131,'и один решающий бит',36,ink,True)
end=para(L,152,D,'Представь две программы с тремя переключателями. Во всех парных тестах они дают одинаковые ответы. В одной есть переключатель с постоянным значением. В другой каждый зависит от соседей. Как их различить?',13.2,18)
assert end<229,end
tx(L,252,'Две программы на трёх битах',18,ink,True)
end=para(L,264,D,'У A и B в обеих программах одинаковые правила. Если B = C = 1, то A выбирает 0, иначе 1. Если A = 1 и C = 0, то B выбирает 0, иначе 1. Программы расходятся только в правиле для C.',11.6,15.8)
assert end<=328,end
for i in [0,1]:
    x=L+i*(D/2+5)
    block(x,330,D/2-5,70,peach if i else pale,6)
    tx(x+12,351,'ПРОГРАММА '+('II' if i else 'I'),9.5,clay if i else green,True)
    tx(x+12,377,'C = A ИЛИ B' if i else 'C = 1',17,ink,True)
    tx(x+12,391,'C равен нулю, только если A = B = 0.' if i else 'C всегда выбирает единицу.',9.5,muted)
tx(L,433,'Фиксируем один бит и решаем два уравнения',16.9,ink,True)
end=para(L,443,D,'В каждой строке один переключатель удерживают в указанном положении. Для остальных ищут единственную пару значений, удовлетворяющую их правилам. В таблице показаны все три бита в порядке ABC.',11.6,15.7)
assert end<=505,end
for i in [0,1]:
    x=L+i*(D/2+5)
    ww=D/2-5
    block(x,510,ww,25,ink,3)
    for pos,val in [(11,'Удерживаем'),(125,'I'),(207,'II')]:
        tx(x+pos,527,val,9.7,'#FFFFFF',True,'c' if pos>11 else 'l')
    for j in range(3):
        y=555+24*j;d=1<<j
        tx(x+11,y,'ABC'[j]+' = '+str(i),11.2,ink,True)
        answer=bits3(profile[i*d,7^d])
        for pos in [125,207]:
            tx(x+pos,y,answer,11.5,ink,True,'c')
        seg(x,y+6,x+ww,y+6)
end=para(L,620,D,'Например, при A = 0 правило для B даёт 1. Тогда и C выбирает 1 в обеих программах. Строка 011 совпала, хотя правила для C разные.',11.3,15.4,muted)
assert end<=673,end
block(L,672,D,101,ink,8)
tx(L+15,695,'РЕШАЮЩИЙ ОПЫТ',9.4,'#80DDD0',True)
tx(L+15,722,'Удерживаем A = 0 и B = 0. Читаем C.',18,'#FFFFFF',True)
end=para(L+15,733,D-30,'Программа I даст 1, программа II даст 0. Пока хотя бы один сосед C был свободен, сочетание A = B = 0 в равновесии не возникало.',11.2,14.4,'#FFFFFF')
assert end<=770,end
c.showPage()
base(2,'02    /    ОБОБЩЕНИЕ')
tx(L,93,'Что осталось неизвестным',30,ink,True)
end=para(L,113,D,'Три бита задают восемь вершин куба. Стрелка вдоль ребра ведёт туда, куда предлагает перейти правило соответствующего бита. Вершина, из которой внутри грани не выходит ни одна стрелка, называется стоком.',12.2,16.3)
assert end<=177,end
def dot(x,y,solid):
    c.setLineWidth(1.15);c.setFillColor(HexColor(ink if solid else paper));c.setStrokeColor(HexColor(ink))
    c.circle(x,H-y,4,fill=1,stroke=1)
def arrow(x,y,u,v,col,w):
    dx=u-x;dy=v-y
    size=math.hypot(dx,dy); dx/=size;dy/=size
    a=u-5*dx;b=v-5*dy
    seg(x+4*dx,y+4*dy,a,b,col,w)
    p=c.beginPath();p.moveTo(a,H-b)
    for k in (3.4,-3.4):p.lineTo(a-6.7*dx+k*dy,H-b+6.7*dy+k*dx)
    p.close();c.setFillColor(HexColor(col));c.drawPath(p,fill=1,stroke=0)
for i,law in enumerate((A,B)):
    ox=L+49+i*(D/2+5)
    tx(ox+75,198,('I    /    C ПОСТОЯНЕН','II    /    ВСЕ ЗАВИСЯТ ОТ СОСЕДЕЙ')[i],9.5,clay if i else green,True,'c')
    def pt(x):
        return ox+(x&1)*98+((x>>2)&1)*50,334-((x>>1)&1)*72-((x>>2)&1)*36
    for (x,d),v in law.items():
        color=clay if (x==0 and d==4) else (green if d==4 else '#7D929E')
        arrow(*pt(v^d),*pt(v),color,2.4 if d==4 else 1.1)
    for v in range(8):
        x,y=pt(v)
        root=v==4*i
        dot(x,y,root);tx(x+(16 if v&1 else -16),y+3,bits3(v),9.2,ink,root,'c')
seg(W/2,189,W/2,346)
end=para(L,359,D,'Меняется лишь оранжевая стрелка. У каждого из её концов меньше двух входящих стрелок. Стоком квадрата они быть не могут. Закрашенная точка — вершина без входящих стрелок.',10.6,14.3,muted)
assert end<=405,end
tx(L,426,'Почему одного измерения хватает',17,ink,True)
end=para(L,437,D,'Мы рассматриваем системы, где при любой фиксации части битов у остальных есть ровно одно согласованное состояние. Для каждой пары свободных битов и всех установок остальных известен сток соответствующего квадрата.',11.5,15.3)
end=para(L,end+7,D,'Каждый сток квадрата определяет две стрелки. Можно доказать, что все оставшиеся варианты различаются выбором корня одного дерева — закрашенной точки на схеме. С таблицей на первой странице совместимы четыре корня. Только при корне 001 нет постоянного бита. Оранжевая стрелка отделяет этот вариант от трёх остальных.',11.5,15.3)
assert end<=574,end
tx(L,595,'Сколько ещё нужно измерений для n битов',17,ink,True)
for j,(q,v) in enumerate([('Есть ли хотя бы один постоянный бит?','1'),('Есть ли постоянный среди свободных при любой неполной фиксации?','n − 2'),('Каковы все правила целиком?','n')]):
    y=621+j*24
    tx(L,y,q,10.6,ink)
    tx(R-4,y,v,12.5,green,True,'r');seg(L,y+7,R,y+7)
end=para(L,689,D,'Справа — точный максимум для трёх и более битов при оптимальном выборе дополнительных чтений по уже известной таблице. Сама таблица велика. При десяти битах в ней 11 520 квадратов.',11.2,15.1)
assert end<=744,end
end=para(L,743,D,'Артём Прянишников задал направление исследования и предложил случайные испытания. Для математической постановки задачи, доказательств, кода, вычислений и текста он использовал ChatGPT. Доказательства и источники см. в английской записке.',9.9,13.2,muted)
assert end<=785,end
c.showPage()
c.save()
