# -*- coding:utf-8 -*-
"""The Constitution lobby and two different side foyers.
All three share drawn-in-place stone, gilded profiles and inset panels.
"""
from joinery import *
from tesserae import tablet
AXES=[('B1',0.,100.1,75.,26.,17.,10),('B2',-pi/2,97.5,52.,20.,16.5,8),('B3',pi/2,97.5,52.,20.,16.5,8)]
def pier(j=0):
    g=Geo();h=16.071 if j==0 else 15.659
    main=['honey','jade','cream'][j];base=['oldred','teal','oldred'][j]
    for z,hh,w,d,key in [(0,.177,3.93,3.122,base),(.167,.116,3.823,3.014,'brass'),(.274,.177,3.797,2.99,'pearl'),
                         (.447,.117,3.679,2.812,'gold'),(.556,.314,3.442,2.721,main)]:
        g.box(0,0,z+hh/2,w,d,hh,key,b=.113,edge=.024)
    g.slab(0,0,.852,h,2.874,2.165,main,b=.204)
    for s in (-1,1):
        g.slab(s*1.409,0,.781,h,.263,1.987,main,b=.038)
        g.slab(s*1.491,0,.755,4.28,.221,1.604,'pearl',b=.033)
        for q in (-1,1):
            x=s*1.269;y=q*1.062
            g.slab(x,y,.812,h,.321,.326,base,b=.051)
            g.slab(x+s*.178,y-q*.001,.818,h,.167,.373,'brass',b=.034)
            g.slab(x-s*.327,y+q*.028,.808,h,.226,.31,'pearl'if j else 'ochre',b=.048)
            g.slab(x-s*.463,y+q*.092,.823,h,.059,.26,'gold',b=.026)
        # Inset plaque. Narrow cast strokes suggest the engraved passages, not a conjectural text.
        g.slab(0,s*1.131,.827,4.658,1.397,.212,'pearl',b=.061)
        for q in (-1,1):
            g.slab(q*.69,s*1.216,.846,4.642,.047,.083,'brass')
        for l in range(9):
            ln=1.02 if l not in(2,3,6,8)else [.97,.81][l%2]
            g.box(0,s*1.246,1.716+l*.129,ln,.031,.047,base)
        for a in range(22):
            t=(a/21)*pi*1.77+.193
            x=.432*sin(t);z=3.634+.526*cos(t)
            g.ball((x,s*1.247,z),(.071,.053,.104),'gold',7,4,rot=(0,t+.364,0))
        g.xz([(x,z+3.635)for x,z in star_shape(5,.353,.157)],s*1.225,s*1.337,'brass')
    for l in range(1,8):
        z=.873+(h-.903)*l/8.
        for s in (-1,1):g.box(s*1.549,0,z,.021,1.831,.026,'bronze')
    for z,d,w,e,m in [(h-.35,.183,3.321,2.614,'gold'),(h-.17,.209,3.547,2.842,main),
                        (h+.028,.225,3.753,3.119,base),(h+.252,.318,3.905,3.252,'pearl')]:
        g.slab(0,0,z,z+d,w,e,m,b=.117)
    return g
def laurel():
    g=Geo()
    # A small rectangular bay of the frieze. Closed bosses and symmetrical foliage.
    g.box(0,0,-.011,2.411,1.166,.134,'pale')
    for s in (-1,1):
        for i in range(7):
            t=i/6;x=s*(.311+t*.774)
            a=.63+s*.9
            for v in (-1,1):
                y=v*(.051+.142*t)
                g.ball((x,y,-.147),(.209,.08,.089),'edge'if i%2 else 'pale',8,4,(0,0,s*v*(.948-t*.634)))
        g.rod((.079*s,0,-.126),(1.124*s,0,-.132),.028,'gold')
    rosette(g,0,0,-.083,.274,8,th=.023)
    return g
