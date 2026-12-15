# -*- coding:utf-8 -*-
"""Press, diplomatic offices, film and language services. Four-by-four desks
are a spatial hypothesis, not the designers' own floor plan."""
from joinery import *
from chambers import deskset,meeting_table
from signs import inscription,plaque
from tesserae import tablet
def press(j):
    q=2*j-1;F=Frame('G1',(q*14.115,87.85,9.));h=6.554
    W=27.542;D=29.41;gaps=[(0.,3.562,4.023)]
    boxroom(F,W,D,h,left=gaps if not j else (),right=gaps if j else (),walls='cream',base='oak',
        floor='ash',rim='walnut',profile=2,ceil=False)
    ceiling_grid(F,W,D,h,5,5,'op',257,NEUTRAL,True,'Письменный свет')
    g=Geo()
    for sign in (-1,1):
        g.extend(wall(W,6.513,[(-6.653,2.278,3.352),(6.653,2.278,3.352)],'bluewall'if not j else 'wall','oak',.217,2),
                (0,sign*3.073,0.),pi if sign<0 else 0.)
        for x in (-6.653,6.653):
            F.use('Подпись • пресса '+str(j),
                lambda:plaque('ПРЕССА'if not j else 'ДИПЛОМАТЫ',.19),'Надписи',(x,sign*2.711,4.046),pi if sign<0 else 0.)
        if j==0:
            for i in range(4):
                for t in (-1,1):
                    Q=F.shift(x=(i-1.5)*5.744,y=sign*8.974+t*2.38,a=pi if sign>0 else 0.)
                    deskset(Q,1,'Машинописное бюро')
                    Q.area((-.86,.102,1.112),(-.791,.166,.859),2.2,.316,.187,WARM,'Настольный свет')
        elif sign>0:meeting_table(F.shift(y=sign*8.971),9)
        else:
            for s in (-1,1):
                deskset(F.shift(s*7.493,-8.611,0,pi),0,'Рабочие места')
                F.use('Диван • малахит',sofa,'Ожидание',(s*2.074,-9.621,0),s*pi/2)
        for i in range(6):
            x=(i-2.5)*4.063
            g.slab(x,sign*14.128,0.,3.377,3.753,.873,'oak',b=.057)
            g.slab(x,sign*14.071,.071,.277,3.872,.947,'brass')
            for t in (-1,0,1):
                u=x+t*1.179
                g.slab(u,sign*13.679,1.069,3.08,1.082,.143,'skyline')
                for k in range(3):
                    g.box(u,sign*13.668,.396+k*.246,1.067,.149,.231,'walnut')
                    g.box(u,sign*13.564,.427+k*.246,.239,.081,.066,'brass')
        F.use('Фикус • центральный',planter,'Ожидание',(-q*10.648,sign*2.032,.0),0,1.395)
        F.use('Бра • бронза',sconce,'Бра',(-q*10.516,sign*2.689,2.561),pi if sign<0 else 0.)
    for sign in (-1,1):
        for s in (-1,1):
            T=F.shift(s*13.552,sign*8.883,3.051,-s*pi/2)
            tablet(T,(0.,0.,0.),5.511,2.511,2 if j else 1,(j+sign+2*s)%7,0.,'Панно')
            for i in (-1.,1.):
                P=T.shift(i*3.839,0.,.189)
                P.use('Бра • бюро',sconce,'Свет')
                P.area((0.,-2.17,.826),(.0,-.261,-.426),122,1.644,1.492,PEACH,'Картина')
    F.send(g,'Приёмная и архив','Стеллажи')
    if not j:
        F.view(56,'Пресс-бюро',(-10.978,4.077,1.733),(3.167,9.319,1.431),23.776,.054)
        F.view(57,'Машинка и телефон',(-2.583,5.351,1.362),(-2.563,6.334,.978),43.442,.014,4.8)
    else:F.view(58,'Дипломатическая комната',(-8.433,4.001,1.738),(1.218,9.277,1.762),25.975,.034)
