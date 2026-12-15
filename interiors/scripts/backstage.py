# -*- coding:utf-8 -*-
"""Below the arena. Gelfreikh and Eskuzovich describe the programme, not
the dimensions, not the number of rooms and not the machinery. This
interpretive scenery is deliberately static."""
from joinery import *
from vertical import guarded_floor
from signs import plaque,inscription
from approach import coat
LOW=-12.60
DELTA=4.20
ALPHA=TAU/48
MATERIALS=('ash','teal','jade','shadow','river','op','dark','ochre')
LABELS=('СЦЕНА','РЕЗЕРВУАР','ЭКРАНЫ','МОНТАЖ','ЛЁД','СВЕТ','РЕЗЕРВ','РЕЗЕРВ')
def stage_body():
    g=Geo()
    for h,t,r,k in [(1.64,.326,19.43,'iron'),(1.958,.092,19.46,'brass'),
            (1.54,.119,19.22,'cold'),(1.331,.227,19.096,'iron')]:
        g.cyl(0,0,h,h+t,r,k,80)
    for j in range(32):
        a=TAU*j/32
        g.rbox(a,17.5,.67,1.36,.462,2.58,'iron',b=.063)
        g.rbox(a,17.5,1.298,1.41,1.629,2.956,'cold')
        g.rod(radial(a,16.91,.744),radial(a,18.112,.744),.582,'iron',12)
        g.rod(radial(a,18.138,.744),radial(a,18.2,.744),.267,'brass',12)
        g.rbox(a,19.432,1.649,1.921,.741,.116,'brass')
    return g
def stage_surface(j):
    g=Geo()
    g.cyl(0,0,2.039,2.176,19.323,MATERIALS[j],96)
    g.ring(0,0,2.171,2.187,19.075,.139,'gold',96)
    if j in (0,3,7):
        for y in range(-16,17,2):
            length=2*sqrt(18.614**2-y*y)
            g.slab(0.,y,2.175,2.181,length,.037,'bronze')
        for x in (-13.,13.):
            for y in (-7.31,7.31):
                g.slab(x,y,2.17,2.427,1.61,1.61,'iron')
                for s in (-1,1):
                    for t in (-1,1):g.cyl(x+s*.386,y+t*.386,2.412,7.974,.091,'chrome',8)
                    for k in range(7):
                        dx=.377*(-1)**k
                        g.rod((x+dx,y+s*.382,2.47+.763*k),(x-dx,y+s*.382,3.233+.763*k),.059,'iron',7)
            g.box(x,0,8.053,.989,15.353,.362,'iron')
        for y in (-7.31,7.31):
            g.box(0.,y,8.462,26.951,.87,.545,'iron')
            if j==0:
                g.box(0.,y,8.344,24.21,1.017,.09,'brass')
                for i in range(-5,6):
                    g.cyl(i*2.06,y,7.483,8.411,.249,'shadow',12,.386)
                    g.cyl(i*2.06,y,7.463,7.512,.23,'op',12)
        if j==0:
            for q in (-1.,1.):
                for i in range(21):
                    x=q*(12.-i*.243)
                    g.cyl(x,7.33+.173*cos(i*.35),2.241,7.99,.221,'wine',12,.173)
    if j in (1,4):
        g.cyl(0,0,2.181,2.71 if j==1 else 2.218,17.77,'gem'if j==1 else 'pale',96)
        g.ring(0,0,2.169,2.961,17.862,.269,'chrome',96)
        g.ring(0,0,2.813,2.951,17.94,.128,'brass',96)
    if j==2:
        for k in range(4):
            a=k*pi/2
            g.rbox(a,9.236,2.183,8.124,18.405,.244,'iron')
            g.rbox(a,9.394,2.735,7.928,17.766,.12,'pale')
            for s in (-1,1):g.rbox(a,9.319,2.194,8.391,.228,.452,'chrome',s*9.186)
    if j==5:
        g.ring(0,0,2.179,2.238,17.638,.236,'brass',96)
        for i in range(24):g.rbox(i*TAU/24,9.642,2.168,2.238,.107,17.21,'chrome')
    if j==6:
        for s in (-1,1):
            for i in range(6):g.box(s*8,(i-2.5)*3.516,3.25,4.4,2.67,2.155,'oak',b=.098)
    return g