def light_and_ornament(F,j,w,d,h,pitch,n):
    code=['oldred','teal','bronze'][j]
    mid=[0.,1.99,2.25][j];length=[13.111,13.64,13.436][j]
    g=Geo()
    g.slab(0,0,h,h+.334,w,d,'pale')
    for i,(off,k,m,dz)in enumerate([(0.,.496,'pearl',.286),(.48,.11,'gold',.174),(.59,.225,'wall',.124),(.8,.083,code,.075)]):
        frame(g,0,mid,h-.341+i*.093,w-.61-2*off,length-2*off,k,dz,m)
    # Slab frames and terrazzo boss centres. The long ceiling is intentionally not a grid.
    nw=3 if j==0 else 4
    for k in range(nw):
        fw=(w-4.25)/nw;cx=(k-(nw-1)*.5)*fw;fd=length-4.199
        frame(g,cx,mid,h-.102,fw-.937,fd,.209,.201,'wall')
        frame(g,cx,mid,h-.12,fw-1.299,fd-.394,.058,.135,'brass')
        if k!=1 or j!=0:
            rosette(g,cx,mid,h-.075,2.311,16,th=.042)
            for x in (-1,1):
                for y in (-1,1):g.ball((cx+x*1.814,mid+1.864*y,h-.134),(.231,.16,.083),'gold',12,5,(0.,0.,-x*y*.761))
            g.prism([(cx+a,mid+b)for a,b in star_shape(5,1.278,.59)],h-.371,h-.182,'gold')
        else:
            g.box(cx,mid,h-.042,fw-1.455,fd-.588,.083,'lit',b=.144)
    count=round((w-3.79)/2.419)
    for sign in (-1,1):
        for i in range(count):
            x=2.415*(i-(count-1)*.5)
            F.use('Лавровый бордюр',laurel,'Плафон и фриз',(x,mid+sign*(length*.5-1.491),h-.023),pi if sign<0 else 0)
    for side in ([-1,1]if not j else [-1]):
        y=side*7.298 if not j else -5.211
        for i,(t,wd,dep,m)in enumerate([(.109,3.335,.473,'pearl'),(.08,3.147,.527,code),
            (.083,2.98,.623,'gold'),(.187,2.789,.766,'pearl'),(.062,2.457,.899,'brass')]):
            g.box(0,y,h-dep,w,wd,t,m)
        for i in range(n):
            x=pitch*(i-(n-1)*.5)
            F.use('Пилон '+['золотой','зелёный','песочный'][j],lambda:pier(j),'Пилоны',(x,y,0),pi if side>0 else 0)
            F.use('Скамья с зелёным сафьяном' if j!=2 else 'Скамья • гранат',
                lambda:sofa('pine'if j!=2 else 'oxhide'),'Диваны',(x,y-side*1.845,.04),pi if side<0 else 0)
        for i in range(n-1):
            x=pitch*(i-(n-2)*.5)
            F.use('Подвесная люстра',crystal,'Осветительная арматура',(x,y+side*3.497,h-.134),0,.883)
            F.area((x,y+side*3.477,h-2.837),(x,y+side*2.661,1.777),473,2.236,2.277,WARM,'Хрусталь')
    for i in range(n-1):
        x=(i-(n-2)*.5)*pitch
        F.area((x,-d*.5+.497,9.724),(x+3.874,3.622,1.891),
            4323 if i%3==0 else 2326,pitch*.653,9.8,DAY,'Дневной свет')
        if i%2==0:F.area((x,-1.23,12.674),(x,1.26,16.95),1398,10.77,7.66,PEACH,'Рассеянный свет • кессоны')
        F.area((x,d*.5-2.36,h-.891),(x,d*.5,11.352),976,5.741,1.918,NEUTRAL,'Смальта')
    # A second, more directed sweep crosses two bays like reflected winter sun.
    for i in (0,1):
        x=(-.241+.341*i)*w
        F.area((x,-d*.5+.731,12.31),(x+10.11,-1.131,.762),1633,3.94,4.193,SAND,'Отражение с набережной')
    F.send(g,'Рельефный фриз • золочение','Плафон и фриз')
def crest_end(j):
    g=Geo()
    for s in (-1,1):
        for i in range(4):
            x=s*(3.31+i*.344)
            g.slab(x,0,0,15.08,.252,.541,'cream'if i%2 else 'brass',b=.042)
        for l in range(16):
            g.box(s*5.181,-.25,2.467+.564*l,1.397 if l%4 else 1.116,.065,.061,'bronze')
    g.box(0,0,8.544,6.879,.702,.316,'honey')
    g.box(0,-.073,8.937,7.281,.735,.184,'brass')
    return g