def receiver():
    g=Geo();g.box(0,0,.117,.616,.351,.228,'oak',b=.049,edge=.027)
    g.box(0,-.163,.137,.561,.058,.186,'iron',b=.019)
    g.box(.134,-.198,.156,.219,.026,.109,'lampgreen',b=.006)
    for k in range(9):g.box(.059+k*.019,-.213,.149,.005,.013,.056,'shadow')
    for k in range(3):
        x=-.207+k*.086
        g.rod((x,-.182,.128),(x,-.237,.128),.027,'brass',12)
    for k in range(12):g.box((k-5.5)*.034,0,.237,.022,.238,.015,'shadow',b=.004)
    g.pipe([(.412+.112*cos(i*pi/14),.015,.126+.151*sin(i*pi/14))for i in range(15)],.012,'iron',7)
    for s in (-1,1):
        g.rod((.412+.112*s,.015,.116),(.412+.087*s,.015,.116),.064,'ink',14)
        g.rod((.412+.087*s,.015,.116),(.412+.069*s,.015,.116),.042,'edge',12)
    g.pipe([(.502,.011,.09),(.604,.041,.019),(.663,-.108,.011),(.466,-.193,.012),(.287,-.163,.044)],.004,'iron',6)
    return g
def projector():
    g=Geo()
    g.slab(0,0,.017,.157,.968,1.356,'iron',b=.112,edge=.032)
    g.slab(0,0,.143,.987,.598,.765,'signal',b=.036)
    g.slab(0,0,.983,1.442,.751,1.616,'iron',b=.074,edge=.047)
    g.box(0,-.586,1.416,.846,.641,.826,'ink',b=.069,edge=.039)
    for k in range(6):g.box(0,-.657,1.867,.067+.117*k,.423,.056,'chrome',b=.017)
    for t in (-1,1):
        z=1.387+t*.529;y=.209
        g.rod((-.249,y,z),(.246,y,z),.358,'iron',32)
        for s in (-1,1):
            g.rod((s*.243,y,z),(s*.279,y,z),.353,'chrome',40)
            for k in range(6):
                b=k*TAU/6;yy=y+.212*cos(b);zz=z+.212*sin(b)
                g.rod((s*.277,yy,zz),(s*.287,yy,zz),.079,'ink',13)
            g.rod((s*.277,y,z),(s*.301,y,z),.091,'brass',13)
        g.box(t*.384,-.671,1.446,.047,.527,.457,'cold')
        for l in range(6):g.box(t*.417,-.665,1.316+l*.057,.032,.374,.027,'shadow')
    for z,r,l,c in [(.521,.244,1.044,'bronze'),(.914,.205,1.154,'chrome'),(1.123,.248,1.318,'ink'),
                  (1.304,.199,1.337,'skyline')]:
        g.rod((0,z,1.338),(0,l,1.338),r,c,20)
    return g
def media(k):
    a=(4+8*k)*pi/16;F=Frame('G2').polar(a,79.484,18.)
    h=10.432;w=13.765;d=13.162
    boxroom(F,w,d,h,walls='bluewall',base='oak',floor='ash',rim='walnut',ceil=False,profile=1,omit=(1,))
    g=Geo()
    g.extend(wall(w,4.93,[(0.,3.051,3.749)],'cream','teal',.251,2),(0,d/2+.126,0.))
    g.extend(wall(w,h-4.88,[(0.,4.656,3.035)],'cream','teal',.247,1),(0,d/2+.126,4.881))
    g.slab(0.,d/2+.288,-.237,.005,3.242,.794,'coolfloor')
    g.slab(.033,4.744,4.648,4.949,w,3.701,'ivfloor')
    g.extend(stair(30,2.343,0.,.165,.311,'oak'),(-5.353,-6.438,0.))
    rail(g,(-4.114,2.938,4.951),(6.833,2.938,4.951),1.107,.973)
    F.use('Кинопроектор • верхняя зона',projector,'Аппаратные',(0,4.942,4.948))
    F.use('Кресло совещаний',lambda:chair('desk'),'Аппаратные',(3.105,4.282,4.949))
    F.use('Стол технический',lambda:table((2.342,.993),1),'Аппаратные',(3.073,5.36,4.949))
    F.use('Усилитель и наушники',receiver,'Аппаратные',(3.022,5.415,5.811))
    for i in range(4):
        x=-2.273 if i<2 else 3.322;y=-3.271+(i%2)*3.679
        Q=F.shift(x,y,0.)
        Q.use('Пульт переводчика',lambda:table((3.168,1.371),1),'Перевод')
        Q.use('Кресло совещаний',lambda:chair('desk'),'Перевод',(0,-1.057,0.))
        Q.use('Усилитель и наушники',receiver,'Перевод',(.394,.252,.853))
        Q.use('Микрофон на подставке',lambda:apparatus('mic'),'Перевод',(-.779,.138,.863))
        Q.use('Настольная лампа',lamp,'Перевод',(-1.171,.286,.856))
        Q.send(plaque('%02d'%(k*4+i+1),.128),'Канал '+str(k*4+i+1),'Перевод',(1.003,-.658,.492),0,.669)
        writing(g,x-.192,y-.196,.859)
        g.box(x,y+.722,1.022,3.019,.07,1.779,'oak')
        g.box(x,y+.683,1.476,2.83,.09,.683,'velvet')
        Q.area((.458,-.931,1.754),(.467,.191,.998),24.7,1.137,.748,PEACH,'Шкала прибора')
        Q.area((0,-.197,3.162),(0,.108,.491),102,2.58,1.486,PEACH,'Стол')
    g.slab(0.,0,h,h+.223,w,d,'pearl')
    for x in (-3.334,3.334):
        for y in (-2.991,4.282):
            strip(g,x,y,h,4.142,2.342)
            F.area((x,y,h-.427),(x,y,3.634),241,3.772,1.886,PEACH,'Под потолком')
    F.send(g,'Аппаратная '+str(k+1),'Площадки')
    if k==0:
        F.view(59,'Четыре из шестнадцати каналов',(.562,-5.884,1.708),(-1.257,-.849,1.494),21.551,.039)
        F.view(60,'Наушники переводчика',(4.261,-4.283,1.574),(3.881,-3.023,.99),38.419,.004,5.2)
        F.view(61,'Киноустановка',(-2.534,3.437,6.239),(.341,5.069,6.339),26.876,.039)


