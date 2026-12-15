# -*- coding:utf-8 -*-
"""Small Hall. Semicircular stalls and a balcony. The upper light, sculpture
pairs, proscenium and frieze refer separately to the two published studies.
"""
from joinery import *
from signs import plaque
from layout import small_plan
TA=pi/2
def hall(k='D1'):return Frame(k,(0.,118.,9.))
def semic(g,lo,hi,z0,z1,m,n=122):g.sector(0.,0.,lo,hi,TA,TA+pi,z0,z1,m,n)
def rimlight(g,r,z,wd,key='gold'):
    semic(g,r-.5*wd,r+.5*wd,z-.104,z+.054,key)
def audience():
    F=hall()
    pts=small_plan()
    for name,data in pts.items():
        grp='Балкон' if name[0]=='B' else 'Нижний амфитеатр' if name[0]=='S' else 'Передние ряды'
        F.field('Малый • вишня',lambda:chair('small'),grp,data,'Малый',grp+' '+name+' · '+str(len(data)))
    g=Geo()
    semic(g,.011,13.226,-.548,.003,'ash')
    semic(g,10.137,10.231,-.029,.007,'walnut')
    semic(g,12.451,12.512,-.029,.01,'gold')
    semic(g,12.576,12.811,-.021,.013,'oldred')
    semic(g,38.873,41.511,4.519,5.041,'ivfloor')
    semic(g,39.176,39.266,5.002,5.044,'teal')
    semic(g,40.823,40.923,5.007,5.044,'bronze')
    semic(g,37.127,53.518,8.319,9.0,'pearl')
    semic(g,36.876,37.612,8.913,9.904,'rose')
    semic(g,36.838,37.123,8.641,8.977,'honey')
    semic(g,36.916,37.486,8.328,8.688,'pearl')
    semic(g,36.743,37.622,9.862,10.018,'gold')
    semic(g,50.602,53.316,12.38,12.78,'ivfloor')
    semic(g,51.589,51.667,12.765,12.794,'oldred')
    for i in range(144):
        a=TA+(i+.5)*pi/144
        g.rbox(a,36.822,8.734,9.655,.131,.231,'pearl',b=.036)
        g.rbox(a,36.761,9.033,9.322,.167,.193,'gold',b=.036)
    F.send(g,'Первые ряды и балкон','Отделка')
    for tag,r0,num,n,dr,z0,rise in [('S',13.2,28,12,.92,0,.18),('B',37.7,14,14,.93,9,.27)]:
        for k in range(n):
            g=Geo();ang=pi/n
            for i in range(num):
                r=r0+dr*i;z=z0+rise*(i+1)
                a=.55/r;b=ang-.55/r
                g.sector(0,0,r,r+dr,a,b,z0-.181,z,'oak',7)
                g.sector(0,0,r-.009,r+dr+.01,a,b,z-.044,z+.003,'wine',7)
                g.sector(0,0,r-.017,r+.056,a,b,z-.072,z-.033,'gold',7)
                # Walkable edge along a radial passage is subdivided on the steeper balcony.
                steps=1 if tag=='S'else 2
                for step in range(steps):
                    h=z-rise+rise*(step+1)/steps
                    y=r+dr*(step+.5)/steps
                    g.slab(0,-y,z0-.156,h,1.129,dr/steps+.009,'cream')
                    g.slab(0,-y+dr*.5/steps-.044,h-.051,h+.004,1.111,.061,'brass')
                    if k==n-1:g.rbox(ang,y,z0-.156,h,1.136,dr/steps+.014,'cream')
                if i%3==1:
                    for q in (-1,1):g.slab(q*.49,-r,z-.137,z-.086,.084,.044,'lit')
            F.send(g,'Сектор '+tag+'%02d'%(k+1),'Основания',a=TA+k*ang)
    F.view(28,'Малый зал · полукруг',(12.273,33.121,6.189),(0.,-3.642,8.646),17.424,.092)
    F.view(29,'Малый зал · с балкона',(-34.149,23.616,12.921),(-.478,4.62,9.846),18.163,.092)
    F.view(30,'Перед эстрадой',(-6.232,2.84,1.841),(3.172,33.795,11.032),16.561,.05)
