# -*- coding:utf-8 -*-
"""The three reception programmes. Banquet length and width are textual.
The site in the second terrace, table plan and decorative orders are conjectural.
"""
from joinery import *
from vertical import paired,guarded_floor
from layout import banquet_plan,tables
from chambers import meeting_table
from tesserae import tablet
from signs import plaque,inscription
def dinnerboard(n=14):
    w=.616*n+.019;g=Geo()
    for s in (-1,1):
        for i in (-1,0,1):
            x=i*(w/2-.277)
            g.slab(x,.412*s,0,.798,.152,.154,'oak',b=.031)
            g.slab(x,.412*s,.038,.117,.161,.161,'brass',b=.024)
        g.box(s*(w*.5-.039),0,.654,.091,1.263,.336,'linen')
        g.box(0,s*.622,.628,w-.039,.027,.391,'linen')
        g.box(0,s*.639,.481,w-.033,.009,.013,'gold')
    g.box(0,0,.777,w,1.277,.133,'linen',b=.032,edge=.022)
    g.slab(0,0,.839,.85,w-.016,.223,'wine')
    for s in (-1,1):g.slab(0,.094*s,.846,.853,w-.039,.01,'brass')
    return g
def glass(m='waterglass'):
    g=Geo()
    g.lathe(0,0,[(0,.042),(.005,.042),(.011,.017),(.017,.007),(.07,.005),(.081,.015),
        (.112,.041),(.159,.036),(.163,.037),(.165,.034),(.159,.032),(.116,.037),(.096,.021),(.09,.009)],m,14)
    return g
def cover():
    g=Geo()
    g.lathe(0,0,[(0,.072),(.003,.092),(.018,.12),(.028,.126),(.033,.123),(.031,.111),(.017,.087),(.016,.072)],'china',28)
    g.ring(0,0,.029,.034,.122,.004,'brass',28)
    for s in (-1,1):
        g.box(s*.159,-.02,.008,.015,.162,.012,'chrome',b=.005)
        if s>0:g.box(s*.153,.065,.012,.024,.117,.009,'chrome',b=.004)
        else:
            g.box(s*.159,.046,.009,.032,.028,.011,'chrome',b=.004)
            for v in (-1,0,1):g.box(s*.159+v*.013,.088,.009,.005,.067,.007,'chrome')
    g.extend(glass(),(.165,.154,0.))
    g.extend(glass(),(.224,.106,0.),0,.732)
    g.prism([(-.066,-.04),(.062,-.073),(.054,.073)],.031,.051,'linen')
    g.prism([(-.065,-.038),(-.046,.073),(.053,.073)],.031,.054,'ppr')
    g.box(-.214,.082,.009,.096,.055,.017,'ppr',-.046)
    return g
def rose(j):
    # A turned cup for each petal. Four tapered sections; all individual
    # petals are closed solids rather than one-sided texture billboards.
    g=Geo()
    tones=(('petal','crimson','wine'),('ivoryrose','petalpeach','honey'),('crimson','petal','wine'))[j%3]
    for layer,(num,r,h,w) in enumerate([(7,.054,.037,.032),(6,.041,.049,.027),(4,.023,.059,.017)]):
        for i in range(num):
            a=TAU*(i/num+.054*layer+.03*j)
            rings=[]
            for t,u,d,z in ((.0,.16,.088,.0),(.51,.595,.78,.459),(.83,.831,1.,.877),(1.,1.,.679,1.)):
                ring=[]
                for n in range(8):
                    phase=n*TAU/8
                    x=w*d*cos(phase)
                    y=-r*u-.0041*sin(phase)+.007*d*cos(phase)**2
                    zz=h*(z+.029*cos(j+i*6.71))+d*.0031*sin(phase)-.0042*cos(phase)**2*t
                    ring.append((x*cos(a)-y*sin(a),x*sin(a)+y*cos(a),zz))
                rings.append(ring)
            g.loft(rings,tones[layer],True)
    g.ball((0.,0.,.051),(.011,.011,.014),tones[-1],7,4)
    return g
