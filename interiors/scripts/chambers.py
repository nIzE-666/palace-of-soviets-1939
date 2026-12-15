# -*- coding:utf-8 -*-
"""Paired chamber studies and the shared Presidium connection.
No dimension in this file should be cited as a recovered measurement.
"""
from joinery import *
from forum import lectern
from layout import chamber_plan
from tesserae import tablet
from signs import inscription,plaque
XC=63.1;YC=94.9
def desk_row(j):
    g=Geo()
    col=['pine','oxhide'][j]
    g.box(0,0,.724,6.079,.419,.124,'walnut',b=.033,edge=.018)
    g.box(0,-.192,.763,6.082,.034,.039,'brass')
    g.box(0,-.211,.488,6.062,.043,.438,'oak')
    for x in (-2.904,-1.522,0.,1.522,2.904):g.slab(x,0.,0,.721,.098,.369,'oak')
    for i in range(10):
        x=(i-4.5)*.609
        g.box(x,0,.792,.583,.385,.024,col,b=.039)
        g.box(x,-.022,.808,.221,.271,.011,'ppr',-.041)
        g.box(x+.172,-.041,.817,.013,.172,.01,'woodline',.068)
        g.box(x,-.234,.541,.512,.033,.221,'walnut')
        g.box(x,-.258,.545,.149,.021,.051,'brass')
    return g
