# -*- coding:utf-8 -*-
"""Great Hall. The capacity and three levels are explicit; the row pitch is an inference.
The lower portals surrender the first ten rows either side of each principal axis.
"""
from furnish import *
from tesserae import tablet
from layout import ARC,STEP,band,open_vom,gap,GATE,main_plan

def seats():
    layout=main_plan()
    F=Frame('A1')
    for key,rows in layout.items():
        if key.startswith('R'):
            F.field('Кресло • эмаль и кожа',chair,'Сектора',rows,'Большой','Сектор '+key[1:]+' · '+str(len(rows))+' мест')
        if key.startswith('P'):
            Frame('A2').field('Кресло • эмаль и кожа',chair,'Кресла партера',rows,'Большой',
                'Съёмные ряды • '+('полукруг'if key=='P1' else 'прямые'))
        if key=='T':
            Frame('A3').field('Кресло • президиум',lambda:chair('pre'),'Места президиума',rows,'Большой','Президиум • '+str(len(rows)))
    for j in range(-14,14):
        base=Geo()
        for i in range(50):
            lo,hi,h=band(i)
            a=j*ARC+math.asin((gap(i,j)-.015)/lo)
            b=(j+1)*ARC-math.asin((gap(i,j+1)-.015)/lo)
            base.sector(0,0,lo,hi,a,b,h-.447,h,'oak',4)
            base.sector(0,0,lo-.007,hi+.005,a,b,h-.053,h,'wine' if j in (-14,13)else 'navy',4)
            base.sector(0,0,lo-.011,lo+.056,a,b,h-.091,h-.052,'bronze',4)
            # Side cheeks close the narrow radial wedge between the walk and the raked row.
            for t,sgn in [(j,1),(j+1,-1)]:
                w=gap(i,t);edge=.509 if (w<1)else 1.582
                t0=t*ARC;rt=lo-.016;rb=hi+.014
                outer=[polar(t0,rr,sgn*(edge+off)) for rr,off in [(rt,-.052),(rt,.075),(rb,.191),(rb,-.052)]]
                base.prism(outer,h-.454,h-.003,'oak')
        F.send(base,'Подиум • %02d'%(j+15),'Сектора / камень')
    for j in range(-14,15):
        a=j*ARC;g=Geo()
        for i in range(50):
            if j in GATE and open_vom(i):continue
            lo,hi,h=band(i)
            for t in (0,1):
                y=-lo-STEP*(t+.5)*.5
                q=h-.18*(1-t)
                g.slab(0,y,q-.547,q,1.014,STEP*.5+.018,'cream')
                g.slab(0,y+.139,q-.054,q+.002,.936,.058,'brass')
            if i%4==3:
                for sign in (-1,1):
                    g.box(sign*.453,-lo+.009,h-.258,.065,.062,.06,'lit')
        F.send(g,'Радиальная лестница %02d'%(j+15),'Проходы',a=a)
    g=Geo()
    g.sector(0,0,39.62,41.46,-14*ARC-.013,14*ARC+.013,8.53,9.,'ivfloor',224)
    for r in (39.81,41.22):g.sector(0,0,r-.054,r+.054,-14*ARC,14*ARC,8.992,9.009,'bronze',196)
    F.send(g,'Средний обход +9','Проходы')
    g=Geo();g.cyl(0,0,-.571,0.,20.997,'ash',224)
    for i in range(32):
        a=i*ARC
        g.rbox(a,10.57,-.016,.006,.022,20.74,'walnut')
    for r,m,width in [(20.99,'brass',.109),(20.37,'walnut',.044),(13.46,'oak',.023),(2.45,'brass',.033)]:
        g.ring(0,0,-.012,.009,r,width,m,176)
    g.ring(0,0,-1.3,.0,21.257,.25,'bronze',196)
    g.ring(0,0,-.38,-.153,64.991,44.063,'pearl',256)
    g.prism(star_shape(8,1.9,.883),-.021,.009,'walnut')
    Frame('A2').send(g,'Крышка арены • Ø42 м','Подъёмная площадка')
    F.view(1,'Амфитеатр · под тремя поясами',(1.037,-51.59,18.285),(0,24.61,24.5),17.9,.036)
    F.view(2,'Трибуна с места участника',(-8.3,-8.96,1.86),(.25,37.2,9.74),28.536,.073)
    F.view(3,'Масштаб чаши',(47.71,-26.3,17.98),(1.8,12.7,6.7),18.4,.012)
    Frame('A2').view(99,'С высоты подвесного свода',(.001,-.032,91.344),(0.,0.,.097),11.935,.0)
    Frame('A4').view(100,'Граница зала',(-59.48,-10.422,19.676),(2.234,-18.389,32.7),11.848,.083)
    F.view(4,'Деталь · воздух в кресле',(-1.041,-47.835,13.84),(-1.645,-46.715,12.78),35,0,4.5)