def centrepiece():
    g=Geo()
    g.lathe(0,0,[(0,.089),(.011,.096),(.023,.089),(.049,.053),(.059,.05),(.107,.078),
        (.157,.098),(.189,.086),(.213,.064),(.235,.076),(.238,.066),(.179,.061)],'brass',32)
    for r,h in [(.074,.219),(.094,.172),(.081,.122),(.057,.067),(.087,.018)]:
        g.ring(0,0,h,h+.008,r,.014,'gold',28)
    for j in range(12):
        a=j*TAU/12
        r=.168+.018*sin(2.83*j)
        p=radial(a,r,.313+.044*cos(j*3.16))
        g.rod((0.,0.,.136),p,.0034,'leaf',6)
        g.ball(radial(a+.234,.137,.238),(.027,.084,.007),'leaf2',9,5,(-.356,.062,a+.234))
        g.ball(radial(a-.164,.118,.247),(.022,.076,.008),'leaf',9,5,(.34,.011,a-.164))
        g.extend(rose(j%3),p,a,.80+.169*(1.007+sin(j)))
    for j in range(6):
        a=j*TAU/6+.32
        p=radial(a,.065,.372+.046*sin(3.6*j))
        g.rod((0.,0.,.179),p,.0037,'leaf2',5)
        g.extend(rose(2-j%3),p,a,.929)
    g.extend(rose(0),(0.,0.,.436),.93)
    return g
def candle():
    g=Geo();g.lathe(0,0,[(0,.079),(.024,.081),(.064,.031),(.234,.019),(.243,.034),(.31,.019)],'brass',12)
    for s in (-1,0,1):
        h=.312-.066*abs(s);x=s*.132
        if s:g.pipe([(0,0,.118),(x*.8,0,.154),(x,0,h)],.013,'brass',7)
        g.cyl(x,0,h,h+.041,.042,'brass',10)
        g.cyl(x,0,h+.034,h+.243,.021,'edge',12)
        g.ball((x,0,h+.267),(.011,.009,.028),'bulb',7,4)
    return g
def banquet_curtain():
    g=Geo()
    for i in range(9):
        x=(i-4)*.144
        pts=[]
        for z,f in ((.341,1.25),(.896,1.078),(2.993,.821),(3.84,.563),(6.381,.781),(9.223,.94),(11.849,1.11)):
            pts.append((x*f,.143*sin(i*1.389)+.081*cos(z),z))
        g.pipe(pts,[.178,.17,.151,.117,.141,.163,.189],'wine',9)
    g.slab(0.,0.,3.673,3.918,.928,.649,'gold',b=.143)
    return g
