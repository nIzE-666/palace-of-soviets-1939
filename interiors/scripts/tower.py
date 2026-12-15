# -*- coding:utf-8 -*-
"""A high-rise programme study, not an invented schedule of office floors.
Pekarev lists the functions; the chosen adjacency, height and ceiling are
a model maker's test within (not an identification of) the first drum.
"""
from joinery import *
from signs import inscription,plaque
from vertical import paired,guarded_floor,cab
from chambers import deskset,meeting_table
from support import cafe_set
from approach import coat
from tesserae import tablet
from forum import lectern
AZ=11*pi/16
STEP=pi/8
TH=STEP/2
X0=-1.5
LEVEL=108.
HT=6.346
R_OUT=60.175
R_IN=29.887
R_HALL=20.529
TITLES=['ВЕСТИБЮЛЬ','ГАРДЕРОБ','ОТДЕЛ','ЗАМЕСТИТЕЛЬ','КАБИНЕТ','ЗАМЕСТИТЕЛЬ','СЕКРЕТАРИАТ','КАФЕТЕРИЙ',
        'СОБРАНИЯ','СТОЛОВАЯ','ОТДЕЛ','КНИГОХРАНЕНИЕ','ЧИТАЛЬНЫЙ ЗАЛ','АРХИВ','ПРИЁМНАЯ','ВЕСТИБЮЛЬ']
def link_tower():
    F=Frame('J1').polar(AZ,0.)
    B=F.shift(.931,-78.035,18.,pi)
    paired(B,17,.15,.29,True,'Первый подъём')
    C=F.shift(X0,-53.82,69.)
    paired(C,13,.15,.29,True,'Второй подъём')
    g=Geo()
    g.slab(.151,-77.231,17.67,18.,13.051,9.777,'coolfloor')
    g.slab(0,-72.303,17.881,18.008,6.621,1.023,'teal')
    for x in (-8.122,6.828):
        lo=-6.428 if x<0 else x
        g.slab(lo,-77.233,18.,69.042,.268,10.019,'cream')
        g.slab(lo,-77.233,18.,19.071,.394,9.834,'teal')
        g.slab(lo,-77.233,19.054,19.128,.411,9.872,'brass')
        g.slab(x,-80.224,69.,70.071,.391,15.517,'teal')
        g.slab(x,-80.224,70.053,70.122,.411,15.489,'brass')
        g.slab(x,-68.603,69.,73.837,.294,39.055,'pearl')
        g.slab(x,-60.827,69.,70.13,.381,23.104,'teal')
        g.slab(x,-60.827,70.1,70.17,.415,23.104,'brass')
    g.slab(.161,-82.217,18.,69.025,13.507,.191,'jade')
    g.extend(wall(14.962,4.761,[(-5.491,3.544,3.489)],'jade','teal',.311,1),(-.655,-87.973,69.),pi)
    g.slab(-.655,-72.215,30.44,69.066,14.968,.332,'cream')
    g.slab(-.655,-49.123,69.,73.758,14.949,.293,'cream')
    g.slab(-.655,-80.076,73.572,73.839,14.966,15.793,'wall')
    # The roof of the transfer gallery has a real shaft opening.
    for lo,hi in [(-7.993,-4.45),(5.64,6.69)]:
        g.slab((lo+hi)/2,-60.658,73.575,73.787,hi-lo,23.275,'wall')
    g.slab(.595,-65.138,73.575,73.862,10.137,14.572,'wall')
    g.slab(.595,-49.56,73.575,73.862,10.143,.821,'wall')
    guarded_floor(g,-7.998,6.695,-87.826,-49.246,.931,-78.035,69.,.29,'coolfloor',2.971,-1.)
    g.slab(-.666,-85.961,68.97,69.007,14.498,.137,'teal')
    g.slab(-6.171,-68.759,68.993,69.006,.158,37.97,'brass')
    for x in (-6.138,4.686):
        for z in (18.,69.):
            for m in range(2 if z==18 else 9):
                y=(-79.632 if z==18 else -85.869)+4.157*m
                if z==18 and x<0:continue
                if x>0 and -58<y<-49:continue
                anchor=4.285+z
                strip(g,x,y,anchor,1.526,3.059,'op')
                F.area((x,y,anchor-.43),(x,y,z+1.069),228,2.976,1.553,DAY,'Лестничный холл')
        for z in (69,):
            F.use('Свет на стене • лестница',sconce,'Свет',(x if x<0 else 1.963,-87.692,z+2.588),pi)
    for z in (18.,69.):
        F.area((-.109,-72.999,z+3.797),(-2.66,-74.113,z+1.03),331,4.336,2.131,PEACH,'Лифтовые порталы')
    F.area((-.364,-60.815,72.68),(-.6,-56.78,70.28),329,4.98,1.673,PEACH,'Лифтовые порталы')
    for x in (-6.155,1.537):
        F.use('Растение • переходы',lambda:planter(1),'Зимняя зелень',(x,-86.774,69.),0.,1.236)
    F.send(g,'Два обхода купола','Переход')
    F.send(plaque('ПЕРЕСАДКА',.204),'Смена направления','Навигация',(.971,-73.787,72.62),pi)
    F.view(75,'Смена подъёма',(-5.637,-69.07,70.671),(1.338,-58.06,70.832),24.366,.043)
    F.view(76,'Двери лифта',(-1.623,-70.422,19.351),(-4.133,-74.219,19.838),23.601,.038)