def cafe_set():
    g=Geo()
    g.lathe(0,0,[(0,.351),(.049,.362),(.078,.247),(.154,.092),(.637,.063),(.709,.204)],'bronze',14)
    g.cyl(0,0,.701,.776,.669,'walnut',28)
    g.ring(0,0,.742,.764,.675,.026,'brass',28)
    g.cyl(0,0,.773,.794,.645,'pearl',28)
    for i in range(3):
        a=i*TAU/3
        g.extend(chair('guest'),radial(a,.971,0.),a)
        x,y=polar(a,.406)
        g.cyl(x,y,.794,.806,.111,'china',14)
        g.cyl(x,y,.805,.898,.039,'china',16,.067)
        g.cyl(x,y,.897,.899,.057,'oak',14)
        g.rod((x+.062,y,.843),(x+.084,y,.864),.012,'china',7)
    g.cyl(0,0,.794,.934,.065,'bottle',12,.029)
    for i in range(5):
        x,y,z=radial(i*TAU/5,.104,1.076+.043*cos(i))
        g.rod((0,0,.91),(x,y,z),.005,'leaf',5)
        g.ball((x,y,z),.041,'edge' if i%2 else 'carmine',7,4)
    return g
def side_perimeter(F,sign):
    # Ground floor dog-leg from the front bank to its adjoining side bank.
    q=sign
    # X limits at the hydraulic and dressing-room access remain available for the staff stair.
    L=F.shift(q*69.968,-80.4)
    g=paved(28.228,6.284,'coolfloor','teal')
    g.extend(wall(28.228,6.694,[(0.,4.619,3.441)],'cream','teal',.32,2),(0,-3.302,0),pi)
    g.extend(wall(20.526,6.694,[(1.396*q,3.279,3.631)],'cream','teal',.316,2),(-q*3.831,3.304,0))
    g.extend(wall(6.304,6.694,[],'pearl','teal',.32,1),(q*14.24,0,0),-q*pi/2)
    L.send(g,'Поперечная галерея','Переходы')
    ceiling_grid(L,28.228,6.284,6.694,5,1,'op',322,PEACH,False)
    L.send(plaque('БУФЕТ'if q<0 else 'МЕДПУНКТ',.218),'Вход','Указатели',(0,-2.918,4.271),pi)
    L.send(plaque('СЛУЖБЫ',.198),'Службы','Указатели',(-q*2.435,2.854,4.27))
    C=F.shift(q*80.414,-60.871)
    g=paved(7.318,32.827,'coolfloor','teal')
    g.extend(wall(32.814,6.682,[(0.,3.194,3.94)],'pearl','teal',.316,2),(q*3.819,0,0),-q*pi/2)
    g.extend(wall(32.792,6.682,[(10.722*q,2.568,3.112)],'pearl','teal',.332,2),(-q*3.823,0,0),q*pi/2)
    C.send(g,'Продольная галерея','Переходы')
    ceiling_grid(C,7.318,32.827,6.691,1,7,'op',294,NEUTRAL,False)
    C.send(plaque('УБОРНЫЕ',.215),'Уборные','Указатели',(q*3.436,0,4.777),-q*pi/2)
    for y in (-12.168,-5.313,5.481,12.431):
        C.use('Скамья зелёная • подходы',sofa,'Ожидание',(q*2.943,y,0),-q*pi/2)
        C.use('Бра • бронза',sconce,'Бра',(q*3.422,y,3.186),-q*pi/2)
    # Service foyer 56..76.4, -76.94..-49.5; stair to the actors' quarters.
    R=F.shift(q*66.225,-63.158)
    g=Geo();g.slab(0,0,6.598,6.942,20.367,27.632,'pearl')
    from vertical import guarded_floor
    guarded_floor(g,-10.258,10.258,-13.783,13.783,q*3.295,-6.581,0,run=.42,material='coolfloor',seat=2.984)
    g.extend(wall(27.514,6.697,[],'wall','teal',.31,2),(-q*10.394,0,0),q*pi/2)
    g.extend(wall(20.503,6.687,[],'wall','teal',.312,2),(0,13.894,0))
    for side in (-1,1):
        x=q*3.295+side*2.988
        rail(g,(x,-11.17,0.),(x,-1.991,.0),1.079)
    g.extend(wall(20.496,6.617,[(0,3.292,3.665)],'bluewall','oak',.298,1),(0,3.728,0))
    for i in range(3):
        deskset(R.shift((i-1)*5.311,9.661),1,'Почта')
        for k in range(2):
            x=(i-1)*6.731;y=9.652-k*15.32
            strip(g,x,y,6.59,5.172,4.674)
            R.area((x,y,6.256),(x,y,.337),565,5.08,4.391,PEACH,'Рабочий свет')
    R.send(plaque('ПОЧТА',.188),'Почта','Указатели',(0.,3.421,4.319))
    R.send(g,'Почта и служебный спуск','Почтовая служба')