def lower_access():
    for j in (-8,0,8):
        a=j*ARC
        F=Frame('A6',(0,0,0),a)
        for k in range(2):
            floor=9*k;end=21. if not k else 41.4
            start=64.734;endWall=end+7.4
            g=Geo()
            g.slab(0,-(start+end)*.5,floor-.43,floor,5.66,start-end,'ivfloor')
            for sign in [-1,1]:
                g.box(sign*2.71,-(start+endWall)*.5,floor+1.71,.33,start-endWall,3.43,'cream')
                g.box(sign*2.516,-(start+endWall)*.5,floor+.46,.083,start-endWall,.916,'teal')
                g.box(sign*2.456,-(start+endWall)*.5,floor+.962,.113,start-endWall,.086,'gold')
                g.box(sign*2.18,-(start+endWall)*.5,floor-.006,.115,start-endWall,.02,'teal')
                # The open end is a broad aisle cut through the radial tier.
                g.slab(sign*1.445,-(endWall+end)*.5,floor-.43,floor+.985,.181,endWall-end,'pearl')
                g.slab(sign*1.445,-(endWall+end)*.5,floor+.972,floor+1.047,.207,endWall-end,'brass')
                g.box(sign*2.068,-endWall-.14,floor+1.647,1.03,.402,3.30,'pearl',b=.11)
            g.slab(0,-(start+endWall)*.5,floor+3.22,floor+3.52,5.49,start-endWall,'wall')
            n=8 if not k else 5
            for u in range(n):
                r=mix(endWall+.12,start-.18,(u+.5)/n)
                g.box(0,-r,floor+3.19,5.33,.44,.259,'plinth')
                for sign in (-1,1):g.box(sign*2.439,-r,floor+1.66,.157,.394,3.211,'pearl')
                g.box(0,-r,floor+3.048,1.72,.272,.04,'tube')
                if u%2==0:F.area((0,-r,floor+3.021),(0,-r,floor),128,1.86,1.14,WARM,'Выход • плафон')
            F.send(g,'В зал · %d м'%floor,'Радиальные проходы')
            if j==0 and k==0:F.view(5,'Выход в нижний партер',(.19,-32.49,1.57),(-.7,-18.8,2.17),20)
    # Covered corridors accessible above and below the gallery.
    for h in [0,9]:
        g=Geo()
        g.ring(0,0,h-.38,h,72.62,8.34,'coolfloor',192)
        g.ring(0,0,h+6.66,h+7.024,72.61,8.23,'wall',192)
        for i in range(32):
            a=(i+.5)*ARC
            for r in [64.38,72.39]:g.rbox(a,r,h,h+6.77,1.219,.491,'pearl',b=.093)
            a=i*ARC
            if i in [0,8,24]:
                for sign in (-1,1):
                    for r in (64.21,72.33):g.sector(0,0,r,r+.307,a+sign*.048,a+sign*ARC*.506,h,h+6.74,'cream',3)
                for r in (64.21,72.33):g.sector(0,0,r,r+.307,a-.05,a+.05,h+5.22,h+6.8,'pearl',4)
            else:
                g.sector(0,0,64.185,64.531,a-ARC*.504,a+ARC*.504,h,h+6.803,'cream',5)
                g.sector(0,0,72.27,72.61,a-ARC*.508,a+ARC*.508,h,h+6.806,'bluewall',5)
            g.rbox(i*ARC,68.56,h+6.57,h+6.703,3.2,1.1,'op')
        Frame('A6').send(g,'Обход под кулуаром · +%d'%h,'Уровни стилобата')
