# -*- coding:utf-8 -*-
"""Three routes, controlled transfer between +0, +9 and +18.
Only +9 has a fully exposed outside colonnade; grade access at +0 is shown as a
covered continuation, without implying the exact entrance of a pedestrian tunnel.
"""
from joinery import *
from signs import inscription,plaque
from parade import AXES
RIN=72.36
LANE=17.8
def sizes(j):
    k,a,r,w,d,h,n=AXES[j]
    rout=r+.5*d;rc=(rout+RIN)*.5
    return a,w,rout,rc,rout-RIN,n
def coat(j):
    g=Geo();shade=['pine','velvet','dark','wine','oak','navy'][j%6]
    k=1.-.05*(j%4);h0=1.748-1.125*k
    for s in (-1,1):
        g.rod((s*.252,0,1.597),(0,0,1.769),.012,'ash',6)
        g.rod((0.,0.,1.764),(0.,0.,1.859),.008,'brass',7)
        g.rod((.206*s,0,1.587),(.26*s,-.002,1.123-.09*k),.062,shade,8,.047)
    g.pipe([(0,0,1.831),(0,0,1.895),(0,.018,1.939),(0,.046,1.941),(0,.066,1.909)],.006,'bronze',6)
    rr=[]
    for h,w,d in [(h0,.426,.189),(h0+.087,.421,.183),(1.28,.357,.15),(1.57,.446,.161),(1.668,.212,.139)]:
        rr.append([(x,y,h+.023*x)for x,y in octagon(w,d,.051)])
    g.loft(rr,shade,True)
    g.xz([(-.108,1.66),(.0,1.39),(.11,1.66),(.051,1.689),(-.058,1.688)],-.103,-.053,'dark')
    for t in range(4):g.ball((.013,-.091,1.351-.084*t),.012,'bronze',7,4)
    return g
def cloak(F,j,w):
    bl=(w*.5-10.91)
    n=max(3,round(bl/2.51))
    g=Geo();g.box(0,-2.244,.396,bl,.587,.792,'teal',b=.111)
    g.box(0,-2.248,.831,bl+.097,.731,.117,'ivfloor',b=.126,edge=.026)
    g.box(0,-2.232,.751,bl+.023,.68,.058,'brass',b=.096)
    for side in (-1,1):
        g.slab(side*bl*.5,0,0,1.264,.226,4.859,'teal',b=.041)
        g.slab(side*bl*.5,0,1.263,1.328,.246,4.906,'brass',b=.039)
    sets=[[]for _ in range(6)]
    for jrow in range(3):
        y=-.783+jrow*.938
        g.rod((-bl*.5,y,1.895),(bl*.5,y,1.895),.037,'chrome',9)
        g.rod((-bl*.5,y,2.124),(bl*.5,y,2.124),.031,'bronze',8)
        g.box(0,y,2.219,bl+.141,.603,.137,'oak')
        g.box(0,y,2.267,bl+.151,.669,.077,'brass')
        for k in range(n+1):
            xx=mix(-bl*.5,bl*.5,k/n)
            g.cyl(xx,y,0,2.28,.057,'bronze',10)
            for p in range(6):
                if k==n or (k*11+jrow*4+p)%11 in (0,1,4):continue
                x=xx+(p+.59)*bl/(n*6)
                sets[(k+p*3+jrow)%6].append((x,y-.048,0,pi*.404))
    for i,v in enumerate(sets):F.field('Пальто • %d'%(1+i),lambda:coat(i),'Подвесные ряды',v)
    for k in range(n):
        x=bl*((k+.5)/n-.5)
        g.box(x,-2.598,.495,.612,.119,.299,'bronze',b=.034)
        inscription(g,'%03d'%(1+k+j*20),(x,-2.667,.43),.126)
        g.box(x,-2.186,.909,.243,.161,.062,'oak',b=.014)
        g.box(x,-2.164,.952,.211,.139,.023,'ppr')
        for p in range(5):
            g.slab(x-.101+p*.054,-2.291,.963,.981,.031,.033,'brass')
        if k%2==0:F.use('Настольная лампа',lamp,'Прилавок',(x-.721,-2.191,.889))
    F.send(g,'Рейка, цепь и прилавок','Гардеробная')