def chamber(j):
    q=2*j-1;F=Frame(['E1','E2'][j],(q*XC,YC,9))
    chairs=chamber_plan();h=15.866
    base=['teal','oldred'][j];stone=['jade','honey'][j];tone=['pine','oxhide'][j]
    name=['СОВЕТ СОЮЗА','СОВЕТ НАЦИОНАЛЬНОСТЕЙ'][j]
    boxroom(F,42.,36.,h,front=[(-16.294,2.74,4.119),(16.294,2.74,4.119)],
        rear=[(0.,3.689,7.87)],left=[(-13.114,3.512,4.86)],right=[(-13.114,3.512,4.86)],
        base=base,walls='pearl',floor='coolfloor',rim=base,profile=2,ceil=False)
    F.field('Кресло палаты · '+str(j),lambda:chair('ch'+str(j+1)),'Амфитеатр',chairs,
            'Союз' if j==0 else 'Национальности','1 200 мест • делегаты')
    g=Geo();deskpts=[]
    for i in range(24):
        y=-10.9+i*1.032;hrow=.18*(i+1)
        g.slab(0,y,-.302,hrow,41.875,1.038,'oak')
        g.slab(0,y-.461,hrow-.067,hrow+.005,41.916,.082,'brass')
        for t in range(-2,3):
            x=t*7.39
            g.slab(x,y,hrow-.073,hrow+.006,6.217,1.035,base)
            deskpts.append((x,y-.399,hrow+.003,0.))
        for s in (-1,1):
            g.slab(s*19.642,y,hrow-.085,hrow+.006,2.328,1.034,'ivfloor')
            g.box(s*18.392,y-.518,hrow-.059,.117,.037,.076,'tube')
    F.field('Ряд пюпитров '+str(j),lambda:desk_row(j),'Пюпитры',deskpts)
    g.slab(0,15.682,-.091,4.32,41.942,4.678,'cream')
    g.slab(0,18.157,.0,4.321,3.711,.468,'cream')
    # Front platform with two integrated flights.
    g.slab(0,-16.687,-.211,.901,26.14,2.678,'rose')
    g.slab(0,-15.107,.064,.829,19.636,.658,base)
    g.slab(0,-15.027,.797,.908,19.716,.744,'brass')
    for sign in (-1,1):
        g.extend(stair(5,2.599,0,.18,.307,'rose',sideposts=()),(sign*11.461,-13.862,0),pi)
        for i in range(6):
            y=(i-2.5)*5.49
            if i==0:continue
            x=sign*20.714
            g.slab(x,y,4.29 if i==5 else max(0,.175*(y+11.44)),14.765,.671,1.893,stone,b=.143)
            for t in (-1,1):
                g.slab(sign*20.482,y+.741*t,4.381,14.911,.249,.106,'gold',b=.037)
            F.use('Пластины • палата',sconce,'Бра',(sign*20.263,y,7.197),-sign*pi/2,1.619)
            F.area((sign*18.721,y,8.885),(sign*20.755,y,5.111),193,1.24,2.899,PEACH,'Засветка пилона')
        for i in range(5):
            y=(i-2.)*5.49
            g.box(sign*20.803,y,9.082,.119,2.854,5.731,base,edge=.017)
            g.box(sign*20.707,y,9.082,.119,2.546,5.44,'cream',edge=.019)
            for row in (-1,0,1):
                g.box(sign*20.609,y+row*.58,9.181,.104,.261,4.351,'brass')
        for i in range(7):
            x=sign*(8.193+i*.761)
            g.slab(x,-17.592,.821,13.413,.481,.509,stone,b=.079)
            g.slab(x-.213*sign,-17.273,.895,13.473,.082,.092,'gold')
        for i in range(6):
            F.use('Кресло на помосте',lambda:chair('pre'),'Подиум',(sign*(1.665+.997*i),-16.991,.896))
        F.use('Стол • ряд 6',lambda:table((5.931,1.052),1),'Подиум',(sign*4.161,-15.999,.894),pi)
        for i in range(3):
            x=sign*(2.458+1.792*i)
            F.use('Лампа на президиуме',lamp,'Подиум',(x,-15.764,1.746),pi)
            writing(g,x,-16.172,1.743)
    g.slab(0,-17.513,.831,13.608,15.618,.621,base,b=.128)
    g.slab(0,-17.126,2.853,12.224,14.691,.331,'oak' if j else 'jade',b=.077)
    for z in (2.941,12.181):g.box(0,-16.913,z,14.719,.189,.142,'brass')
    F.use('Трибуна и стопка листов',lectern,'Доклад',(0,-15.121,.902),pi)
    F.use('Микрофон на подставке',lambda:apparatus('mic'),'Доклад',(-.385,-14.951,1.995),pi)
    borrowed(F,'Венок, земной шар и звезда','Венок • палаты',(0,-16.891,8.323),.687,pi,'Президиум','brass','honey')
    # Lettering is built front-to-back so that the names read correctly from the hall.
    t=Geo()
    inscription(t,name,(0,0,0),.552,'gold')
    g.extend(t,(0,-16.907,4.16),pi)
    g.slab(0,0,h,h+.472,42.,36.,'pearl')
    for bdx in range(5):
        x=(bdx-2)*7.38
        for bdy in range(5):
            y=(bdy-2)*6.734
            frame(g,x,y,h-.231,7.363,6.672,.353,.516,stone)
            frame(g,x,y,h-.521,6.839,6.126,.139,.117,'brass')
            frame(g,x,y,h-.258,6.431,5.655,.263,.169,'pale')
            if bdx%2==1 or (bdy%2==0 and bdx==2):
                F.use('Подвесная люстра',crystal,'Люстры',(x,y,h-.134),0,1.02)
                F.area((x,y,h-2.925),(x,y,2.961),1496,4.441,3.692,PEACH,'Свет люстры')
                F.area((x,y,h-1.445),(x,y,h-.03),464,3.666,3.028,SAND,'Ореол')
            else:
                g.box(x,y,h-.218,5.921,4.978,.091,'op',b=.284)
                for b in range(3):g.box(x+(b-1)*1.623,y,h-.274,.071,5.087,.117,'bronze')
                F.area((x,y,h-.449),(x,y,3.48),1356,5.588,4.191,DAY,'Рассеянный свет')
    for t in (-1,1):
        F.area((t*4.496,-10.462,10.119),(0,-16.45,6.643),817,4.441,4.056,PEACH,'Государственный знак')
        F.area((t*10.175,12.066,10.75),(t*11.443,16.891,6.672),874,4.87,4.42,NEUTRAL,'Входная галерея')
        tablet(F,(t*10.65,17.738,9.143),11.283,7.151,0 if not j else 2,3*j+(0 if t<0 else 1))
    F.send(g,'Помост и задний выход','Архитектура')
    if not j:
        F.view(37,'Совет Союза · с последнего ряда',(-3.551,15.291,5.939),(0,-13.572,5.46),19.828,.045)
        F.view(38,'Зелёное сукно',(-1.311,-10.523,1.519),(-2.138,-11.298,.973),35.269,.0,4.4)
    else:F.view(39,'Совет Национальностей',(18.622,8.761,5.517),(-4.012,-11.199,5.914),20.612,.045)