def pylon():
    """Compound fluted pale stone, the large solid of the model broken into verticals."""
    g=Geo()
    for z,t,w,d,m in [(0,.374,4.28,4.78,'teal'),(.368,.114,4.306,4.805,'brass'),
        (.473,.942,4.072,4.594,'rose'),(1.399,.13,4.207,4.68,'pale'),
        (1.52,.186,3.996,4.451,'pearl'),(18.393,.33,3.973,4.507,'white'),
        (18.719,.173,4.116,4.701,'gold'),(18.889,.092,4.356,4.929,'bronze'),
        (18.98,.423,4.593,5.025,'pearl'),(19.394,.47,4.851,5.245,'rose')]:
        g.box(0,0,z+t/2,w,d,t,m,b=.192,edge=.025)
    g.slab(0,0,1.52,18.68,3.751,4.106,'rose',b=.325)
    for a in (0,pi):
        for j in (-1,0,1):
            g.rbox(a,2.05,1.63,18.473,1.055,.416,'pearl',dx=j*1.124,b=.112)
            for t in (-1,1):g.rbox(a,2.22,1.72,18.463,.073,.117,'white',dx=j*1.124+t*.397,b=.027)
        for j in (-1,1):
            g.rbox(a,2.078,1.698,18.473,.055,.09,'bronze',dx=j*.556)
        for j in (-1,0,1):
            g.rbox(a+pi/2,1.828,1.633,18.49,1.165,.244,'pearl',dx=j*1.226,b=.086)
    return g