def banquet():
    F=Frame('F1',(0,-89.,40.));h=12.943
    boxroom(F,122,20,h,rear=[(-39.809,3.731,3.546),(0.,4.272,5.624),(39.809,3.731,3.546)],
        left=[(0.,5.066,6.022)],right=[(0.,5.066,6.022)],profile=2,
        walls='pearl',base='oldred',floor='coolfloor',rim='oldred',ceil=False,omit=(0,))
    g=Geo()
    g.extend(windows(122.294,h,13,'pearl',.46,'day','brass',1.316,1.493),(0,-10.23,0),pi)
    g.slab(0,0,h,h+.339,122.511,20.621,'pearl')
    for s in (-1,1):
        for q in (-1,1):
            g.slab(s*60.691,q*6.024,.109,h-.36,.638,2.233,'honey',b=.091)
            g.slab(s*60.411,q*6.024,1.082,h-.364,.277,1.398,'rose',b=.087)
            g.slab(s*60.231,q*6.024,1.166,h-.442,.112,.671,'gold')
            F.use('Бра • бронза',sconce,'Бра',(s*60.962,q*3.787,4.183),-s*pi/2,1.7)
        borrowed(F,'Венок, земной шар и звезда','Торцевой рельеф',(s*60.662,0,9.129),.549,-s*pi/2,'Рельефы','honey','brass')
    for i in range(12):
        x=(i-5.5)*9.85
        g.box(x,9.724,5.671,.437,.849,11.248,'rose',b=.177)
        g.box(x,9.268,6.412,.17,.123,9.716,'gold')
    for i in range(11):
        x=(i-5)*9.85
        if i not in (1,5,9):
            tablet(F,(x,9.843,6.892),8.683,7.395,2 if i%2 else 0,11+i)
            for q in (-1,1):g.box(x,9.81,6.892+q*3.796,8.81,.25,.144,'brass')
        else:
            for q in (-1,1):g.slab(x+3.11*q,9.755,.061,11.669,.566,.703,'honey',b=.169)
        F.area((x,6.412,11.373),(x,9.411,5.393),729,7.286,2.763,PEACH,'Панно')
    for i in range(13):
        x=(i-6)*9.36
        g.box(x-4.692,0,h-.497,.697,19.691,.984,'rose',b=.144)
        g.box(x-4.692,0,h-.97,.367,19.812,.159,'gold')
        frame(g,x,0,h-.374,8.918,18.817,.337,.643,'pearl')
        frame(g,x,0,h-.383,8.116,18.093,.141,.629,'brass')
        for j in (-1,1):
            y=j*4.616
            frame(g,x,y,h-.291,7.476,7.995,.32,.432,'honey')
            rosette(g,x,y,h-.216,2.853,16,th=.057)
            F.use('Подвесная люстра',crystal,'Хрусталь',(x,y,h-.281),0,1.46)
            F.area((x,y,h-4.218),(x,y,.567),974,4.752,3.886,WARM,'Зал • свечения')
            F.area((x,y,h-2.242),(x,y,h-.238),398,3.243,2.726,PEACH,'Подсветка свода')
        F.area((x,-9.318,8.852),(x+4.151,1.153,.635),1775 if i%2 else 2223,6.284,7.246,DAY,'День')
    for i in range(14):
        x=(i-6.5)*9.36
        F.use('Портьера • банкет',banquet_curtain,'Драпировка',(x,-9.637,0.))
    F.send(g,'Карнизы и рамки','Длинный зал')
    places=banquet_plan()
    F.field('Гость на приёме',lambda:chair('guest'),'Расстановка',places,'Банкет','Стулья · 2 000')
    F.field('Столовый прибор',cover,'Фарфор и хрусталь',
        [(x,y+(.547 if a==0 else -.547),.847,a) for x,y,z,a in places])
    for n in (13,14):
        F.field('Стол на '+str(2*n),lambda:dinnerboard(n),'Столы',
              [(x,y,0.,0.)for x,y,v in tables() if n==v])
    F.field('Низкая ваза',centrepiece,'Убранство столов',[(x,y,.852,0.)for x,y,v in tables()])
    F.field('Канделябр',candle,'Убранство столов',[(x+s*2.277,y,.852,0.)for x,y,v in tables()for s in (-1,1)])
    F.view(45,'Банкет · 122 метра',(-58.344,-.281,1.681),(1.24,1.267,4.321),25.861,.081)
    F.view(46,'Банкет · свет с площади',(35.578,7.168,4.956),(11.224,-2.366,2.813),22.361,.093)
    F.view(47,'Хрусталь на двоих',(5.149,-.379,1.666),(5.891,1.513,1.052),39.611,.017,4.5)
    F.view(48,'Вечерняя сервировка',(-2.012,3.298,1.478),(12.881,-3.667,1.174),42.514,.072,5.8)