def cloth():
    g=Geo()
    def profile(x,z):
        t=x*TAU/.956
        return .354*sin(t+.046*z)+.063*cos(t*2.044+z*.242)*(.219+.72*abs(z-9.)/9.)
    for side in (-1,1):
        rows=[]
        for k in range(179):
            x=mix(-21.044,.044,k/178)*(-side)
            if side==1:x=mix(-.044,21.044,k/178)
            a=profile(x,1.2);b=profile(x,20.288)
            # Circumference runs +Y then +Z; path is along +X.
            rows.append([(x,a-.134,1.113),(x,a+.127,1.113),(x,b+.084,20.292),(x,b-.119,20.292)])
        # Both strips are swept in ascending x.
        rows.sort(key=lambda r:r[0][0])
        g.loft(rows,'red',True)
    for i in range(46):
        x=(i-22.5)*.91
        g.box(x,-.472,19.42,.923,.496,2.826,'silk',b=.221)
        for h in (18.06,18.393):g.box(x,-.724,h,.916,.107,.066,'gold')
        g.ball((x,-.696,17.925),(.177,.121,.238),'brass',10,5)
    return g
def stage():
    F=hall('D2');g=Geo()
    # 118-1 and 118-2 differ, not least in the curtain. We selected a closed curtain.
    g.slab(0,-6.455,.189,1.133,43.269,11.851,'ash')
    g.slab(0,-7.24,-.362,0,54.851,14.481,'ivfloor')
    g.slab(0,-6.531,.051,1.08,43.399,11.267,'walnut')
    for z,dep,m in [(.099,.163,'gold'),(.194,.115,'oak'),(.914,.171,'brass'),(1.041,.118,'honey')]:
        g.box(0,-.53,z,43.265,dep,.156,m)
    for k in range(96):
        x=(k-47.5)*.442
        g.slab(x,-.497,.17,.826,.062,.115,'brass')
    g.slab(0,-14.497,0,24.338,56.788,.369,'shadow')
    g.slab(0,-7.421,24.218,24.689,56.84,14.884,'dark')
    for q in (-1,1):
        g.slab(q*27.987,-7.41,0,24.335,.437,14.827,'wall')
        for x,z0,h,w,d,m in [(21.717,0,20.011,1.907,4.346,'rose'),(22.503,.051,20.559,.204,4.906,'gold'),
            (23.785,0,20.411,2.317,4.327,'pearl'),(25.927,0,21.808,1.853,4.197,'honey'),
            (27.159,0,24.529,1.697,4.551,'pearl')]:
            g.slab(q*x,-2.469,z0,h,w,d,m,b=.067)
        for k in range(7):
            g.slab(q*(23.136+k*.609),-.15,.992,20.572,.331,.495,'pearl',b=.073)
        for k in range(14):g.box(q*21.605,-.195,4.276+k*.759,1.39,.227,.105,'bronze')
        for k in range(7):
            g.slab(q*19.621,-1.063+.158*k,-.083,1.136-.162*k,2.224,.176,'honey')
        g.slab(q*30.812,-1.522,0,3.983,5.171,3.194,'rose',b=.146)
        g.slab(q*30.812,-1.493,3.929,4.297,5.492,3.49,'gold',b=.226)
        g.slab(q*30.812,-1.493,4.275,5.334,5.131,3.166,'pearl',b=.103)
        group_work(F,1 if q<0 else 6,(q*30.812,-1.428,5.323),2.64,-q*.214)
        # Back wall pierced by two lower-level links to the adjoining Presidium.
        end=37.994;start=27.998;xc=(start+end)*.5
        g.slab(q*45.726,-1.582,8.1,24.671,15.532,3.616,'pearl')
        g.slab(q*53.451,-1.171,8.213,24.867,.614,3.366,'cream')
        g.slab(q*53.179,.082,8.135,24.921,.954,1.217,'rose')
        g.slab(q*53.133,.821,8.623,24.646,1.031,.667,'rose')
        w=wall(end-start,24.201,[(q*(xc-34.60),3.722,5.25)],'pearl','oldred',.437,2)
        g.extend(w,(q*xc,-3.175,0),pi)
        for i in range(4):
            x=q*(34.91+i*3.874)
            g.slab(x,-.032 if i else -2.81,8.33 if i else 5.52,23.829,1.104,.614,'rose',b=.099)
        g.slab(q*32.984,-1.461,-.462,.004,10.002,3.816,'ivfloor')
        for k in range(3):g.slab(q*(34.134+k*1.536),-.272,0,1.554+k*.654,1.613,1.111,'pearl')
    for z,w,t,m in [(19.51,43.606,1.277,'honey'),(20.62,49.691,.528,'gold'),(21.111,51.921,.556,'rose'),
                    (21.529,53.331,1.872,'pearl'),(23.329,55.971,.271,'gold'),(23.578,59.81,1.271,'pearl')]:
        g.box(0,-2.189,z+t/2,w,4.829,t,m,b=.168)
    # A receding rectangular border around the proscenium.
    for i in range(12):
        g.box((i-5.5)*3.439,.211,22.437,3.312,.133,1.433,'honey',b=.043)
        for t in (-1,1):g.box((i-5.5)*3.439,.264,22.437+t*.586,3.112,.114,.076,'bronze')
    F.send(g,'Кулисы и портал','Сценическая коробка')
    F.use('Сукно • глубокая складка',cloth,'Занавес',(0,-4.12,0))
    borrowed(F,'Венок, земной шар и звезда','Венок на сцене',(0,-3.184,10.944),1.281,pi,'Рельефы','gold','honey')
    for x in [-24.,-14.,-6.,6.,14.,24.]:
        F.area((x,5.717,17.42),(.807*x,-4.134,9.629),1824,5.466,2.332,PEACH,'Рампа • верх')
        F.area((x*.779,-.902,1.492),(.8*x,-4.114,8.778),398,5.431,.442,WARM,'Рампа • ступени')
    for side in (-1,1):F.area((side*29.154,4.231,12.298),(side*30.812,-1.497,7.428),1100,4.471,2.991,DAY,'Скульптурная группа')
    F.view(31,'Гранатовый занавес',(-20.111,8.816,3.996),(1.126,-3.182,9.601),24.436,.095)
    F.view(32,'С эстрады',(.398,-.943,2.733),(-3.746,38.726,8.149),16.226,.149)