def pedestal():
    g=Geo()
    g.cyl(0,0,-.31,.495,20.47,'iron',96)
    for i in range(3):
        g.cyl(0,0,.47+1.73*i,2.238+1.73*i,8.51-1.348*i,'chrome',72)
        g.ring(0,0,2.16+1.73*i,2.306+1.73*i,8.772-1.348*i,.441,'bronze',72)
    g.cyl(0,0,5.643,10.94,4.966,'chrome',64)
    for k in range(16):
        a=TAU*k/16;x,y=polar(a,15.4)
        g.lathe(x,y,[(.493,1.793),(.748,1.767),(.764,1.202),(2.45,1.17),(2.541,1.22)],'cold',16)
        g.ring(x,y,2.33,2.57,1.232,.609,'brass',20)
        g.cyl(x,y,2.489,10.621,.592,'chrome',16)
        g.rbox(a,11.343,10.386,11.569,.964,18.991,'iron')
        g.rbox(a,11.343,10.289,10.477,1.448,18.991,'cold')
        g.rod(radial(a,15.4,5.461),radial(a,19.712,10.365),.197,'bronze',10)
        g.rod(radial(a,15.4,5.461),radial(a,8.41,10.365),.223,'bronze',10)
    for z,t,r,m in [(10.28,.244,20.414,'bronze'),(10.51,.942,20.829,'iron'),(11.432,.409,20.914,'cold')]:
        g.cyl(0,0,z,z+t,r,m,96)
    for r in (20.627,17.793,6.882):
        g.ring(0,0,10.241,10.384,r,.119,'tube',96)
    return g
def pit():
    F=Frame('H1',(0,0,LOW))
    g=Geo();g.cyl(0,0,-.439,.0,75.015,'concrete',288)
    g.ring(0,0,11.737,11.926,75.312,54.324,'concrete',288)
    for r in (37.32,51.178,58.47,72.32):
        g.ring(0,0,.002,.086,r+.165,.395,'iron',288)
        g.ring(0,0,.083,.159,r,.099,'chrome',288)
    for r in (27.19,30.67,40.33,62.74,68.36,73.515):
        g.ring(0,0,10.875,11.733,r,.457,'iron',192)
        g.ring(0,0,10.811,10.971,r+.151,.764,'cold',192)
    for j in range(48):
        a=ALPHA*j
        g.rbox(a,48.01,10.484,11.784,.29,52.65,'iron')
        g.rbox(a,48.01,10.424,10.517,.61,52.592,'cold')
        for r in (24.197,32.46,50.18,70.107):
            g.rbox(a,r,10.084,10.483,1.211,3.882,'iron')
            g.rbox(a,r,10.065,10.105,.936,3.614,'op'if r>30 else 'tube')
            if j%2==0:
                F.area(radial(a,r,9.879),radial(a,r,1.625),1624 if r>33 else 927,4.223,2.818,
                    SKY if r in (32.46,70.107)else WARM,'Потолочный прибор')
        if j%2==0:
            x,y=polar(a,28.67)
            g.slab(x,y,0,10.523,.899,.899,'cold',ang=a,b=.086)
            for v in (-1,1):
                g.rbox(a,28.671,.02,10.369,.135,1.393,'iron',v*.458)
                g.rod(radial(a,28.68,6.783,v*.432),radial(a,28.68,10.435,v*3.947),.158,'iron',8)
            g.rbox(a,28.67,.33,.63,1.319,1.52,'bronze')
            g.rbox(a,28.09,2.357,3.911,.136,.277,'tube')
            F.area(radial(a,26.613,3.979),radial(a,17.585,6.291),632,1.461,1.96,WARM,'Заливка опор')
        if j%6==3:
            for n in (-1.,1.):g.rbox(a,55.22,.005,.011,.126,39.561,'edge',.88*n)
    F.send(g,'Кольцо в трюме','Кольцо')
    F.send(pedestal(),'Подъёмник • условный','Подъёмник')
    for j in range(8):
        S=F.polar(j*TAU/8,54.82)
        S.use('Круг • накатная платформа',stage_body,'Площадки')
        S.send(stage_surface(j),LABELS[j].capitalize(),'Площадки')
        for s in (-1.,1.):
            S.send(plaque('%d · %s'%(j+1,LABELS[j]),.321,'iron','edge'),'Шильд','Знаки',(0,-s*19.506,1.836),0. if s>0 else pi)
        S.area((0,-21.23,3.246),(0,-19.457,2.124),71,3.62,.92,PEACH,'Подпись')
        S.area((0,21.23,3.246),(0,19.457,2.124),71,3.62,.92,PEACH,'Подпись')
    F.view(65,'Подача декораций',radial(pi/8,32.725,2.033),(-.56,-.311,5.312),23.119,.019)
    F.view(66,'За сценой',(25.296,-64.37,4.673),(-1.796,-53.547,5.193),20.18,.004)
    F.view(67,'Ширина трюма',radial(pi/8,76.939,10.362),radial(pi/8,26.341,3.234),17.865,-.069)
