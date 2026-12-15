# -*- coding:utf-8 -*-
"""Ancillary vignettes after the functional programme. Original period
details, not copies of recovered equipment drawings."""
from joinery import *
from signs import inscription,plaque
def issue():
    g=Geo()
    g.slab(.0,0.,0.,.059,.339,.264,'ppr',b=.01)
    for z in range(4):g.box(.0,-.132,.012+z*.011,.321,.001,.001,'ink')
    for j in range(5):
        x=(j-2)*.0621
        for t in range(8):g.box(x,-.095+.017*t,.0597,.0491+.0044*cos(4.34*j+1.7*t),.0029,.0014,'ink')
    g.box(0.,.072,.0596,.279,.003,.0016,'wine')
    for j in range(7):g.box((j-3)*.034,.091,.06,.027,.022,.002,'wine')
    return g
def kiosk():
    F=Frame('G4',(-28.711,-92.73,9.),pi/2)
    g=Geo()
    # Two bookcases around a simple timber counter. An open aisle remains at +X.
    g.slab(0.,.247,.0,.113,6.689,3.779,'teal',b=.169)
    for s in (-1.,1.):
        for q in (-1.,1.):
            x=s*3.147;y=q*1.458+.171
            g.slab(x,y,.109,3.788,.171,.171,'walnut',b=.039)
            for z in (.318,1.181,3.216):g.slab(x,y,z,z+.069,.227,.227,'brass',b=.053)
    for i in range(2):
        y=1.596 if i==0 else -1.253
        g.slab(0.,y,.098,1.076,6.301,.653,'walnut',b=.054)
        g.slab(0.,y,1.068,1.161,6.518,.766,'honey',b=.081)
        for k in range(5):
            x=(k-2)*1.21
            g.slab(x,y-.326,.334,.977,1.139,.063,'brass')
            g.slab(x,y-.361,.369,.941,1.046,.039,'teal')
            g.slab(x,y-.391,.423,.892,.871,.032,'walnut')
    g.slab(0.,1.877,1.087,3.625,6.244,.146,'oak')
    for t in range(5):
        h=1.145+t*.447
        g.slab(0.,1.554,h,h+.041,6.214,.511,'walnut')
        g.slab(0.,1.311,h,h+.033,6.236,.041,'brass')
        for i in range(24):
            x=(i-11.5)*.241;col=['wine','ochre','navy','pine','oldred','iron','velvet','edge'][(t*7+i*13)%8]
            g.slab(x,1.607,h+.043,h+.384-.025*cos(i*6.61),.203,.157,col)
            g.slab(x,1.525,h+.267,h+.314,.181,.012,'ppr')
            g.slab(x,1.524,h+.11,h+.129,.178,.011,'gold')
    for k in range(7):
        x=(k-3)*.546
        for j in range(3):
            g.extend(issue(),(x-.74+.051*cos(k+4*j),-1.388,1.161+.059*j),.073*sin(k*4.423+j*.6))
    for p_ in range(5):
        h=1.171+p_*.055
        g.box(1.633,-1.347,h,.291,.366,.044,'ppr',.129)
        g.box(1.633,-1.347,h+.024,.293,.368,.011,'wine'if p_%2 else 'navy',.129)
    g.slab(0.,.217,3.201,3.574,6.621,3.449,'teal',b=.122)
    g.slab(0.,.217,3.563,3.642,6.741,3.514,'gold',b=.127)
    g.slab(0.,.217,3.626,3.813,6.894,3.711,'walnut',b=.139)
    g.slab(0.,.217,3.814,3.891,6.974,3.793,'brass',b=.162)
    inscription(g,'КНИГИ     ГАЗЕТЫ',(0.,-1.517,3.241),.262,'edge')
    g.slab(0.,-.293,3.117,3.209,5.972,1.219,'op',b=.107)
    F.use('Настольная лампа',lamp,'Свет',(2.469,-1.287,1.166))
    F.use('Кресло совещаний',lambda:chair('desk'),'Продавец',(1.539,-.155,.116),pi)
    F.area((0.,-.386,3.019),(0.,.567,1.341),159,4.664,1.273,PEACH,'Под навесом')
    F.area((-2.536,-3.11,4.234),(-.774,-1.504,1.638),199,3.711,1.23,WARM,'Периодика')
    F.send(g,'Печатное слово','Торговая точка')
    F.view(90,'Газетный киоск',(-4.274,-6.853,1.413),(.04,.043,1.919),25.468,.041)
    F.view(91,'Первые полосы',(2.716,-2.927,1.948),(.451,-1.365,1.272),39.31,.018,5.622)