def floorplate():
    g=Geo()
    edge=5.163
    al=math.asin(edge/R_OUT);y=-sqrt(R_OUT**2-edge**2)
    profile=[polar(mix(al,TAU-al,j/288),R_OUT) for j in range(289)]+[(-edge,-49.42),(edge,-49.42)]
    g.prism(profile,-.335,0,'pearl')
    g.prism([polar(mix(-al,al,j/12),R_OUT) for j in range(13)],-.333,0.,'pearl')
    guarded_floor(g,-edge,edge,y,-49.42,X0,-53.82,0.,.29,'pearl',2.984)
    for r,m,w in [(29.557,'river',.274),(29.662,'brass',.061),(21.481,'teal',.562),(21.591,'brass',.07),
        (25.529,'jade',1.949),(25.62,'brass',.068),(23.543,'brass',.068)]:
        g.ring(0,0,.001,.011,r,w,m,288)
    g.cyl(0,0,HT,HT+.324,R_OUT,'cream',224)
    return g
def top(F):
    F.send(floorplate(),'Единый опытный уровень','Основа')
    for q in (-1.,1.):
        T=F.polar(q*TH*.5,58.631)
        T.area((0,0,3.412),(0,8.147,1.53),716,6.344,3.938,DAY,'Верхние окна')
    F.view(77,'За последним маршем',(-6.432,-50.084,1.819),(2.951,-56.529,2.329),21.5,.073)
def business_lamp():
    g=Geo()
    for h,t,r,k in [(.072,.092,1.072,'brass'),(.159,.061,1.196,'bronze'),(.202,.092,1.226,'gold'),
        (.289,.527,1.032,'op'),(.806,.087,1.054,'brass'),(.884,.228,.722,'tube'),(1.095,.092,.681,'brass')]:
        g.cyl(0,0,-h-t,-h,r,k,40)
    for i in range(24):
        a=i*TAU/24
        g.rbox(a,1.029,-.842,-.256,.061,.078,'brass')
        g.rbox(a,.722,-1.136,-.872,.037,.059,'brass')
    g.cyl(0,0,-1.316,-1.176,.169,'brass',20)
    return g
def curtain(k):
    g=Geo()
    for i in range(11):
        x=(i-5)*.127
        pts=[]
        for z,f in ((.163,1.126),(.671,1.072),(1.493,.774),(1.988,.564),(2.814,.762),(4.277,.936),(5.778,.972)):
            pts.append((x*f,.145*sin(i*1.136)+.09*sin(z*1.070),z))
        g.pipe(pts,[.132,.13,.098,.079,.106,.127,.133],k,10)
    g.box(0.,.06,2.069,.816,.41,.117,'brass',b=.05)
    return g