def mirrors(g,x,y,z,w,h):
    g.box(x,y,z,w,.082,h,'bronze',b=.04)
    g.box(x,y-.044,z,w-.088,.018,h-.093,'mirror')
    for s in (-1.,1.):
        for i in range(6):
            t=z+h*(i/5-.5)*.861
            g.rod((x+s*(w*.5+.068),y,t),(x+s*(w*.5+.068),y-.063,t),.059,'brass',7)
            g.ball((x+s*(w*.5+.068),y-.092,t),.046,'bulb',7,4)
def vanity():
    g=Geo()
    g.slab(0,0,.749,.823,1.411,.721,'oak',b=.042)
    g.slab(0,0,.818,.862,1.424,.727,'rose',b=.039)
    for s in (-1.,1.):
        for t in (-1.,1.):g.slab(s*.61,t*.29,.0,.752,.096,.096,'walnut',b=.013)
        g.box(s*.286,-.08,.661,.546,.513,.171,'walnut',b=.027)
        g.box(s*.286,-.348,.661,.513,.054,.138,'oak')
        g.ball((s*.286,-.381,.661),.024,'brass',8,4)
    mirrors(g,0,.263,1.487,1.031,1.253)
    for i in range(6):
        x=[-.517,-.418,-.309,.385,.509,.406][i];y=[.11,-.003,.068,.053,.13,-.124][i]
        h=[.124,.096,.113,.159,.191,.065][i];r=.041 if i!=5 else .068
        g.cyl(x,y,.861,.861+h,r,['bottle','redgem','china'][i%3],11)
        g.cyl(x,y,.861+h,.899+h,r*.644,'gold',10)
    g.cyl(-.179,-.188,.862,.91,.096,'china',16)
    g.cyl(-.179,-.188,.907,.92,.088,'blush',16)
    for i in range(3):
        x=-.21+i*.064;z=1.051+.013*i
        g.rod((-.17+.03*i,-.181,.903),(x,-.222,z),.009,'oak',8,.014)
        g.rod((x,-.222,z),(x,-.223,z+.038),.014,'brass',8,.017)
        g.ball((x,-.224,z+.055),(.022,.022,.034),'wine'if i==1 else 'oak',9,6)
    g.cyl(.086,-.17,.862,.886,.106,'brass',24)
    g.cyl(.086,-.17,.885,.892,.097,'rose',24)
    g.rod((.086,-.082,.982),(.086,-.076,.982),.104,'bronze',24)
    g.rod((.086,-.085,.982),(.086,-.080,.982),.095,'mirror',24)
    for i in range(3):
        x=.225+i*.055
        g.cyl(x,-.191,.862,.925,.018,'shadow',10)
        g.cyl(x,-.191,.924,.949,.017,'brass',10)
        g.cyl(x,-.191,.948,.977,.013,['wine','oldred','carmine'][i],10,.012)
    for i in range(6):
        x=[-.517,-.418,-.309,.385,.509,.406][i];y=[.11,-.003,.068,.053,.13,-.124][i]
        h=[.124,.096,.113,.159,.191,.065][i];r=.041 if i!=5 else .068
        g.ring(x,y,.871+.54*h,.887+.54*h,r+.0007,.003,'edge',11)
    g.cyl(0,-.845,.032,.079,.176,'bronze',12)
    g.cyl(0,-.845,.071,.42,.05,'brass',9)
    for h,r,k in [(0,.243,'oak'),(.05,.238,'pine')]:g.cyl(0,-.845,.406+h,.463+h,r,k,14)
    return g