def promenade():
    F=Frame('A4',(0,0,18))
    g=Geo()
    for h,dz,r,w,k in [(-.721,.721,72.496,12.661,'ivfloor'),(-.019,.028,61.437,.38,'teal'),
       (-.019,.031,61.609,.044,'brass'),(-.023,.034,67.718,.151,'oldred'),(-.024,.034,68.114,.056,'brass'),
       (-.023,.034,70.917,.151,'oldred'),(-.024,.034,71.284,.237,'teal'),
       (19.787,.74,72.62,12.119,'pearl'),(19.668,.391,61.671,.826,'rose'),
       (19.606,.147,61.322,.164,'gold'),(20.431,.378,65.186,5.074,'pearl'),
       (20.777,.128,62.064,2.183,'brass'),(20.9,.323,64.78,4.514,'white'),
       (21.159,1.451,65.473,4.425,'rose'),(22.56,.621,65.449,4.489,'pearl'),
       (23.,1.228,65.46,5.027,'white'),(23.15,.16,61.248,.388,'lit')]:
        g.ring(0,0,h,h+dz,r,w,k,224)
    F.send(g,'Кольцо и карниз','Камень')
    for j in range(32):
        a=j*ARC;P=F.polar(a,0)
        P.use('Составной пилон 1:32',pylon,'Тридцать две опоры',radial(ARC*.5,64.42),ARC*.5,n='Пилон %02d'%(j+1))
        g=Geo()
        # Alternating interstitial lintel and wide opening on each quarter axis.
        if j%4==0 or j==11:
            for side_ in [-1,1]:
                g.sector(0,0,72.24,72.82,side_*.052,side_*ARC*.501,0,19.84,'pearl',3)
                g.slab(side_*3.924,-72.217,0,12.69,.54,1.052,'rose',b=.124)
                g.slab(side_*3.518,-72.179,0,12.54,.131,.682,'brass')
            g.sector(0,0,72.222,72.81,-.054,.054,12.46,19.84,'pearl',4)
            g.box(0,-72.121,12.541,8.361,.663,.213,'gold')
        else:
            g.sector(0,0,72.24,72.82,-ARC*.504,ARC*.504,0,19.87,'cream',5)
            g.sector(0,0,71.972,72.299,-ARC*.504,ARC*.504,0,1.71,'teal',5)
            g.sector(0,0,71.936,72.252,-ARC*.504,ARC*.504,1.696,1.823,'gold',5)
            for sign in [-1,1]:
                x=sign*5.892
                g.box(x,-71.74,9.914,.197,.151,13.109,'bronze')
                P.use('Бра • бронза',sconce,'Бра',(x,-71.529,3.778),pi,1.41)
            for z in [3.554,16.273]:g.box(0,-71.752,z,11.971,.199,.125,'brass')
            g.box(0,-71.921,9.929,11.796,.214,12.851,'velvet')
            tablet(P,(0,-71.769,9.944),10.466,8.279,2 if j%3 else 0,j%6,pi,'Гобелены')
            for a0 in [-1,1]:
                g.box(0,-71.758,9.933+4.315*a0,10.857,.115,.084,'brass')
                g.box(5.36*a0,-71.749,9.933,.086,.115,8.676,'brass')
            # Woven borders.
            for s in (-1,1):
                for h in [-1,1]:
                    for k in range(4):g.box(s*(5.51-.112*k),-71.791,9.9+h*(5.59-k*.077),.621,.021,.053,'gold')
            P.use('Диван • малахит',sofa,'Скамьи',(0,-71.26,0),pi,1.153)
        for k in range(3):
            x=(k-1)*3.844
            g.box(x,-68.99,19.66,3.748,4.304,.32,'plinth',b=.108)
            g.box(x,-68.99,19.487,3.276,3.86,.093,'bronze',b=.12)
            g.box(x,-68.99,19.419,3.044,3.581,.107,'op',b=.093)
        if j%4!=0 and j!=11:
            for k in [-1,1]:
                g.box(k*5.13,-64.251,.72,2.009,.196,1.44,'pearl',b=.044)
                g.box(k*5.13,-64.251,1.48,2.079,.238,.118,'brass')
        P.send(g,'Пролёт %02d'%(j+1),'Променуар')
        P.area((0,-68.747,19.265),(0,-70.259,2.42),554,8.83,3.146,PEACH,'Свет кулуара')
        if j%2==0:P.area((0,-57.15,21.91),(0,-66.24,9.69),554,7.1,2.51,WARM,'Свет на мраморе')
    F.view(6,'Между залом и стеной',(-18.1,-66.88,1.69),(2.86,-69.117,3.99),21,.16)
    F.view(7,'Открытый кулуар',(63.5,-.251,1.73),(38.24,15.2,4.65),19.6,.08)


def lectern():
    g=Geo()
    for z,h,w,d,m in ((0,.084,1.42,.778,'oldred'),(.08,.061,1.243,.663,'brass'),
        (.138,.775,1.149,.511,'oldred'),(.907,.078,1.451,.733,'gold'),(.98,.107,1.61,.806,'oak')):
        g.slab(0,0,z,z+h,w,d,m,b=.057,edge=.014)
    for x in (-.418,.418):g.slab(x,-.273,.133,.939,.062,.057,'gold')
    g.xz([(x,z+.54) for x,z in star_shape(5,.211,.095)],-.295,-.252,'brass')
    g.box(.173,-.002,1.095,.259,.336,.017,'ppr',-.122)
    for j in range(6):g.box(.166,-.089+.025*j,1.104,.172,.003,.002,'ink',-.122)
    return g