def shelves(j):
    g=Geo();rnd=random.Random(193911+j)
    for x in (-1.458,0,1.458):
        g.slab(x,.0,0,3.114,.106,.694,'walnut',b=.014)
        g.slab(x,-.373,.139,2.947,.077,.097,'oak')
    g.slab(0,.292,.037,3.086,2.943,.091,'walnut')
    for t in range(8):
        z=.191+t*.394
        g.slab(0,0,z-.061,z,3.001,.69,'oak')
        g.slab(0,-.357,z-.051,z-.025,2.969,.018,'brass')
        if t==7:break
        for s in (-1.,1.):
            x=.074
            while x<1.317:
                w=.05+rnd.random()*.062;h=.202+.129*rnd.random()
                a=(x+w*.5)*s;x+=w+.006
                d=.163+.115*rnd.random()
                k=rnd.choice(('ink','wine','pine','navy','woodline','ochre','red','velvet','dark','teal'))
                near=-.266-.038*rnd.random()
                g.slab(a,near+d*.5,z,z+h,w,d,k,b=.008)
                for u in (.21,.795):g.slab(a,near-.002,z+h*u,z+h*u+.007,w*.778,.009,'gold')
                if rnd.random()>.3:g.slab(a,near-.003,z+.48*h,z+.664*h,w*.707,.011,'edge')
    g.slab(0.,.0,0,.142,3.066,.714,'oak',b=.023)
    g.slab(0.,0.,3.046,3.192,3.153,.831,'walnut',b=.029)
    g.slab(0.,0.,3.074,3.103,3.172,.853,'brass')
    return g
def book(F,p,a=0,j=0):
    F.use('Фолианты • %d'%(j%5),lambda:shelves(j%5),'Книги',p,a)
def carpet(g,w,d,col='oldred',line='honey'):
    g.slab(0,0,.009,.023,w,d,col,b=.073)
    for j in (.15,.232,.287,.524):
        for s in (-1.,1.):
            g.slab(s*(w*.5-j),0,.022,.026,.034,d-2*j,line)
            g.slab(0,s*(d*.5-j),.022,.026,w-2*j,.034,line)
    for s in (-1.,1.):
        for q in (-1.,1.):rosette(g,s*(w*.5-.738),q*(d*.5-.738),.029,.312,8,'edge','gold',.003)