def skylight():
    F=hall('D3');g=Geo()
    g.slab(0,.043,24.482,27.841,107.31,.337,'pearl')
    for s in (-1,1):
        g.slab(s*40.57,-1.436,24.094,25.332,25.697,3.397,'pearl')
        g.slab(s*33.710,-1.439,23.993,25.32,11.381,3.467,'rose')
    semic(g,.14,29.147,27.424,27.849,'day',134)
    semic(g,27.961,37.539,25.161,27.834,'wall')
    semic(g,37.531,53.882,24.504,25.526,'pearl')
    semic(g,42.019,52.111,24.232,24.675,'cream')
    for r,z,m,w in [(4.728,27.27,'bronze',.136),(14.267,27.297,'bronze',.129),(23.189,27.247,'brass',.194),
       (27.132,27.107,'gold',.346),(27.659,26.822,'pearl',.483),(27.971,26.483,'brass',.474),
       (28.418,25.054,'rose',1.163),(29.183,24.87,'gold',.458),(33.262,25.107,'brass',.142),
       (36.953,24.851,'bronze',.828),(37.714,24.283,'pearl',1.016),(37.087,24.126,'gold',.341),
       (41.775,24.012,'gold',.542),(42.553,23.873,'rose',.749),(51.32,23.986,'bronze',.264),
       (52.268,23.791,'pearl',1.14)]:rimlight(g,r,z,w,m)
    for i in range(33):
        a=TA+i*pi/32
        g.rbox(a,13.612,27.338,27.483,.124,27.061,'bronze')
    for i in range(64):
        a=TA+(i+.5)*pi/64
        g.rbox(a,33.684,24.797,25.288,.481,8.197,'pearl',b=.107)
        g.rbox(a,33.632,24.779,24.879,.153,8.207,'gold')
        g.rbox(a,46.291,23.954,24.671,.665,9.677,'rose',b=.153)
        g.rbox(a,46.284,23.931,24.023,.192,9.508,'gold')
        if i%4==0:g.rbox(a,46.423,24.028,24.253,.462,7.632,'lit')
    F.send(g,'Полукруглый фонарь','Остекление')
    for j in range(9):
        a=TA+(j+.5)*pi/9
        F.area(radial(a,18.192,27.163),radial(a,21.587,1.231),5461,6.48,12.465,DAY,'Северный свет')
        F.area(radial(a,36.247,21.337),radial(a,48.731,11.587),2191,11.772,4.329,PEACH,'Свет на балконе')
        F.area(radial(a,36.111,19.817),radial(a,37.488,24.339),973,9.481,4.73,PEACH,'Засветка кессонов')
    F.area((0,4.816,26.711),(0,11.61,1.569),4911,12.112,8.225,NEUTRAL,'Площадка')
    F.view(33,'Окно в своде',(-12.898,12.992,2.211),(8.427,14.822,25.882),17.437,.033)