def cafe():
    F=Frame('G3',(-69.968,-96.129,0.));h=6.724
    boxroom(F,28.226,24.492,h,walls='cream',base='oak',floor='ivfloor',omit=(1,),ceil=False,profile=2)
    ceiling_grid(F,28.226,24.492,h,4,4,'op',348,NEUTRAL,False)
    g=Geo()
    for i in range(5):
        x=(i-2)*4.446
        for j in range(3):
            y=-3.839+4.422*j
            F.use('Кафе • тройка',cafe_set,'Столики',(x,y,0),.17*j+.243*i)
        F.use('Люстра • над буфетом',crystal,'Свет',(x,-8.423,6.674),0,.724)
        F.area((x,-8.173,4.194),(x,-9.244,1.34),143,3.326,2.524,WARM,'Свет над прилавком')
    g.slab(0,-8.647,0,1.084,22.871,1.132,'oak',b=.144)
    g.slab(0,-8.641,1.077,1.183,23.172,1.198,'ivfloor',b=.118)
    for k in range(12):
        x=(k-5.5)*1.856
        g.box(x,-8.044,.513,1.541,.067,.743,'walnut')
        g.box(x,-7.996,.522,1.306,.064,.559,'bronze')
        g.cyl(x,-8.613,1.182,1.202,.193,'china',18)
        for t in range(4):
            g.ball((x-.079+.049*t,-8.612,1.267),(.043,.096,.071),'ash',10,5)
    for k in range(19):
        x=(k-9)*1.22
        g.slab(x,-11.631,0,3.817,1.118,.911,'oak')
        g.slab(x,-11.11,1.518,3.404,.971,.171,'skyline')
        for i in range(4):g.box(x,-11.02,1.132+i*.663,1.173,.301,.076,'brass')
    F.send(g,'Маршрут подноса','Буфет')
    F.view(62,'Буфет',(-7.367,8.517,1.566),(-1.462,-6.318,1.76),24.818,.081)