def inner(F):
    g=Geo()
    g.cyl(0.,0.,.001,.016,20.539,'ash',192)
    g.cyl(0.,0.,.016,.023,14.647,'pine',168)
    for r,w,k in [(20.21,.275,'oak'),(19.752,.071,'brass'),(14.463,.077,'gold'),(13.997,.042,'edge'),
        (8.046,.123,'gold'),(7.71,.071,'edge'),(4.893,.106,'bronze')]:
        g.ring(0,0,.021,.029,r,w,k,192)
    for k in range(32):
        a=TAU*k/32;gap=k%8==0;d=pi/32
        P=F.polar(a,0.)
        for r,t,m,z0,z1 in [(R_HALL,.173,'wall',0.,HT),(R_HALL-.184,.099,'oak',.016,1.409),
            (R_HALL-.221,.039,'brass',1.349,1.472),(R_HALL-.231,.127,'rose',5.574,5.951),
            (R_HALL-.17,.183,'brass',5.51,5.596)]:
            if gap:
                for u,v in [(-d,-.081),(.081,d)]:g.sector(0,0,r-t,r+t,a+u,a+v,z0,z1,m,4)
                if z1>3.687:g.sector(0,0,r-t,r+t,a-.081,a+.081,max(z0,3.687),z1,m,6)
            else:g.sector(0,0,r-t,r+t,a-d,a+d,z0,z1,m,9)
        if gap:
            P.use('Зал • проём',lambda:wall(4.161,5.755,[(0.,3.297,3.655)],'pearl','oak',.29,2),'Порталы',(0,-20.351,0),pi)
        else:
            P.use('Настенное бра • кабинет',sconce,'Бра',(0,-20.046,3.229),pi)
            P.area((0,-17.894,3.915),(0,-20.189,2.959),111,2.977,2.859,PEACH,'Тёплая стена')
        g.rbox(a+pi/32,20.147,.002,HT,.348,.624,'rose')
        for z in (.109,1.577,5.014,5.364,6.13):g.rbox(a+pi/32,20.164,z,z+.069,.469,.682,'brass')
        if k%2:
            g.rbox(a,24.877,HT-.271,HT,4.686,5.774,'brass',b=.077)
            g.rbox(a,24.877,HT-.318,HT-.212,4.5,5.49,'op',b=.077)
            F.area(radial(a,24.89,HT-.441),radial(a,24.89,1.),524,5.499,5.272,DAY,'Обход')
    g.ring(0.,0.,HT-.092,HT,19.729,.646,'tube',192)
    for r in (8.44,14.379,19.656):
        for z,t,w,k in [(HT-.237,.119,.282,'gold'),(HT-.128,.061,.36,'pearl'),(HT-.443,.236,.231,'cream')]:
            g.ring(0.,0.,z,z+t,r,w,k,160)
    # Conference ring table, four entrances, free centre with an inlaid radial floor.
    for k in range(4):
        a=k*pi/2
        for r,t,key,z0,z1 in [(11.447,1.873,'walnut',.776,.877),(11.468,1.927,'brass',.748,.78),
            (11.351,1.679,'pine',.874,.88)]:
            g.sector(0,0,r-t,r,a+.119,a+pi/2-.119,z0,z1,key,40)
        for i in range(14):
            a0=a+.17+(pi/2-.34)*i/13
            P=F.polar(a0,0.)
            P.use('Кресло совещаний',lambda:chair('desk'),'Стол',(0,-11.932,.021))
            if i%2==0:
                P.use('Настольная лампа',lamp,'Стол',(0,-10.496,.88))
                P.use('Микрофон на подставке',lambda:apparatus('mic'),'Стол',(.26,-10.568,.881))
            if i%3==0:
                for r in (9.891,11.097):
                    g.rbox(a0,r,.022,.772,.191,.224,'oak')
                    g.rbox(a0,r,.044,.111,.224,.264,'brass')
            w=Geo();writing(w,0.,0.,.881,1 if i%4==0 else 0);P.send(w,'Папка','Стол',(0,-11.005,0))
    for i in range(32):
        a=i*TAU/32
        g.prism([polar(a,.373),polar(a-.083,2.711),polar(a,4.691),polar(a+.083,2.711)],.017,.033,'gold'if i%2 else 'edge')
    g.cyl(0.,0.,.023,.036,.47,'brass',48)
    for i in range(12):
        a=TAU*i/12
        F.use('Свет • совещания',business_lamp,'Свет',radial(a,10.364,HT),a,1.127)
        F.area(radial(a,10.364,4.921),radial(a,10.274,1.019),773,3.738,3.121,PEACH,'Конференции')
        F.area(radial(a,16.427,5.983),radial(a,16.659,1.714),419,4.128,3.182,NEUTRAL,'Края')
    F.use('Хрусталь • заседания',crystal,'Свет',(0.,0.,HT),0,1.848)
    F.area((0,0,5.126),(0,0,0.),1889,6.663,6.663,WARM,'Заливка')
    F.send(g,'Круг заседаний','Заседания')
    F.view(78,'Конференц-зал',(-6.431,14.746,2.199),(2.761,-7.881,1.671),22.811,.04)
    F.view(79,'Папки и микрофоны',(-3.438,-11.516,1.543),(-1.184,-10.89,1.081),43.163,.014,4.73)