def dresser():
    g=Geo()
    for s in (-1,1):
        for t in (-1,1):
            for u in (-1,1):g.slab(2.77*s+u*.924,3.063*t,0,2.326,.11,.584,'walnut')
            g.slab(2.77*s,3.063*t,.29,.389,1.977,.574,'oak')
            g.slab(2.77*s,3.063*t,2.254,2.354,1.977,.591,'oak')
            g.rod((2.77*s-.94,3.063*t,1.933),(2.77*s+.94,3.063*t,1.933),.025,'chrome',8)
            for i in range(4):g.extend(coat(i+int(s)+2*int(t)),(2.77*s+(i-1.5)*.406,3.063*t,0),pi/2)
    return g
def rack():
    g=Geo()
    for i in range(7):g.extend(coat(i),(0,(i-3)*.347,0))
    for s in (-1.,1.):
        g.cyl(0,s*1.294,.063,2.009,.041,'chrome',9)
        g.box(0,s*1.294,.093,.943,.088,.092,'iron')
        for t in (-1.,1.):g.ball((t*.391,s*1.294,.063),.068,'iron',8,4)
    g.rod((0,-1.294,1.931),(0,1.294,1.931),.024,'chrome',8)
    g.box(0,0,2.106,.747,2.721,.115,'oak')
    return g
def rehearsal():
    g=Geo()
    for q in (-1.,1.):
        x=q*4.863
        for t in range(5):
            y=(t-2)*1.438
            g.box(x,y,1.65,.132,1.427,2.657,'walnut')
            g.box(x-q*.075,y,1.65,.027,1.382,2.587,'mirror')
            for h in (.881,1.168):g.rod((x,y,h),(x-q*.397,y,h),.024,'brass',8)
        for h in (.881,1.168):g.rod((x-q*.397,-3.548,h),(x-q*.397,3.548,h),.039,'oak',10)
    # Upright piano and bench.
    g.box(-2.77,3.227,.703,1.982,.579,1.406,'walnut',b=.057)
    g.box(-2.77,2.789,.739,1.839,.364,.164,'shadow',b=.02)
    g.box(-2.77,2.846,1.266,1.156,.263,.08,'oak')
    for i in range(52):
        x=-2.77+(i-25.5)*.033
        g.slab(x,2.721,.821,.842,.0314,.244,'china')
        if i%7 not in (1,5)and i<51:g.slab(x+.016,2.772,.842,.868,.019,.121,'shadow')
    for i in range(3):g.box(-2.77+(i-1)*.073,2.793,.098,.033,.32,.044,'brass')
    g.cyl(-2.77,2.053,.011,.409,.084,'oak',10)
    g.box(-2.77,2.053,.467,1.029,.531,.143,'pine',b=.071)
    return g