def clinic():
    F=Frame('G3',(69.968,-96.129,0.));h=6.717
    boxroom(F,28.226,24.492,h,walls='bluewall',base='jade',floor='coolfloor',omit=(1,),ceil=False,profile=2)
    ceiling_grid(F,28.226,24.492,h,4,4,'op',342,DAY,False)
    g=Geo()
    g.extend(wall(28.21,h,[(-7.,2.332,3.445),(7.,2.332,3.445)],'wall','jade',.229,1),(0,3.012,0))
    deskset(F.shift(-5.731,7.657,0.,pi),0,'Регистратура')
    for t in (0,1):F.use('Диван • малахит',sofa,'Приёмная',(6.191+t*4.41,10.887,0.))
    for j in (-1,1):
        for i in range(5):
            x=(i-2)*5.291;y=-4.35+j*3.481
            g.slab(x,y,0.544,.739,1.119,2.233,'linen',b=.104,edge=.055)
            g.box(x,y+.767,.807,.87,.457,.174,'china',b=.162,edge=.058)
            g.slab(x,y-.356,.742,.823,1.184,1.669,'signal',b=.097,edge=.031)
            g.slab(x,y-.421,.812,.844,1.213,.329,'edge')
            for s in (-1,1):
                for t in (-1,1):g.cyl(x+.544*s,y+1.113*t,0.,1.144,.039,'chrome',9)
                for k in range(2):g.rod((x-.53,y+s*1.113,.836+k*.253),(x+.54,y+s*1.113,.836+k*.253),.03,'chrome',8)
            g.slab(x+1.184,y+.782,.0,.947,.564,.56,'jade',b=.039)
            g.slab(x+1.184,y+.782,.941,.997,.617,.602,'china',b=.042)
            F.use('Настольная лампа',lamp,'Медпункт',(x+1.184,y+.782,1.))
        for x in [-7.84,2.436,7.99]:
            g.box(x,-4.511+j*3.466,1.341,.139,3.993,2.139,'linen')
            for y in (-1.92,1.92):g.cyl(x,-4.511+j*3.466+y,0,2.514,.044,'chrome',10)
    F.send(g,'Приёмная и койки','Медпункт')
    F.view(63,'Медпункт',(-3.311,-3.479,1.679),(-.139,-7.517,1.176),24.088,.079)
def sanitary(q):
    F=Frame('G3',(q*94.984,-60.871,0));w=21.639;d=32.784;h=5.726
    boxroom(F,w,d,h,walls='pearl',base='jade',floor='coolfloor',ceil=False,omit=(2 if q>0 else 3,))
    ceiling_grid(F,w,d,h,4,5,'op',273,NEUTRAL,False)
    g=Geo()
    for s in (-1,1):
        g.extend(wall(w,h,[(0,3.263,3.04)],'bluewall','teal',.234,1),(0,s*3.277,0))
        for i in range(10):
            x=(i-4.5)*1.93
            g.slab(x,s*14.51,0.,.443,.483,.62,'china',b=.156)
            g.ring(x,s*14.442,.431,.512,.323,.057,'china',18)
            g.slab(x,s*15.012,.436,1.247,.526,.264,'china',b=.077)
            g.slab(x-.961,s*14.524,.109,2.438,.093,3.149,'teal')
            g.slab(x+.961,s*14.524,.109,2.438,.093,3.149,'teal')
            if i%4:
                g.slab(x,s*12.981,.111,2.343,1.803,.072,'jade')
                g.box(x+.578,12.931*s,1.062,.149,.219,.238,'brass')
            else:g.slab(x+.842,s*13.795,.104,2.334,.059,1.627,'jade')
        for t in (-1,1):
            g.slab(t*5.918,s*4.031,.734,.951,8.049,1.06,'ivfloor',b=.121)
            g.box(t*5.918,s*3.861,1.955,7.894,.137,1.574,'mirror')
            for k in range(5):
                x=t*5.918+(k-2)*1.514
                g.lathe(x,s*4.017,[(0,.229),(.114,.166),(.476,.109),(.739,.217)],'china',14)
                g.ring(x,s*4.153,.941,1.016,.338,.117,'china',20)
                g.cyl(x,s*4.153,.949,.967,.235,'river',18)
                g.pipe([(x,s*3.992,.97),(x,s*3.992,1.251),(x,s*4.151,1.288),(x,s*4.215,1.234)],.028,'chrome',7)
    F.send(g,'Санитарный узел','Раковины и кабины')
    if q==1:F.view(64,'Полированные раковины',(-8.954,8.773,1.478),(-5.732,4.017,1.21),28.388,.067)
def build():
    report('G · ВСПОМОГАТЕЛЬНЫЙ КОНТУР')
    for i in range(2):press(i)
    for i in range(4):media(i)
    for sign in (-1,1):
        side_perimeter(Frame('G3'),sign);sanitary(sign)
    cafe();clinic()