def outer_shell(S,j):
    # Local (0,0) remains at the centre of the tower. -Y towards windows;
    # each segment has a direct door from the circular gallery, except the open lobby.
    g=Geo()
    if j!=0:
        for lo,hi in [(-TH,-.056),(.056,TH)]:
            g.sector(0,0,R_IN-.167,R_IN+.167,lo,hi,0,HT,'cream',9)
            g.sector(0,0,R_IN-.201,R_IN+.199,lo,hi,0.,1.371,'walnut',9)
            g.sector(0,0,R_IN-.215,R_IN+.212,lo,hi,1.33,1.459,'brass',9)
        g.sector(0,0,R_IN-.167,R_IN+.167,-.056,.056,3.879,HT,'cream',5)
        for q in (-1,1):
            g.slab(q*1.761,-R_IN,0,3.966,.311,.663,'oak',b=.073)
            g.slab(q*1.719,-R_IN+.316,.123,3.777,.079,.191,'brass')
        g.slab(0,-R_IN,3.813,4.128,3.872,.743,'oak',b=.034)
        g.extend(plaque(TITLES[j],.241,'oak','edge'),(0,-R_IN+.298,4.689),pi)
        g.sector(0,0,R_IN+.165,60.135,-TH,TH,.001,.014,'ash'if j not in (1,7,9)else 'coolfloor',20)
        for r in (30.422,57.937):g.sector(0,0,r-.109,r,-TH,TH,.011,.018,'brass',20)
    else:
        for s in (-1,1):
            g.slab(s*5.643,-29.761,0,HT,.711,.951,'rose',b=.155)
            g.slab(s*5.643,-29.761,0,.41,.833,1.066,'bronze',b=.158)
    mid=(R_IN+R_OUT)*.5
    g.rbox(TH,mid,.0,HT,.272,R_OUT-R_IN+.258,'pearl')
    for z,t,m,w in [(0.,1.714,'oak',.413),(1.592,.084,'brass',.449),(1.714,.042,'walnut',.486),
            (HT-.594,.184,'cream',.442),(HT-.622,.061,'brass',.483),(HT-.231,.234,'honey',.621)]:
        g.rbox(TH,mid,z,z+t,w,R_OUT-R_IN,m)
    for i in range(19):
        g.rbox(TH,30.76+i*1.581,.134,1.456,.436,1.437,'walnut')
        g.rbox(TH,30.76+i*1.581,.197,1.39,.448,1.326,'oak')
    for q in (-1,1):
        a=q*TH*.5;winR=59.478 if not j else 59.263
        T=S.polar(a,winR); span=2*winR*tan(TH/2)
        T.use('Окно в барабане' if j else 'Окно • пересадка',lambda:windows(span+.092,HT,3,'pearl',.403 if j else .245,'day','bronze',.911,.697),'Окна',a=pi)
        T.area((0,.606,3.416),(0,9.533,1.237),1837 if j else 1168,9.691,3.995,SKY,'Боковой свет')
        if j:
            tone='wine'if j in (2,4,6,8,10)else 'pine'
            for s in (-1.,1.):
                T.use('Драпировка • '+tone,lambda:curtain(tone),'Ткани',(s*4.909,.737,.031))
            g.rod(radial(a,58.55,5.694,-5.633),radial(a,58.55,5.694,5.633),.047,'brass',10)
        for i in range(3):
            P=S.polar(q*TH,34.209+i*9.016)
            P.use('Бра в барабане',sconce,'Свет',(-q*.38,0.,3.88),-q*pi/2)
            P.area((-q*2.749,0,3.926),(-q*.577,0,3.573),111,2.114,3.872,PEACH,'Тёплая стена')
    for t,r in enumerate((33.939,41.46,49.151,56.042)):
        for q in (-1.,1.):
            x=q*(t*.635+2.892)
            if j==0 and t>=2:continue
            g.slab(x,-r,HT-.136,HT,4.444+t*.824,5.133,'oak',b=.071)
            g.slab(x,-r,HT-.156,HT-.128,4.297+t*.817,4.97,'gold',b=.071)
            g.slab(x,-r,HT-.183,HT-.152,4.167+t*.807,4.788,'pearl',b=.071)
            S.use('Латунный плафон',business_lamp,'Свет',(x,-r,HT-.179),0.,.787 if j!=4 else .937)
            S.area((x,-r,HT-1.477),(x,-r,1.516),374+t*62,4.384,3.731,PEACH,'Плафон')
    S.send(g,TITLES[j].capitalize(),'Отделка')
def margin(S,q,r,dx=1.156):
    return S.polar(q*TH,r,0.,-q*dx).shift(a=-q*pi/2)