def kitchens():
    F=Frame('F4',(0.,-72.698,40.))
    d=11.943
    boxroom(F,122,d,6.852,left=[(-1.93,3.23,3.154)],right=[(-1.93,3.23,3.154)],
      walls='cream',base='teal',profile=1,ceil=False,omit=(0,),floor='coolfloor')
    ceiling_grid(F,122,d,6.852,15,2,'op',441,NEUTRAL,False)
    g=Geo()
    for i in range(12):
        x=(i-5.5)*9.61
        for y in (-2.331,.487):
            g.slab(x,y,0,.816,6.478,1.394,'oak',b=.092)
            g.box(x,y,.869,6.598,1.508,.184,'chrome',b=.088,edge=.018)
            g.slab(x,y,.942,.995,6.563,1.484,'pearl',b=.076)
            for j in (-2,-1,0,1,2):
                xx=x+j*1.233
                g.box(xx,y-.702,.448,1.162,.058,.663,'walnut')
                g.box(xx,y-.758,.658,.446,.049,.062,'brass')
                if y>0:
                    g.cyl(xx,y,.991,1.016,.372,'iron',18)
                    g.cyl(xx,y,1.016,1.367,.229,'chrome',18,.252)
                    g.cyl(xx,y,1.366,1.411,.27,'brass',18,.144)
                    g.cyl(xx,y,1.41,1.446,.059,'woodline',12)
                else:
                    for q in (-1,1):
                        g.cyl(xx+q*.257,y,.99,1.218,.174,'china',16)
                        for k in range(6):g.cyl(xx+q*.257,y,1.014+.034*k,1.034+.034*k,.196,'china',16)
        g.box(x,.471,2.968,6.811,1.727,.314,'chrome',b=.118)
        g.box(x,.471,3.149,6.45,1.426,.351,'iron')
        for q in (-1,1):
            g.cyl(x+q*2.216,.471,3.291,6.862,.314,'cold',16)
        g.box(x,5.237,1.507,7.362,1.134,3.012,'oak')
        for k in range(6):
            xx=x+(k-2.5)*1.202
            g.box(xx,4.649,1.481,1.154,.114,2.795,'skyline'if k%2 else 'walnut')
            g.box(xx+.383,4.536,1.435,.043,.052,.482,'brass')
    F.send(g,'Вытяжка и посудная','Буфетные')
    F.view(49,'Подача из буфетной',(-.611,-4.742,1.718),(5.872,1.188,1.411),28.596,.059)