def grade(j):
    a,w,rout,rc,d,n=sizes(j)
    F=Frame('C1').polar(a,rc,0);h=7.
    def door(side):return [(-d*.309,5.399,4.78),(d*.308,5.186,4.813)]
    boxroom(F,w,d,h,front=[(-w*.337,4.211,4.391),(0.,6.232,5.17),(w*.337,4.21,4.391)],
            rear=[(0,6.,5.08)],left=door(-1),right=door(1),walls='river',base='night',floor='coolfloor',trim='chrome',
            profile=2,ceil=False)
    for sign in (-1,1):
        for idx in (-1,1):
            R=F.shift(sign*(w/4-1.093),idx*d*.219,0,a=pi if idx<0 else 0,k='C2')
            k=((sign+1)//2)*2+(idx+1)//2
            cloak(R,j*4+k,w)
    ceiling_grid(F,w,d,h,n,6,'op',412,NEUTRAL,name='Арматура • вестибюль')
    g=Geo()
    for q in (-1,1):
        for i in range(n):
            x=w*((i+.5)/n-.5);y=d*.386*q
            F.use('Столб вестибюля',lambda:drum(h,.461,'river','night','chrome',0),'Стойки',(x,y,0.))
            if i%3==1:F.use('Скамья • идущие',sofa,'Скамьи',(x,y-q*.962,0),pi if q<0 else 0)
        for t in (-1,1):
            for i in range(3):
                x=q*(4.34+1.422*i)
                g.cyl(x,t*d*.068,0,1.029,.069,'brass',10)
                g.cyl(x,t*d*.068,0,.108,.187,'bronze',12)
                g.ball((x,t*d*.068,1.057),.099,'gold',10,5)
                if i<2:g.pipe([(x,t*d*.068,.968),(x+q*.71,t*d*.068,.816),(x+q*1.422,t*d*.068,.968)],.022,'wine',6)
        F.use('Табличка • гардероб',lambda:plaque('ГАРДЕРОБ',.254),'Указатели',(0,q*(d*.5-.352),5.736),pi if q<0 else 0)
    for x in [-w*.337,0.,w*.337]:F.area((x,-d/2+1.11,3.),(x+3.133,-d*.09,.2),583,4.044,3.85,DAY,'Связь с улицей')
    F.send(g,'Стойки с канатом','Оборудование')
    # Continuation from the outside, sheltered by the stylobate.
    T=F.shift(0,-d*.5-5.921,0)
    boxroom(T,w,11.271,6.287,omit=(0,1),profile=1,walls='river',floor='track')
    for i in range(n):
        x=w*((i+.5)/n-.5)
        T.use('Опора • снаружи',lambda:drum(6.291,.693,'river','night','chrome',0),'Нижний подход',(x,-3.831,0))
    if not j:
        F.view(20,'Распределительный зал',(-.66,-d*.394,1.649),(3.51,d*.418,2.132),22.11,.084)
        F.shift(k='C2').view(21,'Принять пальто',(-7.65,.446,1.657),(-13.44,d*.198,1.286),34.8,.014)
        F.shift(k='C2').view(22,'Латунный номерок',(-10.634,3.623,1.411),(-10.671,d*.219-2.346,.841),38,0,4.4)
def vestibule(j):
    a,w,rout,rc,d,n=sizes(j);F=Frame('C3').polar(a,rc,9)
    sides=[(-d*.307,5.652,5.04),(d*.308,5.271,4.844)]
    fg=[(-w*.292,3.662,5.1),(0.,6.34,5.22),(w*.292,3.662,5.1)]
    boxroom(F,w,d,8.471,front=fg,rear=[(0.,6.,5.1)],left=sides,right=sides,
        profile=2,walls='pearl',base='oldred'if not j else 'teal',floor='ivfloor',ceil=False)
    g=Geo()
    ceiling_grid(F,w,d,8.471,n,5,'op',450,NEUTRAL,True,'Искусственный верхний свет')
    for q in (-1,1):
        y=q*d*.239
        for i in range(n):
            x=w*((i+.5)/n-.5)
            g.slab(x,y,0,.37,2.244,2.441,'oldred'if not j else 'teal',b=.157,edge=.038)
            g.slab(x,y,.348,.501,2.132,2.297,'gold',b=.121)
            g.slab(x,y,.481,8.107,1.835,2.014,'rose'if not j else 'jade',b=.17)
            for s in (-1,1):
                for t in (-1,1):
                    g.slab(x+s*.829,y+t*.947,.51,8.131,.151,.189,'honey'if j!=1 else 'pearl',b=.039)
                    g.slab(x+s*.704,y+t*1.001,.511,8.079,.071,.093,'gold')
                F.use('Бра • бронза',sconce,'Светники',(x,y+s*1.081,3.444),pi if s>0 else 0)
            g.slab(x,y,8.032,8.174,2.041,2.333,'gold')
            g.slab(x,y,8.163,8.48,2.269,2.524,'pearl')
        for i in range(n-1):
            x=(i-(n-2)*.5)*w/n
            if i==(n-2)//2 or i in (1,n-3):continue
            pose=['read','labor','walk','rise','bear','reverse','discuss'][(i+j)%7]
            g.slab(x,y,0,.238,2.317,1.947,'teal',b=.101)
            g.slab(x,y,.221,1.057,2.149,1.773,'rose',b=.104)
            g.slab(x,y,1.052,1.178,2.217,1.899,'brass',b=.101)
            g.slab(x,y,1.172,1.501,2.259,1.957,'pearl',b=.11)
            new_statue(F,pose,i+4*j+(1 if q>0 else 0),(x,y,1.487),2.056,(pi if q<0 else 0)+.231*sin(i))
            if not i%2:F.area((x+1.007,y-q*2.16,6.883),(x,y,3.042),229,1.901,2.933,PEACH,'Свет камня')
        g.slab(0,y,8.163,8.463,w,2.616,'cream')
        g.slab(0,y,8.094,8.191,w,2.386,'brass')
        g.slab(0,y,-.071,.007,w-.343,2.26,'oldred' if not j else 'teal')
    for x,wd,_ in fg:
        F.area((x,-d/2+.368,2.933),(x+3.733,-3.963,1.276),870,wd,3.797,DAY,'Портик')
    for q in (-1,1):
        L=F.shift(q*(w*.5-.292),0.,0,-q*pi/2)
        L.use('Скамья зелёная • подходы',sofa,'Скамьи',(0,-.681,0),0,1.14)
        L.use('Маршрут • эскалаторы',lambda:plaque('ЭСКАЛАТОРЫ',.35),'Указатели',(0,-.186,4.611))
        for t in (-1,1):
            L.use('Кашпо • вестибюль',planter,'Кашпо',(t*3.156,-.671,.005),0,1.722)
            L.use('Бра • бронза',sconce,'Светники',(t*4.51,-.144,3.773),0,1.631)
    F.send(g,'Галерея мраморных групп','Два ряда')
    if j==0:
        F.view(23,'Световой потолок',(-29.571,-4.488,1.694),(7.598,2.824,3.466),21.488,.098)
        F.view(24,'Скульптура в вестибюле',(5.197,1.223,2.554),(7.348,d*.237,3.238),34.81,.029)

def stairbank(j,sign):
    a,w,rout,rc,d,n=sizes(j);x=sign*(w/2+.32+LANE/2)
    F=Frame('C4').polar(a,rc,0,x)
    # Two stacked runs. Each escalator has forty-five rise modules to a 9 m landing.
    # The adjacent stair spans the same length with sixty risers.
    for floor in range(3):
        H=floor*9.;T=F.shift(z=H);ht=8.463 if floor!=2 else 12.77
        g=Geo()
        if floor==0:g.extend(paved(LANE,d,'coolfloor','teal'))
        else:
            for q in (-1,1):
                side=(LANE-10.3)/2
                g.slab(q*(5.15+side/2),0,-.38,0,side,15.767,'ivfloor')
                g.slab(0,q*(d+15.75)/4,-.38,0,LANE,(d-15.75)/2,'ivfloor')
                for t in(-1,1):g.slab(q*(5.15+side/2),t*5.244,-.071,.009,side,.211,'teal')
                rail(g,(q*5.109,-7.86,0.),(q*5.109,7.86,0.),1.099,.923,'bronze','gold',.036)
            if floor==2:rail(g,(-5.121,-7.895,0.),(5.121,-7.895,0.),1.099,.86,'bronze','gold',.038)
        if floor<2:
            for i in range(3):
                xx=-3.861+2.292*i
                T.use('Эскалатор • 45 ступеней',lambda:stair(45,1.911,0,.2,.35,'iron',belt=True),'Эскалаторы',(xx,-7.875,0))
                for q in (-1,1):
                    for p_ in range(8):
                        g.slab(xx+(p_-3.5)*.218,8.014*q,(-.083 if q<0 else 8.917),(.006 if q<0 else 9.006),.173,.26,'gold')
            T.use('Лестница • 60 ступеней',lambda:stair(60,2.64,0,.15,.2625,'cream'),'Лестницы',(3.365,-7.875,0))
        else:g.slab(0,0,ht,ht+.372,LANE,d,'ivfloor')
        for q in (-1,1):
            g.extend(wall(LANE,ht,[],'pearl','teal',.326,2),(0,q*(d/2+.163),0),pi if q<0 else 0)
            if floor<2:
                for t in (-1,1):
                    sw=(LANE-10.3)/2
                    g.slab(q*(5.15+sw/2),t*.001,ht,ht+.234,sw,15.756,'wall')
                g.slab(0,q*(d+15.75)/4,ht,ht+.234,LANE,(d-15.75)*.5,'wall')
            for t in (-1,1):
                u=t*5.932;v=q*(d*.25+3.935)
                strip(g,u,v,ht,4.966,4.212)
                T.area((u,v,ht-.332),(u,v,.39),532,4.56,4.013,PEACH,'Свет эскалатора')
            for y in (-6.681,-1.821,3.08,7.412):
                T.use('Бра • бронза',sconce,'Светники',(q*(LANE*.5-.191),y,4.241),-q*pi/2,1.462)
            T.area((q*6.64,.438,ht-.341),(q*3.621,.261,4.116),541,2.33,8.345,NEUTRAL,'Перила')
        # Outer edge for service vestibules; inner face is the wall of the foyer.
        apert=[]
        if j==0 and sign>0 and floor==0:apert=[(-sign*(rc-80.4),4.422,4.629)]
        if j==0 and sign<0 and floor==0:apert=[(-sign*(rc-80.4),4.422,4.629)]
        if j>0 and floor==0:apert=[(-sign*(rc-80.4),4.422,4.629)]
        g.extend(wall(d,ht,apert,'pearl','teal',.334,1),(sign*(LANE*.5+.167),0,0),-sign*pi/2)
        for q in (-1,1):
            y=q*(d/2-.172)
            T.use('Направление • '+str(floor),lambda:plaque(['ПАРТЕР','АМФИТЕАТР','ГЛАВНЫЕ ФОЙЕ'][floor],.328),'Указатели',
                (0,y,4.482),pi if q<0 else 0)
        if floor<2:
            for k in range(4):
                y=-6.378+k*3.585
                z=2.984+(.2/.35)*(y+7.875)
                for tx in (-4.84,-2.721,-.279,1.365):
                    g.box(tx,y,z-2.511,.043,.252,.183,'tube')
                    g.box(tx,y,z-2.368,.067,.304,.051,'brass')
                T.area((-1.741,y,z-.144),(-1.741,y,z-2.334),164,5.811,.334,WARM,'Ступени')
        if floor==2:
            T.area((0,0,ht-.544),(-1.195,3.884,3.233),1760,8.784,11.66,DAY,'Свет шахты')
            for k in (-1,1):
                g.slab(2.357*k,0,ht-.312,ht-.051,4.662,14.988,'op')
                for l in range(7):
                    g.box(2.357*k,2.3*(l-3),ht-.358,4.688,.128,.155,'brass')
        T.send(g,'Лестничный холл +%d'%H,'Ярусы и просветы')
    if j==0 and sign==1:
        F.view(25,'Ступени из стали',(-3.89,-13.734,1.597),(-1.337,1.466,5.777),22.411,.037)
        F.view(26,'Два подъёма',(4.132,10.313,19.67),(-2.297,-4.314,11.449),19.97,-.019)
def entry_leaf(w):
    g=Geo()
    g.box(0.,0.,1.907,w,.141,3.811,'bronze',b=.031)
    g.box(.0,-.011,.571,w-.156,.16,.929,'walnut',b=.029)
    g.box(.0,.0,2.219,w-.154,.162,2.144,'skyline')
    for s in (-1.,1.):
        for i in range(5):
            z=1.06+i*.561
            g.box(0.,s*.09,z,w-.13,.054,.048,'brass')
        for i in range(5):
            x=(i-2)*(w-.218)*.25
            g.box(x,s*.093,2.191,.039,.048,2.214,'gold')
        g.box(0.,s*.09,3.499,w-.119,.043,.213,'walnut')
        for x in (-w*.404,w*.404):
            g.rod((x,s*.094,1.537),(x,s*.213,1.537),.039,'gold',8)
            g.rod((x,s*.094,.783),(x,s*.213,.783),.039,'gold',8)
            g.rod((x,s*.213,.783),(x,s*.213,1.537),.041,'gold',10)
        for x in (-w*.425,w*.425):
            g.box(x,s*.11,.573,.046,.047,.674,'brass')
            g.box(x,s*.11,3.511,.046,.047,.239,'brass')
        for z in (.231,.931):g.box(0.,s*.113,z,w*.849,.034,.044,'brass')
    return g
def doors(F,j,w,rout):
    g=Geo()
    for t in (-1,0,1):
        x=t*w*.292;W=3.662 if t else 6.34;hl=5.10 if t else 5.22
        P=F.shift(x,-rout-.37,9.)
        P.use('Наружные светильники',sconce,'Подсветка',(-.5*W-1.368,-.274,3.288),0.,1.547)
        P.use('Наружные светильники',sconce,'Подсветка',(.5*W+1.368,-.274,3.288),0.,1.547)
        for s in (-1.,1.):
            g.slab(x+s*(W*.5+.265),-rout-.392,9.,9.077+hl,.558,.829,'teal',b=.093)
            for tx in (-1.,0.,1.):
                g.slab(x+s*(W*.5+.238)+tx*.123,-rout-.814,9.252,9.+hl,.054,.082,'brass')
            g.slab(x+s*(W*.5+.231),-rout-.536,9.,9.382,.752,1.057,'bronze')
            g.slab(x+s*(W*.5+.23),-rout-.511,hl+8.649,hl+9.213,.838,1.056,'brass',b=.089)
            leaf=W*.414
            a=s*1.298
            xx=s*(W*.5-.136)-s*.5*leaf*cos(a)
            P.use('Створка • %d'%(t==0),lambda:entry_leaf(leaf),'Двери',(xx,-.5*leaf*abs(sin(a))-.123,0),a)
        g.slab(x,-rout-.37,12.819,12.991,W+.249,.321,'brass')
        g.slab(x,-rout-.181,12.976,9.+hl,W-.077,.125,'op')
        for l in range(-4,5):g.slab(x+l*(W/8.43),-rout-.452,12.872,9.+hl,.063,.097,'bronze')
        g.slab(x,-rout-.493,9.+hl,9.491+hl,W+1.583,1.116,'teal',b=.097)
        g.slab(x,-rout-.489,hl+9.38,hl+9.492,W+1.819,1.199,'brass',b=.091)
        g.slab(x,-rout-.41,9.001,9.031,W+.713,1.564,'bronze',b=.044)
        P.area((-1.814,-3.596,4.528),(.366,-.434,2.141),456,2.854,3.26,PEACH,'У входа')
        P.area((1.49,-4.734,8.847),(-.211,0.,3.414),717,3.69,4.858,DAY,'Свет площади')
    F.send(g,'Бронзовые двери','Открытые створки')
def porticos():
    F=Frame('K1')
    for coll in ORIGINAL.collection.children:
        if not coll.name.startswith('02 '):continue
        for ob in coll.all_objects:
            if ob.type!='MESH':continue
            if not ob.name.startswith(('Главная ось / устой','Плафон 0','Прямоугольный пилон / боковой','Кессон • восточная галерея','Радиальная ось ','Фонарь ')):continue
            if not any('Пилоны'in c.name or 'Софит'in c.name or 'Аркада'in c.name for c in ob.users_collection):continue
            key='Наружный слепок '+ob.data.name
            mesh=material_copy(ob.name,key,'river','bronze')
            out=F.link(mesh,'Копия • '+ob.name,'Колоннады')
            out.matrix_world=ob.matrix_world.copy()
            out['Имя оригинала']=ob.name
    for j in range(3):
        a,w,rout,rc,d,n=sizes(j);ext=133.497 if not j else 121.843
        doors(F.shift(a=a),j,w,rout)
        depth=ext-rout;L=111.91 if not j else 130.375
        g=Geo();rr=(ext+rout)/2
        g.slab(0,-rr,8.439,9.,L,depth,'river')
        for i in range(3):g.slab(0,-ext+.419+i*.24,8.979,9.004,L,.111,'night')
        g.slab(0,-rr,30.5,31.36,L,depth,'river')
        for q in (-1,1):
            g.slab(q*L*.5,-rr,9.0,30.548,.455,depth,'river')
            g.slab(q*(w/2+.325+LANE*.5),-rout-.16,9.,30.5,LANE,.288,'river')
        F.send(g,'Порог и покрытие · '+str(j+1),'Подходы',a=a)
        if not j:
            F.view(27,'Между площадью и залом',(-3.156,-122.637,10.724),(.537,-111.162,11.54),22.456,.088)
def build():
    report('C · ТРИ ПОТОКА')
    for j in range(3):
        grade(j);vestibule(j)
        for q in (-1,1):stairbank(j,q)
    porticos()