def dispatch():
    F=Frame('G3',(66.225,-63.158,0.))
    # Pneumatic post was specified. Neither route nor exact machine form is known.
    W=F.shift(-9.717,-6.693,0.,pi/2);g=Geo()
    g.slab(0.,-.157,0,1.022,4.693,.742,'oak',b=.083)
    g.slab(0.,-.184,1.014,1.139,4.738,.867,'coolfloor',b=.087)
    g.slab(0.,.067,1.128,2.716,4.627,.165,'walnut')
    for i in range(5):
        x=(i-2)*.847
        g.cyl(x,-.14,1.421,6.608,.124,'chrome',20)
        for h in (1.397,1.882,2.529,4.288,6.345):
            g.ring(x,-.14,h,h+.107,.152,.049,'brass',20)
        g.slab(x,-.151,1.264,1.911,.476,.458,'iron',b=.04)
        g.rod((x,-.33,1.593),(x,-.492,1.593),.179,'brass',24)
        g.rod((x,-.481,1.593),(x,-.522,1.593),.154,'ink',24)
        g.rod((x,-.513,1.593),(x,-.541,1.593),.129,'river',24)
        g.rod((x+.097,-.55,1.599),(x+.229,-.564,1.599),.019,'gold',10)
        g.ball((x+.222,-.569,1.599),.038,'walnut',9,5)
        g.slab(x,-.381,2.019,2.217,.411,.041,'cream')
        inscription(g,'0'+str(i+1),(x,-.411,2.058),.116,'ink')
        g.rod((x-.154,-.344,1.84),(x-.154,-.408,1.84),.029,'lampgreen'if i==1 else 'redgem',9)
    g.extend(plaque('ПНЕВМОПОЧТА',.177,'teal','edge'),(.0,-.351,2.652))
    W.send(g,'Пневматическая почта','Связь')
    W.area((.911,-3.819,3.807),(.0,-.231,1.385),311,3.759,1.91,PEACH,'Пневмопочта')
    W.view(92,'Почтовая станция',(2.962,-4.117,1.881),(-.34,-.252,1.911),31.512,.042)
def meter(k=0):
    g=Geo()
    g.box(.0,.0,.184,.387,.234,.368,'ink',b=.033,edge=.012)
    g.box(.0,-.116,.184,.362,.068,.342,'brass',b=.025)
    g.box(.0,-.146,.184,.346,.031,.319,'iron',b=.022)
    g.rod((0.,-.161,.201),(0.,-.183,.201),.134,'chrome',40)
    g.rod((0.,-.178,.201),(0.,-.185,.201),.123,'edge',40)
    for i in range(21):
        a=(i+2)*pi/24
        r=.078 if i%5==0 else .094
        g.rod((r*cos(a),-.188,.2+r*sin(a)),(.108*cos(a),-.188,.20+.108*sin(a)),.0018,'ink',6)
    a=(.917,2.318,1.415,.778)[k]
    g.rod((0.,-.191,.174),(.106*cos(a),-.191,.174+.106*sin(a)),.0024,'wine',7)
    g.rod((0.,-.19,.174),(0.,-.195,.174),.011,'ink',9)
    inscription(g,'А' if k%2==0 else 'В',(0.,-.188,.115),.031,'ink')
    for q in (-1,1):
        g.rod((q*.137,-.151,.059),(q*.137,-.191,.059),.018,'bronze',12)
        g.rod((q*.137,-.189,.059),(q*.137,-.207,.059),.016,'wine'if q<0 else 'ink',12)
        g.box(q*.117,0.,.014,.082,.262,.028,'bronze',b=.012)
    return g