def executive(S,j):
    key=j==4
    g=Geo();carpet(g,10.981,8.993,'oldred'if key else 'pine')
    S.send(g,'Орнаментальный ковёр','Обстановка',(0.,-51.771,.014))
    deskset(S.shift(0.,-53.416,.038,pi),0)
    meeting_table(S.shift(0.,-41.827,.017),8 if key else 6)
    for q in (-1,1):
        for i in range(3):
            P=margin(S,q,46.813+i*3.241,.665);book(P,(0.,0.,.018),0.,j+i)
        T=margin(S,q,37.768,1.148)
        T.use('Диван • малахит',sofa,'Обстановка',(0.,0.,.015))
        T.use('Растение • кабинет',lambda:planter(1),'Зелень',(-2.637,0.,.015),0.,1.16)
        P=margin(S,q,56.167,1.943)
        P.use('Растение • кабинет',lambda:planter(1),'Зелень',(0.,0.,.015),0.,1.538)
        W=margin(S,q,38.212,.414)
        tablet(W,(0.,0.,3.548),4.481,2.746,1 if q==1 else 2,j%5,0,'Картины')
    if key:
        S.view(80,'Рабочий кабинет',(6.673,-46.679,1.791),(-1.479,-53.181,1.991),25.691,.033)
        S.view(81,'Дисковый аппарат',(-1.719,-54.362,1.573),(-.967,-53.636,1.022),42.982,.033,3.74)
    elif j==3:S.view(82,'Совещание в кабинете',(-4.757,-36.968,1.55),(.896,-46.342,1.643),28.627,.055)
def work(S,j):
    for q in (-1,1):
        for i in range(4):
            r=35.976+i*6.027
            deskset(S.shift(q*(3.475+.616*i),-r,.014,-q*pi/2),1,'Рабочие места')
            book(margin(S,q,r,.679),(0,0,.014),0,j+i)
        margin(S,q,57.247,1.75).use('Растение • кабинет',lambda:planter(1),'Зелень',(0,0,.018),0,1.226)
    if j==6:S.view(83,'Аппарат секретариата',(-2.794,-31.686,1.634),(.898,-45.339,1.527),24.654,.051)
def library(S,j):
    for q in (-1,1):
        for i in range(8):
            r=32.39+i*3.349
            book(margin(S,q,r,.677),(0.,0.,.019),0.,i+j)
    if j in (11,13):
        for q in (-1.,1.):
            for i in range(7):
                x=3.581+.534*i;r=35.18+3.33*i
                for t in (-1.,1.):book(S,(q*x,-r+t*.373,.014),pi if t>0 else 0.,j+i+int(t))
    else:
        for t in range(3):
            meeting_table(S.shift(0.,-36.492-t*7.715,.014),7+t*2,'Читальные столы')
        for q in (-1.,1.):
            A=S.shift(6.786*q,-56.593,.014,-q*pi/2)
            A.use('Скамья читателей',lambda:sofa('wine'),'Читальный зал')
            A.use('Растение • переходы',lambda:planter(1),'Зимняя зелень',(2.138*q,.056,0),0.,1.368)
        S.view(84,'Свет читальни',(-5.577,-40.744,1.784),(2.241,-48.408,1.97),25.037,.046)
        S.view(85,'Переплёты',(-5.921,-43.729,1.571),(-8.956,-51.291,1.291),37.514,.025,6.76)
    if j==11:S.view(86,'Хранение',(.113,-33.381,1.613),(.04,-48.741,1.747),23.735,.053)