def controls():
    g=Geo()
    g.box(0,0,1.198,1.647,.572,2.396,'iron',b=.056)
    g.box(0,-.291,1.255,1.489,.081,2.071,'verdigris',b=.022)
    for i in range(3):
        x=(i-1)*.449
        z=1.875
        g.rod((x,-.331,z),(x,-.391,z),.186,'bronze',20)
        g.rod((x,-.387,z),(x,-.402,z),.156,'edge',20)
        for j in range(7):
            a=j*pi/6
            g.rod((x+.108*cos(a),-.405,z+.108*sin(a)),(x+.141*cos(a),-.405,z+.141*sin(a)),.006,'iron',6)
        g.rod((x,-.414,z-.031),(x+.103*cos(i+1),-.414,z-.031+.117*sin(i+1)),.008,'wine',6)
        g.rod((x,-.331,1.448),(x,-.419,1.448),.093,'iron',12)
        g.rod((x,-.407,1.448),(x+.097,-.551,1.417),.026,'brass',8)
        g.ball((x+.097,-.571,1.412),.056,'dark',8,4)
        for j in range(4):
            y=1.19-j*.214
            for s in (-1,1):
                g.rod((x+s*.083,-.326,y),(x+s*.083,-.393,y),.04,'bronze',10)
                g.ball((x+s*.083,-.395,y),.03,('lampgreen'if i%2 else 'redgem') if s==1 else 'chrome',8,4)
    for j in range(9):g.box(0,-.341,.309+j*.031,1.303,.017,.011,'iron')
    return g
def vents():
    g=Geo()
    for s in (-1.,1.):
        x=s*3.429
        g.box(x,0.,.114,2.638,5.96,.226,'concrete')
        g.box(x,.831,1.527,2.343,2.953,2.79,'verdigris',b=.157)
        g.rod((x,-.533,1.63),(x,-.892,1.63),1.058,'iron',44)
        g.rod((x,-.867,1.63),(x,-.917,1.63),.953,'shadow',44)
        for j in range(8):
            a=j*TAU/8
            g.rod((x+.13*cos(a),-.938,1.63+.13*sin(a)),(x+.814*cos(a+.166),-.948,1.63+.814*sin(a+.166)),.074,'chrome',8,.144)
        for j in range(15):
            z=(j-7)*.131;dx=sqrt(1.013**2-z*z)
            g.rod((x-dx,-1.11,1.63+z),(x+dx,-1.11,1.63+z),.017,'cold',6)
        g.rod((x,-.938,1.63),(x,-1.169,1.63),.215,'brass',24)
        g.cyl(x,.462,2.791,3.593,.814,'chrome',24)
        g.box(x,.462,3.332,1.719,1.697,.244,'cold')
        for i in range(5):
            z=.535+.381*i
            g.rod((x-s*.37,-2.87,z),(x-s*.37,-.562,z),.093,'cold',9)
            for y in (-2.717,-2.013,-1.235):
                g.rod((x-s*.37,y,z),(x-s*.37,y+.078,z),.133,'brass',10)
        g.box(x-s*.37,-2.966,1.22,1.397,.551,2.11,'iron')
        g.extend(controls(),(x+s*.763,-2.016,0),-.5*pi*s)
    return g
def cellkind(i,n):
    if i==6 and n==1:return 'ЛАБОРАТОРИЯ'
    if i%12==3:return 'ХОД'
    if i%12 in (5,6):return 'ПРИБОРНАЯ'if (i+n)%2 else 'ВЕНТИЛЯЦИЯ'
    if i%12==9:return 'РЕПЕТИЦИИ'
    if (i+2*n)%4==0:return 'КОСТЮМЫ'
    return 'ГРИМЁРНАЯ'
def bay(k):
    g=Geo();da=ALPHA/2
    g.sector(0,83.25,79,87.6,-da,da,.001,.013,'ash'if k not in ('ПРИБОРНАЯ','ВЕНТИЛЯЦИЯ')else 'concrete',6)
    x,y=polar(da,83.25);y+=83.25
    g.slab(x,y,.01,3.88,.232,8.927,'wall',ang=da)
    g.slab(x,y,.01,.961,.297,8.671,'teal',ang=da)
    g.slab(x,y,.95,1.012,.319,8.738,'brass',ang=da)
    if k!='ХОД':
        for r in (79.,87.6):
            ap=math.asin(1.128/r)
            for a,b in ((-da,-ap),(ap,da)):
                for higher,lower,t,mat in [(3.91,.002,.132,'wall'),(.936,.012,.161,'teal'),(1.016,.919,.174,'brass')]:
                    g.sector(0,83.25,r-t,r+t,a,b,lower,higher,mat,4)
            g.sector(0,83.25,r-.131,r+.131,-ap,ap,2.699,3.878,'wall',3)
            for s in (-1.,1.):g.slab(s*1.11,83.25-r,.014,2.752,.135,.38,'walnut')
            g.slab(0.,83.25-r,2.687,2.803,2.352,.368,'walnut')
            if r>83.:
                g.extend(plaque(k,.164,'teal','edge'),(0.,83.25-r-.192,3.126))
            else:g.extend(plaque(k,.164,'teal','edge'),(0.,83.25-r+.192,3.126),pi)
    for i in (-1.,1.):strip(g,0.,i*1.949,3.844,3.791,1.123)
    return g