def laboratory():
    F=Frame('H4').polar(pi/4,83.25,-8.4)
    for q in (1.,-1.):
        P=F.shift(q*3.06,.0,.016,-q*pi/2)
        g=Geo()
        g.slab(0.,0.,.774,.887,6.241,1.349,'oak',b=.067)
        g.slab(0.,0.,.887,.928,6.277,1.373,'pine',b=.066)
        for x in (-2.806,.0,2.806):
            g.slab(x,.118,.0,.798,.536,1.001,'walnut',b=.047)
            for k in range(3):
                g.box(x,-.41,.188+k*.224,.461,.084,.187,'oak')
                g.box(x,-.452,.198+k*.224,.182,.023,.039,'brass')
        for i in range(4):P.use('Измерительный прибор %02d'%(i+1),lambda:meter(i),'Шкалы',((i-1.5)*.531,.072,.928),.102*cos(i))
        for i in range(3):
            x=(i-1.5)*.531
            g.pipe([(x+.139,-.126,.987),(x+.129,-.223,.973),(x+.151,-.306,.944),
                (x+.252,-.315,.942),(x+.356,-.274,.946),(x+.402,-.214,.984),
                (x+.409,-.129,.987)],[.0053]*7,'wine' if i%2 else 'ink',7,True)
        writing(g,1.392,-.25,.931,1)
        for i in range(4):
            x=-2.621+i*.354
            g.cyl(x,.0,.927,.973,.144,'bronze',20)
            g.cyl(x,.0,.97,1.152,.064,'ink',12,.044)
            g.ball((x,.0,1.197),.074,'op' if i==1 else 'gem',16,8)
            g.ring(x,.0,1.094,1.113,.068,.024,'brass',14)
        P.use('Настольная лампа',lamp,'Свет',(2.547,.067,.927))
        P.use('Настольная лампа',lamp,'Свет',(-1.347,.281,.927))
        P.area((-.936,-.782,2.273),(.0,.0,1.081),64,2.397,.741,PEACH,'Шкалы')
        for x in (-1.729,1.72):
            g.cyl(x,-1.241,.026,.118,.217,'bronze',12)
            g.cyl(x,-1.241,.071,.611,.084,'chrome',10)
            g.cyl(x,-1.241,.579,.667,.281,'oak',20)
        P.send(g,'Измерительный стол','Лаборатория')
        if q>0:
            P.view(93,'Измерительная станция',(-3.557,-2.667,1.713),(.816,.0,1.374),24.489,.066)
            P.view(94,'Шкалы',(-1.243,-1.491,1.346),(-.228,-.113,1.128),48.638,.023,5.976)