def eating(S,j):
    g=Geo()
    for q in (-1.,1.):
        for i in range(4):
            r=36.72+i*4.221
            S.use('Кафе • тройка',cafe_set,'Столики',(q*(2.467+.186*i),-r,.017),i*.774)
            if i>1:S.use('Кафе • тройка',cafe_set,'Столики',(q*(5.881+.197*i),-r,.017),i*.773+.354)
    for x in (-6.246,0.,6.246):
        g.box(x,-54.923,.534,6.21,1.54,1.041,'oak',b=.05)
        g.box(x,-54.923,1.081,6.221,1.621,.113,'pearl',b=.05)
        for i in range(5):
            t=x+(i-2)*.993
            g.box(t,-54.863,1.177,.579,.447,.102,'china',b=.066)
            for m in range(8):g.ball((t+(m%4-1.5)*.103,-54.882+.09*(m//4),1.243),.054,'ochre' if m%2 else 'oldred',8,4)
        for s in (-1.,1.):
            g.cyl(x+s*2.989,-54.176,1.139,2.04,.041,'brass',9)
        g.box(x,-54.775,2.043,6.227,1.426,.093,'brass')
        g.box(x,-54.775,2.003,6.077,1.338,.048,'op')
    S.send(g,'Раздача','Питание')
    if j==7:S.view(87,'Столовые наверху',(7.089,-43.197,1.616),(-2.033,-51.172,1.478),24.093,.051)
def staff(S):
    g=Geo()
    g.slab(0.,-55.437,.012,.724,16.29,6.11,'walnut',b=.171)
    g.slab(0.,-55.437,.72,.769,16.409,6.234,'ash',b=.17)
    g.slab(0.,-52.391,.631,.754,16.314,.093,'brass')
    g.extend(stair(5,2.599,0,.151,.319,'oak'),(0.,-50.771,.014),pi)
    g.extend(lectern(),(0.,-53.747,.763),pi)
    S.send(g,'Кафедра','Подиум')
    rows=[]
    for i in range(12):
        y=-34.176-i*1.389;n=6+i//3
        for q in (-1.,1.):
            for k in range(n):rows.append((q*(1.188+k*.694),y,.014,pi))
    S.field('Собрания • служащие',lambda:chair('guest'),'Места',rows)
    S.view(88,'Собрание сотрудников',(-.757,-31.308,1.823),(.096,-48.482,2.392),22.76,.059)
def coats(S):
    g=Geo()
    for s in (-1.,1.):
        for i in range(5):
            r=36.33+i*4.296;dx=2.577+.402*i
            for t in (-1.,1.):
                x=s*dx*(1 if t<0 else 1.674)
                S.use('Гардеробный пролёт',hanger,'Гардероб',(x,-r,.014))
        g.box(s*3.699,-33.234,.572,4.828,.76,1.147,'oak',b=.043)
        g.slab(s*3.699,-33.234,1.121,1.206,4.885,.812,'pearl',b=.049)
    S.send(g,'Стойка выдачи','Гардероб')
def hanger():
    g=Geo()
    for i in range(10):g.extend(coat(i),(0.,(i-4.5)*.285,0))
    for s in (-1.,1.):g.cyl(0.,1.553*s,0.,2.153,.042,'bronze',9)
    g.box(0.,0.,2.209,.94,3.374,.169,'oak')
    g.rod((0,-1.574,1.928),(0,1.574,1.928),.031,'brass',8)
    return g
def reception(S):
    for q in (-1.,1.):
        for i in range(4):
            r=34.176+i*6.193
            P=margin(S,q,r,1.317)
            P.use('Диван • малахит',sofa,'Приёмная',(0.,0.,.014))
            P.use('Растение • кабинет',lambda:planter(1),'Зелень',(2.181,0.,.014))
        deskset(S.shift(q*3.893,-55.011,.014,pi),0,'Приёмная')
    g=Geo();carpet(g,8.111,17.481,'wine')
    S.send(g,'Дорожка','Приёмная',(0.,-42.502,.015))
def build():
    report('J · ПРОГРАММА ВЫСОТНОЙ ЧАСТИ • один ненумерованный срез')
    link_tower()
    F=Frame('J1').polar(AZ,0.,LEVEL)
    top(F);inner(F.shift(k='J2'))
    for j in range(16):
        S=F.shift(a=j*STEP,k='J2'if j in (2,3,4,5,6,10,14)else 'J3')
        outer_shell(S,j)
        if j==1:coats(S)
        if j in (3,4,5):executive(S,j)
        if j in (2,6,10,14):work(S,j)
        if j in (11,12,13):library(S,j)
        if j in (7,9):eating(S,j)
        if j==8:staff(S)
        if j==15:reception(S)
    F.view(89,'Галерея первого цилиндра',radial(.391,24.368,1.623),radial(-.267,24.998,1.858),23.401,.067)