def ambulatory():
    F=hall('D4');g=Geo()
    # Lower pillars flank each second fan aisle. Clear transfer ledges at +5.04 and +12.78.
    for j in range(48):
        a=TA+(j+.5)*pi/48
        F.use('Опора балкона',lambda:drum(3.331,.457,'pearl','teal','gold',8),'Колоннада',radial(a,40.737,5.034),a)
    for j in range(1,12):
        a=TA+j*pi/12;P=F.polar(a,41.425,5.041)
        # The stairs rise towards the room from the annular distribution floor.
        F.polar(a,52.430,0).use('Лестница к нижним местам',lambda:stair(35,3.276,0,.144,.3145,'pearl'),
                              'Доступ к партеру')
        P.area((0,-3.173,2.721),(0,-3.434,-3.733),268,3.118,2.527,PEACH,'Над ступенями')
    semic(g,38.741,74.932,-.43,.004,'ivfloor')
    semic(g,38.863,39.126,0.,4.611,'rose')
    semic(g,39.048,39.216,.0,1.341,'teal')
    rimlight(g,39.127,1.334,.291,'brass')
    for j in range(12):
        a=TA+(j+.5)*pi/12
        F.polar(a,39.291,2.872).use('Бра • бронза',sconce,'Бра',(0,0,0))
        F.area(radial(a,43.414,4.422),radial(a,39.22,1.847),205,3.215,2.133,PEACH,'Под балконом')
    semic(g,53.193,57.954,8.327,9.0,'pearl')
    semic(g,57.904,65.033,8.327,9.,'coolfloor')
    for j in range(14):
        a=TA+(j+.5)*pi/14;da=pi/28
        g.sector(0,0,52.936,53.412,a-da+.034,a+da-.034,12.773,19.383,'cream',7)
        if j==0:g.sector(0,0,52.936,53.412,TA,TA+.036,12.724,19.38,'cream',3)
        if j==13:g.sector(0,0,52.936,53.412,TA+pi-.036,TA+pi,12.724,19.38,'cream',3)
        if j:
            t=a-da;Q=F.polar(t,53.079,12.773)
            g.sector(0,0,52.935,53.472,t-.037,t+.037,16.836,19.419,'cream',3)
            m=Geo();gate(m,0,-.202,3.644,4.062,trim='bronze')
            Q.send(m,'Проём балкона %02d'%j,'Доступ к балкону',a=pi)
            F.polar(t,58.032,9.).use('Лестница к балкону',lambda:stair(21,3.49,0,.18,.229,'ivfloor'),'Доступ к балкону')
            F.polar(t,54.552,17.724).area((0,-.127,0),(0,.226,-6.421),513,2.35,2.314,NEUTRAL,'Над порталом')
            Q.use('Указатель балкона %02d'%j,lambda:plaque('%02d'%j,.241),'Указатели',(0,.233,4.776),pi)
        for i in (-1,0,1):
            t=a+.067*i
            q=F.polar(t,52.888,21.068)
            # A three-dimensional frieze instead of assigning invented archival artwork.
            borrowed(q,'Фигуративная плита %02d %02d'%(1+((j*3+i+1)%10),1+((j*3+i+1)%10)),
                 'Рельеф на фризе %02d'%(1+((j*3+i+1)%10)),(0,.394,0),.526,pi,'Пластика','pearl','honey')
    for r0,r1,z,h,m in [(52.74,53.54,19.331,.371,'pearl'),(52.422,53.62,19.687,.153,'gold'),
        (52.626,53.768,19.833,.312,'rose'),(52.971,53.644,20.099,2.397,'teal'),
        (52.678,53.599,22.477,.461,'pearl'),(52.481,53.651,22.93,.202,'gold'),
        (52.33,53.733,23.11,1.478,'ivfloor'),(51.876,53.733,23.561,.435,'rose'),
        (60.56,60.812,8.975,.032,'teal'),(63.841,64.132,8.973,.033,'oldred'),
        (62.712,62.932,-.051,.061,'teal'),(70.312,70.523,-.057,.069,'gold'),
        (74.664,75.129,18.383,.512,'cream'),(53.35,74.93,18.57,.523,'pearl')]:
        semic(g,r0,r1,z,z+h,m)
    semic(g,53.277,53.637,18.061,24.496,'pearl')
    for k in range(15):
        a=TA+k*pi/14
        g.rbox(a,56.477,9.073,18.773 if k not in (0,14) else 18.011,4.128,.244,'cream',dx=3.917)
    # Freestanding side stairs at r 65–74, tangentially between the columns.
    holes=[TA+t*pi/30 for t in (4,11,19,26)]
    for a in holes:
        # The rise runs along the inner tangent. Full +9 floor has four openings here.
        Q=F.polar(a,69.048)
        for dx in [-1.368,1.368]:
            Q.use('Веерная лестница • 60',lambda:stair(60,2.462,0,.15,.289,'rose'),'Веерные лестницы',
                (-8.67,dx,0),-pi/2)
        cap=Geo()
        cap.slab(9.677,0,8.576,9.,2.052,6.055,'ivfloor')
        cap.slab(-9.721,0,8.577,9.,2.098,6.056,'ivfloor')
        cap.slab(0,3.394,8.575,9.,19.764,1.596,'ivfloor')
        cap.slab(0,-3.114,8.575,9.,19.764,1.037,'ivfloor')
        Q.send(cap,'Промежуточная площадка','Лестницы')
        P=Q.shift(x=-8.86,y=-.174,z=9.)
        rb=Geo();rail(rb,(0,-2.937,0),(0,3.133,0),1.056)
        for s in(-1,1):rail(rb,(0,s*3.124,0),(17.311,s*3.124,0),1.056)
        P.send(rb,'Ограждение лестницы','Лестницы')
    old=TA
    for a in holes+[TA+pi+.132]:
        stop=min(TA+pi,a-.131)
        g.sector(0,0,64.991,73.001,old,stop,8.362,9.,'ivfloor',max(10,round((stop-old)*36)))
        old=a+.131
    semic(g,72.998,74.935,8.353,9.,'ivfloor')
    for i in range(30):
        a=TA+(i+.5)*pi/30;P=F.polar(a,0.)
        deg=pi/60
        entry=i in (2,7,14,15,22,27)
        if not entry:g.sector(0,0,74.518,74.937,a-deg-.001,a+deg+.001,0.,8.678,'jade',4)
        else:
            g.sector(0,0,74.52,74.92,a-deg-.001,a+deg+.001,5.573,8.678,'jade',4)
            for sign in (-1,1):
                g.sector(0,0,74.52,74.92,a+sign*.03,a+sign*deg,0.,5.577,'jade',2)
        g.sector(0,0,74.5,74.928,a-deg-.001,a+deg+.001,8.572,9.923,'pearl',4)
        P.use('Светлое окно галереи',lambda:windows(7.882,8.743,1,'pearl',.298,'day','bronze',.664,.484),
            'Окна',(0,-74.739,9.842),pi)
        P.use('Круглый ордер высокого фойе',lambda:drum(18.723,.642,'white','teal','brass'),
            'Колоннада',(-3.274,-62.498,0))
        if not entry and all(abs(a-u)>.168 for u in holes):
            P.use('Диван • малахит',sofa,'Диваны',(0,-73.92,0.),pi)
            for t in (-1,1):P.use('Бра • бронза',sconce,'Бра',(t*2.187,-74.31,3.718),pi,1.389)
        g.rbox(a,61.277,8.172,8.384,3.179,4.642,'op')
        g.rbox(a,63.149,18.315,18.591,4.112,9.433,'op')
        P.area((0,-60.947,8.117),(0,-61.014,.935),615,4.411,5.194,PEACH,'Распределение')
        P.area((0,-71.744,15.825),(0,-63.538,9.924),1051,5.441,5.294,DAY,'Свет с площади')
        if i%2==0:P.area((0,-36.369,6.61),(0,-43.313,6.556),311,5.199,1.318,PEACH,'Прогулочная линия')
    # Exterior threshold and colonnade.
    semic(g,74.857,89.492,-.664,.006,'river')
    semic(g,74.893,89.487,19.164,19.743,'river')
    F.send(g,'Обход и портик','Геометрия уровня')
    F.view(34,'Полукруглый обход',(10.169,61.279,10.66),(-13.42,61.992,12.827),23.37,.084)
    F.view(35,'Под балконом',(-7.557,42.226,1.654),(5.778,47.874,3.311),18.152,-.034)
    F.view(36,'Лестница в галерею',(7.883,66.562,1.555),(-8.551,65.739,3.748),22.376,.082)
def build():
    report('D · МАЛЫЙ ЗАЛ')
    audience();stage();skylight();ambulatory()