def galleries(j):
    sign=2*j-1;F=Frame('E3',(sign*XC,YC,9))
    g=Geo()
    # Two shallow flights parallel to the back wall connect the raised rear landing.
    g.slab(0,20.648,-.402,0,51.368,4.72,'coolfloor')
    g.slab(0,20.648,0,4.32,4.22,4.682,'rose')
    for s in (-1,1):
        m=stair(24,3.627,0,.18,.304,'cream')
        g.extend(m,(s*(2.061+24*.304),20.561,0),s*pi/2)
        for i in range(3):
            x=s*(12.852+i*4.611)
            F.use('Пилястра кулуара',lambda:drum(7.949,.318,'honey','oldred',grooves=9),'Кулуары',(x,18.904,0))
    # Door to the semi-circular foyer, not to the Great Hall.
    g.extend(wall(51.472,7.967,[(-sign*13.242,4.213,5.32),(sign*10.682,2.508,5.32)],'pearl','teal',.298,1),(0,22.993,0.))
    for s in (-1,1):
        xx=sign*(23.941 if s>0 else -23.136)
        wd=5.279 if s>0 else 3.694
        g.slab(xx,0,-.413,0,wd,36.698,'coolfloor')
        if s>0:
            g.extend(windows(45.998,7.976,8,'pearl',.33,'day','bronze'),(sign*26.742,.059,0),-sign*pi/2)
            for u in range(7):
                y=(u-3)*5.738
                F.use('Плафон • круглый',lamp_round,'Кулуары',(xx,y,7.856),0,1.512)
                F.area((xx,y,7.383),(xx,y,0),288,2.54,2.32,PEACH,'Кулуар • свет')
                F.area((xx+sign*2.136,y,5.194),(xx-sign*.82,y,.024),428,3.816,3.471,DAY,'Боковой свет')
        else:
            g.extend(wall(45.977,7.954,[(-sign*14.501,3.89,4.611)],'pearl','teal',.327,1),(-sign*25.136,-.011,0),sign*pi/2)
            for i in range(5):
                y=(i-2)*7.233
                strip(g,xx,y,7.893,2.741,4.622)
                F.area((xx,y,7.514),(xx,y,.267),332,2.408,4.237,PEACH,'Кулуар • свет')
        g.slab(xx,.071,7.96,8.277,wd,45.844,'pearl')
        g.slab(s*11.953,-20.533,0,.007,17.67,.109,'brass')
        F.use('Диван • малахит',sofa,'Кулуары',(s*9.61,-18.966,0))
        F.use('Растение • палаты',planter,'Кашпо',(s*12.64,-19.122,0))
        F.use('Указатель • палата '+str(j),lambda:plaque('СОВЕТ СОЮЗА'if not j else 'СОВЕТ НАЦИОНАЛЬНОСТЕЙ',.216),'Указатели',
              (s*16.294,-18.377,4.656))
    g.slab(0,-20.581,-.39,.003,51.812,4.613,'coolfloor')
    g.extend(wall(51.778,7.987,[],'pearl','teal',.336,2),(0,-22.921,0),pi)
    for q in (-1,1):
        g.slab(0,q*20.587,7.95,8.287,51.889,4.838,'pearl')
        for i in range(8):
            x=(i-3.5)*6.186
            strip(g,x,q*20.517,7.892,4.77,3.215)
            F.area((x,q*20.547,7.559),(x,q*20.542,1.668),591,4.631,2.816,NEUTRAL,'Вход в палату')
    F.send(g,'Кулуар • '+str(j+1),'Привязка палат')
    if not j:
        F.view(40,'Расхождение потоков',(-23.717,-11.587,1.66),(-24.43,11.731,2.593),21.859,.109)
        F.view(41,'С верхней площадки',(1.022,19.922,5.918),(-4.543,1.631,4.561),24.119,-.025)