def grand(j,params):
    k,a,r,w,d,h,n=params
    F=Frame(k).polar(a,r,18)
    pitch=w/n;gapw=4.432 if j else 5.122
    exits=[(i*pitch,gapw,5.958)for i in [-2,0,2]]
    boxroom(F,w,d,h,rear=exits,left=[(0,4.974,8.15)],right=[(0,4.974,8.15)],
            walls=['rose','pearl','cream'][j],base=['oldred','teal','oldred'][j],floor='night' if j==0 else 'coolfloor',rim=['honey','teal','oldred'][j],
            profile=2,ceil=False,omit=(0,))
    g=Geo()
    g.extend(windows(w+.347,h,n-1,'pearl',.438,'day','bronze',1.09,1.388),(0,-d/2-.219,0),pi)
    band=['oldred','teal','ochre'][j]
    # Veined double border and transverse stars in the centre of the floor.
    for sign in (-1,1):
        y=(4.781*sign) if j==0 else (1.739+5.527*sign)
        for i,(off,t,m)in enumerate([(0.,.345,band),(.26,.096,'brass'),(.439,.111,band)]):
            g.slab(0,y+sign*off,-.018,.009+i*.001,w-3.166,t,m)
        P=F.shift(sign*(w*.5-.41),0,0,-sign*pi/2)
        P.use('Акцент на торце '+str(j),lambda:crest_end(j),'Торцевые порталы')
        borrowed(P,'Венок, земной шар и звезда','Знак • торцевой',(0,-.419,11.52),.508,kind='Торцевые порталы',mat='brass',alt='honey')
        for q in (-1,1):
            P.use('Золотое бра',sconce,'Бра',(q*2.933,-.339,4.31),0,1.779)
            P.area((q*3.56,-3.86,7.649),(q*.637,-.278,7.6),437,2.33,4.863,PEACH,'Портал')
        for x in [-2*pitch,0,2*pitch]:
            F.use('Золотое бра',sconce,'Бра',(x+sign*(gapw*.5+.89),d*.5-.234,4.115),0,1.487)
    for i in range(n-1):
        ix=i-(n-2)*.5;x=ix*pitch
        g.slab(x,1.817 if j else 0,-.021,.012,.439,.439,band,ang=pi/4)
        g.slab(x,1.817 if j else 0,-.031,.014,.247,.247,'gold',ang=pi/4)
        if ix not in (-2,0,2):
            F.use('Диван • малахит',sofa,'Диваны',(x,d*.5-.673,0))
            for s in (-1,1):
                F.use('Фикус • центральный',planter,'Кашпо',(x+s*2.336,d*.5-.785,.041),0,1.093)
    # Behind the pier line: one multi-episode composition on a common ground.
    bottom=6.821;top=h-1.168;panelW=w-2.18;mm=n-1
    for z in [bottom-.076,top+.073]:
        g.box(0,d/2-.15,z,panelW+.166,.202,.153,'bronze')
        g.box(0,d/2-.206,z+.071,panelW+.289,.138,.035,'gold')
    g.box(0,d/2-.127,(bottom+top)*.5,panelW,.134,top-bottom,'oldred')
    for i in range(mm):
        x=(i-(mm-1)/2)*panelW/mm
        tablet(F,(x,d/2-.198,(bottom+top)*.5),panelW/mm-.032,top-bottom,j,i)
    F.send(g,'Витражи и врезки','Отделка')
    light_and_ornament(F,j,w,d,h,pitch,n)
    if j==0:
        F.view(12,'Зал Конституции · продольный вид',(-33.012,-2.293,1.683),(12.97,4.077,3.114),22.722,.137)
        F.view(13,'Полированный камень',(31.716,-3.477,1.722),(-7.24,6.198,4.364),24.82,.116)
        F.view(14,'Через галерею',(-2.235,11.811,1.685),(3.442,-11.965,6.841),23.171,.072)
        F.view(15,'Тема панно',(-.364,4.109,9.617),(-1.394,12.742,10.561),26.336,.018)
    if j==1:
        F.view(16,'Речное фойе · процессия',(-22.334,-2.444,1.581),(12.11,2.044,4.617),19.915,.167)
        F.view(17,'Эпизоды в смальте',(12.81,-1.095,5.338),(.534,9.51,8.316),24.997,.092)
    if j==2:F.view(18,'Со стороны Волхонки',(22.453,3.642,1.71),(-15.93,.551,4.612),19.82,.195)

def link(j,params):
    k,a,r,w,d,h,n=params;pitch=w/n
    start=r-.5*d-.32;end=72.354
    F=Frame('B4').polar(a,(start+end)/2,18);depth=start-end
    high=13.37 if j else 13.994
    g=paved(w+.151,depth+.116,'coolfloor','oldred' if not j else 'teal')
    # Portals behind the main lobby, and end doors to the escalator landings.
    g.extend(wall(w,high,[(0,7.37,12.19)],'pearl','teal',.333,2),(0,depth/2+.085,0))
    for sign in (-1,1):
        g.extend(wall(depth,high,[(0,5.61,6.277)],'pearl','teal',.331,2),(sign*(w/2+.161),0,0),-sign*pi/2)
        for q in (-1,1):
            x=sign*pitch*(1.07+q*.487)
            g.slab(x,depth*.5-.837,0,.612,2.1,1.697,'teal',b=.179)
            g.slab(x,depth*.5-.837,.598,.722,2.166,1.747,'gold',b=.146)
            new_statue(F,'read'if q>0 else 'walk',j*14+int(sign*3+q),(x,depth/2-.785,.704),2.67,sign*-.311)
    for i in range(n):
        x=(i-(n-1)*.5)*pitch
        F.use('Колонна • галерея '+str(j),lambda:drum(high,.753,'honey' if j==0 else 'white'), 'Колоннада',(x,-depth*.194,0))
    for i in range(n-1):
        x=(i-(n-2)*.5)*pitch
        strip(g,x,0,high,pitch*.716,depth*.643)
        for q in (-1,1):g.slab(x+q*pitch*.359,0,high-.253,high-.121,.135,depth*.654,'brass')
        F.area((x,.154,high-.336),(x,.86,.606),1167,5.232,6.767,PEACH,'Свет в галерее')
    g.slab(0,0,high,high+.291,w+.15,depth+.175,'pearl')
    F.send(g,'Связь с кулуаром • '+k,'Галереи')
    if not j:F.view(19,'Галерея за пилонами',(29.159,1.291,1.662),(-9.856,-.421,4.68),22.097,.137)
def build():
    report('B · ФОЙЕ')
    for j,p in enumerate(AXES):grand(j,p);link(j,p)