def dais():
    F=Frame('A3');g=Geo()
    for s in (-1,1):
        for j in range(8):
            rear=23.85+j*3.62
            left=4.558+j*.955
            for i in range(3):
                y0=rear-.513+i*1.027;y1=y0+1.027
                z=1.44+1.8*j+.36*i
                xy=[(s*left,y0),(s*(y0*.4142-.467),y0),(s*(y1*.4142-.467),y1),(s*left,y1)]
                g.prism(xy,-.29,z,'rose')
                g.prism(xy,z-.06,z+.007,'oldred')
                g.slab(s*(left+y0*.4142-.467)/2,y0-.024,z-.092,z-.029,y0*.4142-.415-left,.089,'brass')
                for l in (0,1):
                    yy=y0+.257+.5135*l
                    zz=z-(1-l)*.18
                    g.slab(s*(left-.539),yy,-.264,zz,1.106,.535,'pearl')
                    g.slab(s*(left-.539),yy-.197,zz-.047,zz+.003,.96,.063,'brass')
            if j<7:
                lo=y1;hi=lo+.539
                g.slab(s*((hi*.4142-.46+left)/2-.63),lo+.269,-.24,z+.19,hi*.4142-.46-left+1.273,.56,'rose')
                # Gap is a local change between terraces, not a second radial aisle.
                for t in range(3):
                    g.slab(s*(left+.422),hi+.23+t*.33,z+.097,z+.36+.18*t,.937,.34,'pearl')
                g.slab(s*(left-1.282),lo+1.464,-.197,z+1.047,.329,2.919,'oldred')
                g.slab(s*(left-1.282),lo+1.464,z+1.,z+1.119,.389,2.925,'gold')
            else:
                g.slab(s*12.28,53.52,-.33,15.84,14.99,2.77,'pearl')
    F.send(g,'Восемь террас','Каскад');g=Geo()
    g.sector(0,0,21.05,59.92,pi-pi/8,pi+pi/8,-.568,.003,'ivfloor',72)
    for i in range(10):
        r=21.15+i*.34
        g.sector(0,0,r,r+.352,pi-.1689,pi+.1689,-.34,(i+1)*.18,'rose' if i<9 else 'oldred',22)
        g.sector(0,0,r-.007,r+.026,pi-.1689,pi+.1689,(i+1)*.18-.039,(i+1)*.18+.002,'brass',22)
    for i in range(2):
        y=25.35+i*1.48;h=1.8+.36*i
        g.slab(0,y,-.339,h,8.56,1.758,'oldred')
        g.slab(0,y+.063,h-.017,h+.014,8.55,.827,'oak')
        for x in (-3.695,-2.493,-1.244,1.244,2.493,3.695):
            g.box(x,y-.42,h+.383,.09,.458,.758,'oak')
        g.box(0,y-.522,h+.692,7.12,.388,.091,'walnut',b=.031,edge=.019)
        g.box(0,y-.705,h+.59,7.1,.056,.217,'oldred')
        g.box(0,y-.751,h+.672,7.16,.044,.037,'gold')
    g.slab(0,29.284,0,2.232,8.994,3.677,'oldred')
    g.slab(0,30.13,2.21,5.169,10.773,1.082,'velvet')
    for i in range(13):
        g.slab((i-6)*.81,29.245,2.207,5.197,.183,.676,'oldred',b=.061)
    for z,w,h,y,d,m in [
        (4.986,14.365,.459,32.345,6.718,'oldred'),(5.422,14.663,.172,32.303,6.747,'gold'),
        (5.577,14.053,2.18,32.346,6.694,'rose'),(7.74,14.55,.177,32.345,6.672,'oldred'),
        (7.89,14.21,.16,32.345,6.669,'brass'),(7.982,12.45,.229,32.299,6.391,'pearl'),
        (0,11.149,8.55,36.226,11.708,'oldred'),(8.538,11.77,.418,36.83,11.89,'honey'),
        (8.95,11.37,5.901,36.96,10.956,'pearl'),(14.837,11.706,.507,36.861,11.206,'oldred'),
        (15.325,11.769,.152,36.84,11.229,'brass'),(15.469,11.475,.286,36.87,11.021,'pearl'),
        (0,13.2,16.115,43.862,13.132,'rose'),(16.106,13.466,.375,43.862,13.41,'oldred'),
        (16.46,13.63,.161,43.86,13.6,'gold'),(16.61,13.435,.584,43.861,13.299,'pearl'),
        (17.18,10.018,3.206,43.67,9.061,'oldred'),(20.38,10.514,.377,43.67,9.464,'gold'),
        (20.751,10.466,.721,43.67,9.431,'pearl')]:
        g.slab(0,y,z,z+h,w,d,m,b=.122,edge=.019)
    for q in (-1,1):
        g.slab(q*4.98,31.311,8.91,15.12,.382,.397,'rose',b=.049)
        for x in range(4):g.slab(q*(3.777+x*.16),31.335,9.02,14.89,.059,.288,'brass')
        for n in range(5):g.slab(q*(6.996+.481*n),44.752,0,16.539-.287*n,.787,4.51,'rose',b=.112)
        g.slab(q*8.146,44.667,16.417,16.731,3.517,5.442,'bronze')
        group_work(F,4 if q<0 else 6,(q*8.175,44.23,16.705),2.207,q*.273)
    for i in range(11):
        title='Медальон %02d'%(i+1)
        borrowed(F,title,'Герб · '+str(i+1),((i-5)*1.2,28.973,6.557),.257,kind='Рельефы',mat='brass',alt='honey')
    borrowed(F,'Венок, земной шар и звезда','Герб союзный',(0,31.313,11.811),.667,kind='Рельефы',mat='oldred',alt='gold')
    F.send(g,'Трибуна • порфир','Каскад')
    F.use('Трибуна и стопка листов',lectern,'Доклад',(0,24.361,1.795))
    F.use('Микрофон на подставке',lambda:apparatus('mic'),'Доклад',(-.459,24.128,2.89),pi*.08)
    # New bronze studies recast separately; the source geometry and its animation data are not linked.
    for coll in ORIGINAL.collection.children:
        if not coll.name.startswith('05 '):continue
        for ob in coll.all_objects:
            if ob.type!='MESH':continue
            n='Статуя • '+ob.name
            local=(ob.location-Vector((0.,0.,315.)))*.116
            m=material_copy(ob.name,n,'bronze','gold')
            F.link(m,n,'Группа • этюд',Vector((0,43.617,21.471))+local,ob.rotation_euler.z,.116)
    for q in [-1,1]:
        F.area((14.73*q,19.84,26.77),(0,39.427,13.59),5405,10.46,8.14,NEUTRAL,'Отражённый • трибуна')
        F.area((14.45*q,47.94,38.71),(1.256*q,43.85,27.695),3230,8.652,5.66,DAY,'Контурный • порфир')
    F.area((0,9.442,11.76),(0,25.161,3.434),1120,7.12,4.439,PEACH,'Свет докладчика')
    F.view(8,'Докладчик · взгляд на чашу',(.15,25.08,3.46),(.297,-45.48,16.64),17.2,.039)
    F.view(9,'Порфир и бронза',(-7.057,16.311,3.017),(.0,30.7,8.471),36.7,.072)