def meeting_table(F,count=6,kind='Совещания',shade='pine'):
    L=count*.911
    g=Geo()
    g.box(0,0,.729,L,1.804,.139,'walnut',b=.171,edge=.023)
    g.box(0,0,.823,L+.062,1.857,.069,'brass',b=.17)
    g.box(0,0,.862,L+.093,1.916,.079,'walnut',b=.193,edge=.018)
    g.box(0,0,.905,L-.211,1.591,.033,shade,b=.137)
    for s in (-1,1):
        for x in (-L*.395,0.,L*.395):
            g.box(x,s*.603,.367,.212,.213,.734,'oak',b=.036,edge=.029)
            g.slab(x,s*.603,.038,.18,.231,.225,'brass',b=.029)
        for i in range(count):
            x=(i-(count-1)*.5)*.911
            F.use('Кресло совещаний',lambda:chair('desk'),kind,(x,s*1.319,0),pi if s>0 else 0)
            writing(g,x,s*.503,.924,i%4==0)
            if i%3==0:F.use('Микрофон на подставке',lambda:apparatus('mic'),kind,(x+.299,s*.24,.924),pi if s>0 else 0)
        F.use('Кресло совещаний',lambda:chair('desk'),kind,(s*(L*.5+.417),0,0),s*pi/2)
    for x in [-.357*L,0.,.357*L]:F.use('Настольная лампа',lamp,kind,(x,0,.929))
    F.send(g,'Стол на '+str(2*count+2),kind)
def deskset(F,var=0,kind='Кабинет'):
    m=Geo();writing(m,.071,-.135,.861,1)
    F.send(m,'Письменный набор',kind)
    F.use('Стол на тумбах',lambda:table((2.73,1.29),1),kind)
    F.use('Кресло совещаний',lambda:chair('desk'),kind,(0,1.122,0),pi)
    F.use('Настольная лампа',lamp,kind,(-.93,.085,.855))
    F.use('Телефон',lambda:apparatus('phone'),kind,(.978,.192,.855))
    if var:F.use('Машинка',lambda:apparatus('type'),kind,(-.381,.284,.855))
    for s in (-1,1):F.use('Кресло собеседника',lambda:chair('guest'),kind,(s*.654,-1.124,0),s*.11)
def private_dais():
    F=Frame('E4',(0,87.85,18.))
    # A single door from the main circular passage. Both councils are otherwise independent.
    boxroom(F,12.114,30.126,7.86,front=[(0,6.759,6.173)],left=[(0,4.206,4.867)],
        right=[(0,4.206,4.867)],walls='jade',base='teal',floor='ivfloor',trim='brass',profile=2,ceil=False)
    ceiling_grid(F,12.114,30.126,7.86,2,5,'op',413,PEACH,False)
    g=Geo()
    g.slab(0,-15.433,-.194,.003,7.221,.752,'coolfloor')
    g.slab(0,0,-.044,.017,3.987,29.877,'wine')
    for q in (-1,1):
        for st in (-1,1):
            g.slab(q*(1.781+.112*st),0,.004,.019,.044,29.798,'gold')
            F.use('Диван • малахит',sofa,'Ожидание',(q*5.196,st*8.041,0),-q*pi/2)
            F.use('Фикус • центральный',planter,'Ожидание',(q*5.193,st*5.221,0.),0,1.557)
        g.slab(q*6.408,0.,-.18,.004,.419,4.231,'teal')
        F.use('Ожидание • указатель',lambda:plaque('ПРЕЗИДИУМ',.217),'Указатели',(q*5.813,0.,5.604),-q*pi/2)
    F.send(g,'Дорожка','Ожидание')
    tablet(F,(0.,14.932,4.466),8.411,4.466,0,7)
    F.view(42,'Между президиумами',(-.771,-12.431,1.755),(.144,11.221,2.996),23.216,.081)
    for j in range(2):
        q=2*j-1;R=F.shift(x=q*17.214)
        # Two cross passages; the offices face them, without a second connection to the main hall.
        boxroom(R,21.55,6.402,7.247,front=[(0,3.113,3.752)],rear=[(0,3.113,3.752)],
            walls='rose',base='oldred',floor='ivfloor',omit=(2,3),profile=2,ceil=False)
        ceiling_grid(R,21.55,6.402,7.247,4,1,'op',556,NEUTRAL,False)
        for s in (-1,1):
            U=R.shift(y=s*9.182)
            boxroom(U,21.52,11.319,7.217,walls='cream' if s>0 else 'jade',base='oak',floor='ash',
               rim='walnut',omit=((0,)if s>0 else(1,)),profile=2,ceil=False)
            ceiling_grid(U,21.52,11.319,7.217,3,2,'op',516,PEACH,False)
            tablet(U,(0,s*5.516,4.117),9.514,4.086,2 if j else 0,3+j,pi if s<0 else 0)
            for r in (-1,1):
                U.use('Диван • малахит',sofa,'Ожидание',(r*9.929,.041,0),-r*pi/2)
                U.use('Фикус • центральный',planter,'Ожидание',(r*9.773,-3.991,0),0,1.514)
                for t in (-1,1):
                    U.use('Бра • бронза',sconce,'Бра',(r*10.511,t*2.937,3.491),-r*pi/2)
                    U.area((r*8.111,t*2.682,3.38),(r*10.151,t*2.514,2.467),187,2.407,1.796,PEACH,'Подсветка стен')
            if s>0:
                meeting_table(U,9)
                if j==0:U.view(43,'Малое совещание',(-7.394,-3.739,1.643),(1.808,1.415,1.489),23.367,.079)
            else:
                for t in (-1,1):deskset(U.shift(4.227*t,-.823,.0,pi),1 if j==0 else 0)
    pres_stairs()