def order_hall(j):
    sign=2*j-1;F=Frame('F2' if not j else 'F3',(sign*83.041,-30.761,40.));h=11.727
    tone='oldred'if not j else 'teal'
    boxroom(F,24.2,48.2,h,front=[(0.,5.889,5.534)],walls='rose' if not j else 'cream',
        floor='ivfloor'if not j else 'ash',base=tone,rim=tone,
        glass=(2 if sign<0 else 3,),profile=2,ceil=False)
    g=Geo();g.slab(0,0,h,h+.384,24.261,48.688,'pearl')
    for i in range(6):
        y=(i-2.5)*7.761
        for k in (-1,0,1):
            x=k*7.745
            frame(g,x,y,h-.391,7.741,7.735,.44,.811,'honey'if not j else 'walnut')
            frame(g,x,y,h-.764,6.987,7.012,.143,.156,'brass')
            if k!=0:rosette(g,x,y,h-.103,2.432,16,'gold','pale',.071)
            else:
                g.cyl(x,y,h-.133,h,3.14,'rose',36)
                F.use('Подвесная люстра',crystal,'Люстры',(x,y,h-.131),0,1.45)
            F.area((x,y,h-3.992),(x,y,h-.34),197,3.851,3.932,SAND,'Отражение')
            F.area((x,y,h-4.127),(x,y,.884),632,3.844,4.036,PEACH,'Вниз')
        F.area((sign*11.456,y,7.329),(-sign*1.734,y+1.486,.477),2228,6.334,6.331,DAY,'Окно')
        P=F.shift(x=-sign*11.779,y=y,a=sign*pi/2)
        tablet(P,(0,-.046,6.032),6.583,5.483,0 if not j else 2,i+14)
        P.use('Диван • малахит',sofa,'Скамьи',(0,-.567,0))
        for s in (-1,1):
            P.use('Бра • бронза',sconce,'Бра',(2.944*s,-.074,2.117))
            P.use('Фикус • центральный',planter,'Кашпо',(s*2.39,-.625,0))
        x=sign*8.761
        F.use('Колонна приёма '+str(j),
              lambda:drum(11.443,.528,'honey' if not j else 'jade',tone,'brass',16),'Колонны',(x,y,0.))
        if i==0:F.send(plaque('ОРДЕНСКИЙ ЗАЛ' if not j else 'ПРИЁМ',.318),'Портал','Надпись',(0,-23.84,6.602),pi)
    if not j:
        for i in range(4):
            g.slab(0,19.011+i*.315,0.,.162*(i+1),14.312,10.446-i*.636,tone,b=.103)
            g.box(0,13.789+.632*i,.156+.162*i,14.313,.041,.041,'gold')
        g.slab(0,23.682,.621,10.684,12.681,.589,'oldred')
        g.slab(0,23.194,2.411,9.362,10.663,.523,'rose')
        # Rosette in the form of an order; no claim to depict an actual award.
        for i in range(48):
            a=TAU*i/48
            g.xz([(0,5.953),(2.991*cos(a-.047),5.953+2.991*sin(a-.047)),
                  (3.322*cos(a),5.953+3.322*sin(a)),(2.991*cos(a+.047),5.953+2.991*sin(a+.047))],22.771,22.966,'brass')
        for z,w,c in [(22.714,2.677,'gold'),(22.646,2.479,'redgem')]:
            g.xz([(x,5.953+y)for x,y in star_shape(5,w,w*.494)],z,z+.08,c)
        g.ball((0,22.406,5.954),(.742,.259,.742),'gold',28,8)
        for k in (-1,1):
            R=F.shift(4.738*k,19.26,.648)
            R.use('Стол • награждение',lambda:table((3.142,.939),1),'Протокол')
            for t in (-1,0,1):
                g.box(4.738*k+.73*t,19.243,1.54,.398,.266,.082,'oldred',b=.022)
                g.ring(4.738*k+.73*t,19.243,1.582,1.605,.087,.019,'brass',16)
        for s in (-1,1):
            for i in range(6):F.use('Скамья • награды',lambda:sofa('oxhide'),'Скамьи',(s*6.67,-13.11+4.142*i,0.),-s*pi/2)
        g.slab(0,-.202,.003,.018,3.543,27.715,'wine')
        for s in (-1,1):g.slab(s*1.653,-.202,.014,.021,.066,27.718,'gold')
        F.view(50,'Орденский зал',(-4.791,-15.834,1.627),(1.681,15.193,3.775),23.202,.127)
        F.view(51,'Знак на стене',(3.764,11.148,1.997),(-.192,22.919,4.637),29.231,.089)
    else:
        meeting_table(F.shift(y=-10.068,a=pi/2),10)
        for s in (-1,1):
            for y in (7.281,12.882,18.533):
                F.use('Диван • малахит',sofa,'Мягкая группа',(s*3.861,y,0.),-s*pi/2)
                F.use('Стол ломберный',lambda:table((1.829,1.202)),'Мягкая группа',(s*1.934,y,0),pi/2,(.991,.95,.612))
                for x in (-.553,.553):
                    g.extend(glass(),(s*1.934,y+x,.528))
            g.slab(s*2.243,23.418,0,2.919,.834,1.263,'teal',b=.09)
            g.slab(s*2.274,23.326,.0,.396,1.138,1.416,'pearl',b=.098)
            F.use('Золотое бра',sconce,'Бра',(s*3.284,23.724,2.526))
        g.slab(0,23.296,0,2.621,3.766,.797,'shadow')
        g.slab(0,23.271,2.469,2.914,4.873,1.167,'teal')
        g.slab(0,23.327,2.897,3.173,5.826,1.655,'ivfloor',b=.121)
        g.slab(0,23.816,3.513,8.99,5.017,.317,'brass',b=.179)
        g.slab(0,23.696,3.759,8.788,4.647,.273,'mirror',b=.151)
        g.slab(0,22.227,.0,.169,5.921,1.443,'teal',b=.141)
        for i in range(6):
            x=(i-2.5)*.464
            g.rod((x-.651,22.931,.389),(x+.251,22.829,.641),.125,'oak',10)
        for s in (-1.,1.):
            F.use('Канделябр • камин',candle,'Камин',(s*2.243,22.921,3.173),0.,1.912)
            F.use('Цветы • камин',centrepiece,'Камин',(s*7.827,23.143,3.847),.261*s,2.47)
            g.slab(s*7.83,23.476,.041,.748,4.98,1.165,'walnut',b=.044)
            g.slab(s*7.83,23.459,.0,.171,5.172,1.265,'oak',b=.048)
            g.slab(s*7.83,23.408,3.761,3.862,5.215,1.307,'pearl',b=.064)
            g.slab(s*7.83,23.441,.601,.683,5.052,1.212,'brass')
        for x in (.0,1.,-1.):
            g.slab(x*.841,22.95,3.172,3.357,.681,.608,'bronze',b=.17)
            g.lathe(x*.841,22.943,[(3.311,.235),(3.488,.199),(3.561,.363),(3.887,.192),(3.913,.228)],'gold',16)
        g.slab(0,12.95,.003,.021,10.964,17.841,'wine',b=.132)
        for s in (-1.,1.):
            for k in range(3):
                g.slab(s*(5.321-k*.086),12.95,.017,.023,.037,17.512-k*.172,'edge')
                g.slab(0,12.95+s*(8.763-k*.086),.018,.023,10.676-k*.172,.037,'edge')
        for i in range(14):g.slab((i-6.5)*.226,22.849,.109,1.03,.058,.077,'brass')
        g.box(0,22.846,.974,3.227,.13,.106,'gold')
        for s in (-1,1):
            for i in range(5):
                g.box(s*7.83,23.489,1.013+.628*i,4.967,1.136,.638,'oak')
                g.box(s*7.83,22.821,1.014+.628*i,4.683,.192,.462,'walnut')
                g.box(s*7.83,22.674,1.043+.628*i,.492,.129,.087,'brass')
        F.view(52,'Дипломатический приём',(3.161,-19.471,1.78),(-3.876,-2.082,2.734),23.335,.074)
        F.view(53,'В гостиной у камина',(-4.469,5.134,1.691),(-.467,17.337,1.76),30.824,.08)
    F.send(g,'Приём · обстановка','Отделка')