def quarter(g,n):
    z=LOW+n*DELTA
    g.ring(0,0,z-.333,z,91.981,16.987,'coolfloor',288)
    if n==2:g.ring(0,0,-.354,-.216,91.98,16.984,'concrete',288)
    for r in (75.28,78.713,87.94,91.248):
        g.ring(0,0,z,z+.008,r,.096,'teal',288)
    # Two openings at ±45° for the service stairs to the ground floor.
    for a,b in [(-pi/4+.095,pi/4-.095),(pi/4+.095,TAU-pi/4-.095)]:
        g.sector(0,0,91.743,91.979,a,b,z,z+3.897,'river',round((b-a)*44))
        g.sector(0,0,91.673,91.984,a,b,z,z+1.101,'teal',round((b-a)*44))
    for i in range(48):
        a=i*ALPHA
        if n:
            for j in range(2):
                rail(g,radial(a+(j-1)*ALPHA*.5,75.177,z),radial(a+j*ALPHA*.5,75.177,z),1.106,.972,'iron','brass')
        for r in (77.07,89.773):
            g.rbox(a,r,z+3.515,z+3.878,3.506,1.003,'bronze')
            g.rbox(a,r,z+3.491,z+3.539,3.394,.924,'op')
        H=Frame('H2')
        if n==0:
            g.rbox(a+ALPHA*.5,75.465,LOW,-.35,.483,.559,'cold',b=.037)
            for h in (LOW,-8.4,-4.2):g.rbox(a+ALPHA*.5,75.465,h+.153,h+.274,.543,.603,'brass')
        k=cellkind(i,n);S=H.polar(a,83.25,z,k='H4'if k=='ЛАБОРАТОРИЯ'else 'H3' if k in ('ПРИБОРНАЯ','ВЕНТИЛЯЦИЯ')else 'H2')
        S.use('Пролёт • '+k,lambda:bay(k),'Ограждения')
        S.area((0,0,3.491),(0,0,.323),353,4.781,5.211,PEACH if k=='ГРИМЁРНАЯ'else DAY,'Рабочее поле')
        if k=='ГРИМЁРНАЯ':
            S.use('Четыре платяных шкафа',dresser,'Шкафы',(0,0,.014))
            for q in (-1.,1.):
                for t in range(5):S.use('Гримёрный столик',vanity,'Гримёрные места',(q*4.664,(t-2)*1.492,.014),-q*pi/2)
                if (i+n)%3==0:S.area((q*4.364,0,1.816),(q*.962,0,.939),117,5.913,1.493,WARM,'Свет зеркал')
        if k=='КОСТЮМЫ':
            for q in (-1.,1.):
                for t in (-1.,1.):
                    for x in (1.954,4.017):S.use('Ряд вешалок',rack,'Костюмы',(q*x,t*1.641,.014))
        if k=='РЕПЕТИЦИИ':S.use('Станок и пианино',rehearsal,'Репетиционная',(0,0,.014))
        if k=='ВЕНТИЛЯЦИЯ':S.use('Приточная установка • эскиз',vents,'Вентиляция',(0,0,.014))
        if k=='ПРИБОРНАЯ':
            for q in (-1.,1.):
                for t in range(4):S.use('Шкаф измерителей',controls,'Приборы',(q*4.504,(t-1.5)*1.736,.014),-q*pi/2)
        for r in (77.021,89.633):H.area(radial(a,r,z+3.343),radial(a,r,z+.814),254,3.63,2.171,NEUTRAL,'Кольцевой свет')
        if n==0 and i==1:
            S.view(68,'Огни трюмо',(-.469,-2.981,1.642),(4.662,1.113,1.277),23.713,.018)
            S.view(69,'Баночки и грим',(3.227,.536,1.626),(4.607,.049,1.015),40.174,.044,3.9)
        if n==1 and i==2:S.view(70,'Костюмерная',(-.031,-3.79,1.551),(-.226,1.993,1.077),20.379,.01)
        if n==1 and i==9:S.view(71,'Репетиции',(2.789,-3.355,1.351),(-1.328,1.419,1.114),23.021,.01)
        if n==0 and i==5:S.view(72,'Измерительные шкафы',(2.812,-2.729,1.583),(4.313,.13,1.386),31.11,.013)
        if n==0 and i==6:S.view(73,'Подпольная служба',(0,-3.712,1.624),(-2.673,1.434,1.447),21.024,.035)
        if n==2 and i==3:S.view(74,'За кулисами',(0,4.483,1.71),(6.037,16.379,-1.117),22.613,.036)