def pres_stairs():
    for j in range(2):
        q=2*j-1
        F=Frame('E4',(q*32.96,87.85,9.))
        # Limits X 28.24–37.68, Y 72.96–114.59. Corridor leads to the side of D2.
        g=Geo()
        g.slab(0,5.931,-.437,0,9.529,41.67,'coolfloor')
        g.slab(0,0,16.133,16.522,9.631,30.415,'pearl')
        g.slab(0,20.93,8.501,8.987,9.578,11.764,'pearl')
        g.extend(wall(9.601,16.117,[],'jade','teal',.297,1),(0,-15.128,0),pi)
        g.extend(wall(9.613,7.199,[],'jade','teal',.293,1),(0,15.226,9.))
        # Outer wall is shared with the chamber gallery; ground connection via door E3.
        g.extend(wall(30.213,7.193,[],'jade','teal',.341,1),(q*4.888,.041,9.),-q*pi/2)
        # The inner wall has two different sets of openings, on the two levels.
        g.extend(wall(30.211,7.331,[(0.,3.614,4.717)],'pearl','oldred',.31,2),(-q*4.844,0,9.),q*pi/2)
        g.extend(wall(41.645,8.919,[(-q*5.934,3.661,4.214)],'pearl','oldred',.31,2),(-q*4.844,5.934,0),q*pi/2)
        g.slab(0,-12.192,8.593,9.,9.47,5.617,'ivfloor')
        g.slab(0,10.737,8.593,9.,9.47,8.756,'ivfloor')
        mid=-q*1.556
        for u,v in [(-4.735,mid-1.481),(mid+1.481,4.735)]:
            g.slab((u+v)/2,-1.507,8.611,9.,v-u,15.827,'ivfloor')
        for side in (-1,1):
            rail(g,(mid+side*1.475,-9.367,9.),(mid+1.475*side,6.411,9.),1.102)
        rail(g,(mid-1.486,6.411,9.),(mid+1.486,6.411,9.),1.102)
        g.extend(stair(60,2.728,0.,.15,.2625,'cream'),(mid,6.362,0),pi)
        for z in (0,9):
            for k in range(4):
                y=-10.551+k*7.423
                x=q*2.117
                h=16.072 if z else 8.563
                strip(g,x,y,h,3.85,4.177)
                F.area((x,y,h-.364),(x,y,z+.228),452,3.722,4.088,NEUTRAL,'Лестничная площадка')
        for t in range(2):
            strip(g,0.,18.476+t*5.286,8.541,4.318,3.813)
            F.area((0.,18.476+t*5.286,8.149),(0.,18.142+t*5.286,.427),421,4.222,3.583,PEACH,'Переход')
        # A shared threshold beside the chambers.
        g.slab(q*4.888,-7.44,-.176,.002,.541,4.011,'pearl')
        g.slab(-q*4.801,0,8.894,9.004,.67,4.219,'pearl')
        g.slab(-q*4.801,0,-.189,.003,.571,4.031,'pearl')
        F.send(g,'Парная лестница '+str(j+1),'Связь залов')
        if not j:F.view(44,'Лестница Президиума',(-2.679,11.84,1.713),(-.196,-2.15,5.446),19.224,.019)
def build():
    report('E · ПАЛАТЫ')
    for i in (0,1):chamber(i);galleries(i)
    private_dais()