def terrace():
    # Walking study of a documented use. This deck's elevation +74.641 and
    # contour follow v1.3. The stair and its opening are not in those drawings.
    from tower import AZ
    F=Frame('K2').polar(AZ,0.)
    Z=74.641;N=38;run=.293
    x=4.836;left=x-1.752;right=x+1.752
    near=88.896;end=near+run*N
    g=Geo()
    g.slab(x,-88.36,68.69,69.,3.672,1.411,'coolfloor')
    g.extend(stair(N,3.197,0.,(Z-69.)/N,run,'river'),(x,-near,69.),pi)
    for q in (-1.,1.):
        u=x+q*1.823
        g.slab(u,-94.,68.82,Z,.232,12.137,'pearl')
        g.slab(u,-94.441,Z,Z+.227,.371,end-near+.367,'teal')
        rail(g,(u,-near,Z+.217),(u,-end,Z+.217),.937,.836,'bronze','brass')
    g.slab(x,-100.146,68.888,Z,3.769,.224,'teal')
    g.slab(x,-near+.09,Z,Z+.227,3.736,.293,'teal')
    rail(g,(left,-near+.091,Z+.212),(right,-near+.091,Z+.212),.937,.871,'bronze','brass')
    F.send(plaque('ТЕРРАСА',.231,'teal','edge'),'Терраса','Навигация',(4.713,-87.711,72.968),pi)
    F.area((4.737,-90.593,75.987),(4.836,-90.476,69.284),893,2.527,5.821,DAY,'В проёме')
    # Square annulus. Interpolate the two perimeters separately so that the
    # opening is rectangular and each small paving unit is a solid shell.
    r0=76.323
    def outer(t):
        return 88.150/max(abs(sin(AZ+t)),abs(cos(AZ+t)))
    def plane(u):
        return (88.150-u*cos(AZ))/sin(AZ)
    a0=math.atan2(right,plane(right));a1=TAU+math.atan2(left,plane(left))
    i0=math.asin(right/r0);i1=TAU+math.asin(left/r0)
    seq=sorted([a0+(a1-a0)*j/252 for j in range(253)]+[tau for k in range(7)if a0<(tau:=pi/4+k*pi/2-AZ)<a1])
    for s,t in zip(seq,seq[1:]):
        u=mix(i0,i1,(s-a0)/(a1-a0));v=mix(i0,i1,(t-a0)/(a1-a0))
        g.prism([polar(u,r0),polar(s,outer(s)),polar(t,outer(t)),polar(v,r0)],74.286,Z,'track')
    g.prism([(left,-plane(left)),(right,-plane(right)),(right,-end),(left,-end)],74.284,Z,'track')
    g.prism([(left,-near),(right,-near),(right,-sqrt(r0*r0-right*right)),(left,-sqrt(r0*r0-left*left))],74.284,Z,'track')
    F.send(g,'Проём в уступе','Лестница')
    F.area((-11.683,-93.87,113.507),(7.541,-80.225,78.291),143921,22.56,24.51,(1.,.907,.761),'Открытый дневной свет')
    # A limited study of the nearby exterior. No new exterior scene,
    # no linking and no modification of the original asset.
    A=Frame('K2')
    g=Geo()
    for m,lo,hi,r,t in [('pearl',Z-.065,95.187,76.473,.491),('river',95.178,95.653,77.52,18.22),
        ('track',95.65,95.71,76.717,16.37),('river',95.65,96.14,77.38,.471),
        ('ivfloor',89.078,89.266,76.774,.852),('teal',74.64,75.66,76.891,1.36),
        ('pearl',75.66,75.912,77.137,1.15),('pearl',134.95,135.07,65.018,27.067)]:
        g.ring(0,0,lo,hi,r,t,m,144)
    for k in range(4):
        a=k*pi/2
        g.rbox(a,87.956,Z-.055,75.179,176.217,.503,'river',b=.071)
        g.rbox(a,87.956,75.163,75.234,176.293,.616,'white',b=.066)
        rail(g,radial(a,87.925,75.234,-87.887),radial(a,87.925,75.234,87.887),.63,1.911,'cold','chrome')
        a+=pi/4
        for dist,w,top in [(72.71,23.227,92.777),(77.836,17.981,95.745),(80.366,12.27,95.253)]:
            g.rbox(a,dist,74.612,top,w,7.87,'pearl',b=.175)
    A.send(g,'Непосредственный контекст','Завершение основания')
    h=0
    for ob in ORIGINAL.objects:
        if ob.type!='MESH'or not ob.name.startswith(('Световой проём ','Ребро 1 • ось ','Витраж 1 • сектор ',
            'Лопатка 1 • ','Ребро 2 • ось ','Витраж 2 • сектор ','Лопатка 2 • ')):continue
        if ob.matrix_world.translation.z<72.:continue
        key='Проём террасы • '+ob.data.name
        def make():
            m=ob.data.copy();m.name=public('ИН· '+key)
            for j,u in enumerate(list(m.materials)):
                k=u.get('material_ID','')
                m.materials[j]=materials['skyline'if 'glass'in k or 'glaz'in k else 'chrome'if k in ('steel','lead')else 'river'if k in ('face','shale')else 'pearl']
            return m
        out=A.link(getmesh(key,make),'Слепок • '+ob.name,'Вид с террасы')
        out.matrix_world=ob.matrix_world.copy();out['Имя оригинала']=ob.name;h+=1
    report('K · УСТУП • слепки',h)
    F.view(95,'Снаружи лестницы',(6.932,-104.577,76.594),(4.821,-88.523,76.121),27.126,.032)
    F.view(96,'Обратная перспектива',(21.722,-113.844,76.507),(3.223,-80.071,91.808),21.774,.028)
def build():
    report('K • ТЕРРАСА, ЛАБОРАТОРИЯ, ПЕЧАТЬ')
    kiosk();dispatch();laboratory();terrace()
    import plaster
    plaster.build()