ARCH=[
 [(60.756,42.08),(60.7,47.71),(59.21,50.57),(57.036,54.31),(54.297,58.82)],
 [(54.356,58.544),(52.141,62.275),(48.92,66.583),(45.994,70.232)],
 [(46.216,69.91),(43.35,73.931),(40.27,77.386),(36.91,80.832)],
 [(37.287,80.186),(32.91,83.87),(28.163,87.717),(23.916,90.85),(18.34,94.003),(12.741,96.038)]]
def flutes():
    g=Geo()
    for bandN,path in enumerate(ARCH):
        n=9 if bandN<3 else 4
        for j in range(n):
            al=ARC*(j/n-.5);ar=ARC*((j+1)/n-.5)
            arcs=[]
            for k in range(9):
                a=mix(al,ar,k/8)
                bias=.192*sin(k*pi/8) if bandN<3 else .097*sin(k*pi/8)
                # Trace a meridional cross section - outside, then the corrugated face.
                arcs.append([radial(a,r+.516,z)for r,z in path[::-1]]+[radial(a,r+bias,z)for r,z in path])
            g.loft(arcs,'dome',False)
            if j%3==0 or bandN==3:
                pts=[radial(al,r-.057,z) for r,z in path]
                g.pipe(pts,.071 if bandN<3 else .101,'cold'if bandN!=3 else 'gold',6)
        if bandN==3:
            g.pipe([radial(-ARC*.5,r-.185,z-.08) for r,z in path],.163,'pearl',8)
    return g