def business_lamp_local():
    from tower import business_lamp
    return business_lamp()
def connection(j):
    s=2*j-1;F=Frame('F4',(s*78.32,-89.,40.))
    # Lower entry on the outer landing, independent from the three public flows.
    T=F.shift(z=-31.)
    paired(T,10,.155,.316,True,'Лестница приёмов')
    g=Geo()
    guarded_floor(g,-17.,17.,-10.,10.,0.,0.,0)
    g.slab(0,-6.791,-31.447,-31.,34.,34.267,'coolfloor')
    g.extend(wall(34.,30.967,[(0.,5.46,5.862)],'pearl','teal',.38,2),(0.,-23.771,-31.),pi)
    g.extend(wall(34.,30.974,[],'pearl','teal',.38,1),(0.,10.189,-31.))
    for q in (-1,1):
        g.extend(wall(33.97,31.,[],'cream','teal',.388,1),(q*17.194,-6.773,-31.),-q*pi/2)
        g.slab(q*9.907,-6.528,-24.411,-24.008,14.163,34.065,'pearl')
        T.use('Колонна • особая',lambda:drum(6.571,.733,'rose'),'Подходы',(q*4.571,-17.144,0.))
        T.use('Диван • малахит',sofa,'Подходы',(q*7.771,-15.369,0.))
        T.area((q*4.011,-21.312,4.718),(q*4.157,-10.37,1.027),917,5.016,3.895,DAY,'Свет с улицы')
        for y in (-18.,-11.,-5.,3.):
            strip(g,10.773*q,y,-24.436,5.367,4.599)
            T.area((q*10.348,y,6.197),(q*10.431,y,.317),352,5.419,4.053,PEACH,'Порог')
    g.slab(0,-14.368,-24.451,-24.073,6.049,18.653,'pearl')
    g.slab(0,-29.377,-31.471,-31.,34.,11.529,'river')
    g.slab(0,-29.377,-9.411,-8.898,34.,11.529,'pearl')
    g.slab(0,-7.08,0.,.004,3.75,5.849,'oldred')
    g.extend(wall(34.,10.81,[(4.721*s,4.644,5.26)],'pearl','oldred',.328,2),(0.,10.174,0.))
    g.extend(windows(34.,10.81,6,'rose'),(0,-10.184,0.),pi)
    g.extend(windows(20.32,10.81,4,'rose'),(s*17.181,0,0.),-s*pi/2)
    g.slab(0,0,10.763,11.139,34.513,20.329,'pearl')
    for q in(-1,1):
        for v in(-1,0,1):
            x=q*11.129;y=v*6.576
            F.use('Подвесная люстра',crystal,'Люстры',(x,y,10.766))
            F.area((x,y,8.002),(x,y,.327),893,5.621,4.357,NEUTRAL,'Свет фойе')
    F.area((0.,-8.992,6.32),(4.064,-1.243,1.227),1452,9.137,5.831,DAY,'Окно')
    for q in (-1,1):
        w=11.119*q
        for u in (-1,1):
            P=F.shift(w,7.461*u,0,pi if u<0 else 0.)
            P.use('Скамья приёмов',lambda:sofa('wine'),'Ожидание')
            for sx in (-1.,1.):P.use('Растения • на приёмах',planter,'Ожидание',(sx*2.856,0.,0.),0.,1.247)
            g.slab(w,7.461*u,0.,.017,8.611,3.718,'wine',b=.168)
        T.use('Ваза • стойка приёма',lambda:planter(1),'Зимняя зелень',(q*7.618,-5.846,0.),0.,1.489)
        T.use('Подвес • вход',business_lamp_local,'Свет',(q*9.217,-10.15,6.363),0.,1.371)
        T.area((q*9.217,-10.15,4.49),(q*6.84,-5.433,.871),683,3.867,3.147,WARM,'Боковое освещение')
    for z in (0.,31.):
        for side in (-.483,.483):
            g.cyl(side,-4.366,z-31.+3.577,(10.779 if z>1. else -24.392),.013,'brass',9)
        T.send(plaque('ПРИЁМЫ',.161,'teal','edge'),'Вход','Надписи',(.0,-4.375,z+3.548))
        T.area((.324,-7.038,z+3.842),(2.311,-4.129,z+1.474),399,4.211,2.932,PEACH,'Орнамент у дверей')
    F.send(g,'Лестница и лифтовой холл','Частный вход')
    # The transverse service vestibule joins the banquet and its kitchen to each smaller hall.
    P=F.shift(y=22.486)
    inner=[(-8.114,3.232,3.154)]
    boxroom(P,34.,24.29,10.77,rear=[(s*4.721,5.919,5.588)],
            left=inner if s>0 else (),right=inner if s<0 else (),
            walls='pearl',base='oldred',omit=((0,3) if s>0 else (0,2)),ceil=False)
    ceiling_grid(P,34.,24.29,10.77,4,3,'op',762,PEACH,False)
    for x in (-11.389,-4.661,11.611):
        if abs(x-4.721*s)<4.8:continue
        for y in (-7.311,0.,7.379):P.use('Колонна • поперечная',lambda:drum(10.699,.528,'honey','oldred'),'Колонны',(x,y,0.))
    g=Geo()
    g.extend(windows(24.222,10.722,4,'rose'),(s*17.16,0.,0.),-s*pi/2)
    P.send(g,'Хрустальная галерея','Частный вход')
    if not j:
        T.view(54,'Особый вход',(.418,-18.486,1.69),(1.647,-4.614,2.246),24.977,.063)
        F.view(55,'Верхний вестибюль',(-4.731,-8.213,1.805),(2.447,-2.946,2.294),21.755,.061)
def build():
    report('F · ПРИЁМЫ')
    banquet();kitchens()
    for j in range(2):order_hall(j);connection(j)