def service(q):
    T=Frame('H3',(q*69.52,-69.739,LOW))
    g=Geo()
    for j in range(3):
        z=4.2*j
        if j:
            guarded_floor(g,-11.883,11.883,-9.214,12.187,0,0,z-.026,.42,'coolfloor',2.984)
        else:g.slab(0.,1.486,z-.364,z-.026,23.766,21.4,'coolfloor')
        for t in (0,1):
            s=2*t-1
            T.use('Лестница • подполье',lambda:stair(14,2.57,.0,.15,.3,'cream'),'Подъём',(s*1.38,s*2.10,z+t*2.10),t*pi)
            y=-s*3.345;h=z+2.1*(t+1)
            g.slab(0,y,h-.201,h,5.859,2.498,'coolfloor')
            if t==0:rail(g,(-2.821,y+1.169,h),(2.821,y+1.169,h),1.036)
        for s in (-1.,1.):
            g.slab(s*2.883,0,z,z+4.224,.146,9.318,'pearl')
            strip(g,s*6.03,-2.13,z+3.827,1.511,5.32)
            T.area((s*6.03,-2.13,z+3.417),(s*6.03,-2.13,z+.841),419,4.221,6.131,PEACH,'Лестничный свет')
        strip(g,0.,-6.732,z+3.831,4.231,1.281)
        T.area((0,-6.732,z+3.419),(0,-6.732,z+.688),211,3.615,1.827,DAY,'Свет на площадке')
        T.area((0.,2.995,z+5.676),(0.,2.826,z+2.1),127,2.651,1.337,PEACH,'Свет разворота')
        if j==2:
            g.slab(q*9.411,1.482,12.246,12.482,4.944,21.392,'concrete')
            g.slab(q*.138,-8.093,12.246,12.482,15.911,2.272,'concrete')
            g.slab(q*.138,8.329,12.246,12.482,16.197,7.647,'concrete')
        g.slab(0.,-9.321,z,z+3.942,23.834,.263,'teal')
        g.slab(11.966*q,1.473,z,z+3.946,.288,21.418,'river')
        g.slab(-11.937*q,-5.624,z,z+3.957,.28,7.361,'river')
        g.slab(6.687*q,12.237,z,z+3.952,10.468,.271,'river')
        T.send(plaque('АРТИСТИЧЕСКИЕ',.199),'Вход в артистические','Навигация',(-q*10.775,-4.019,z+1.791),q*pi/2)
    T.send(g,'Лестничный отсек','Подъём')
def build():
    report('H · АРТИСТИЧЕСКИЕ И ТРЮМ')
    pit();g=Geo()
    for n in range(3):quarter(g,n)
    service(-1);service(1)
    Frame('H2').send(g,'Три кольца артистических','Обходы')