def dome():
    F=Frame('A5')
    for j in range(32):
        a=j*ARC;P=F.polar(a,0)
        P.use('Доля свода • каннелюры',flutes,'Отделка',n='Доля купола %02d'%(1+j))
        if j%2==0:
            P.area((0,-54.998,41.025),(0,-57.58,52.314),2596,17.45,2.1,PEACH,'Выкружка')
            P.area((0,-46.191,58.25),(0,-50.41,65.23),2018,14.77,1.91,ICE,'Пояс I')
            P.area((0,-38.202,69.85),(0,-41.824,76.053),1989,11.46,2.12,PEACH,'Пояс II')
            P.area((0,-27.351,80.531),(0,-25.249,89.733),1960,9.71,2.481,ICE,'Пояс III')
            P.area((0,-39.342,47.933),(0,-36.112,5.971),5260 if j%4 else 8847,16.297,10.44,PEACH,'Аудитория · от свода')
            P.area((0,-49.15,32.334),(0,-61.872,19.031),1352,12.53,3.647,NEUTRAL,'Опоры • нижний свет')
    g=Geo()
    for u,path in enumerate(ARCH[1:]):
        r,z=path[0]
        for q,h,w,t,m in [(0.,-.289,2.51,.729,'dome'),(-.259,-.451,2.33,.177,'pearl'),
                (-.973,-.315,1.441,.245,'gold'),(-.865,-.422,.891,.267,'tube'),
                (-.371,.321,1.041,.29,'lit'),(.94,.299,1.416,.447,'pearl')]:
            g.ring(0,0,z+h,z+h+t,r+q+.862,w,m,256)
        for j in range(192):
            g.rbox(j*TAU/192,r-.001,z-.5,z-.31,.201,.585,'gold')
    g.cyl(0,0,96.,99.99,13.59,'dome',160)
    for r,z,h,w,m in [(14.33,95.10,.951,2.1,'cold'),(14.249,94.955,.256,.244,'gold'),
        (13.66,94.864,.401,.559,'star'),(13.112,94.45,.733,.827,'chrome'),(12.392,94.663,.657,.663,'brass'),
        (11.51,94.88,1.18,.46,'star2')]:g.ring(0,0,z,z+h,r,w,m,176)
    for j in range(96):
        a=j*TAU/96
        g.prism([polar(a-.005,6.61),polar(a-.020,9.91),polar(a,11.71),polar(a+.02,9.91),polar(a+.005,6.61)],95.746,96.14,'gold')
    g.prism(star_shape(5,11.258,5.216),94.076,96.014,'chrome')
    g.prism(star_shape(5,10.918,4.944),93.891,94.105,'star2')
    for j in range(10):
        a=star_shape(5,10.881,4.892)
        p=a[j];q=a[(j+1)%10]
        g.prism([(0.,0.),p,q],93.797,93.909,'star'if j%2 else 'star2')
    for j in range(5):
        a=j*TAU/5
        g.rod((0,0,93.719),radial(a+pi,10.891,93.718),.108,'brass',6)
    F.send(g,'Три световых пояса и замок','Световая звезда')
    F.area((0,0,91.162),(0,0,9.22),24233,29.41,24.09,NEUTRAL,'Отражатель • звезда','DISK')
    F.area((0,0,72.743),(0,0,93.798),5203,16.839,11.91,ICE,'Подсветка замка','DISK')
    F.view(10,'Световой свод',(0.72,-1.9,1.998),(.71,4.24,86.18),16.92)
    F.view(11,'Световые пояса с хорды',(-14.3,-54.01,18.799),(2.8,8.493,57.11),16.451,.018)
def build():
    report('A · АМФИТЕАТР')
    seats();lower_access();promenade();dais();dome()

