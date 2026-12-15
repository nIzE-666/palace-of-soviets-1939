# -*- coding:utf-8 -*-
"""Bespoke chair families, reading lamps, furniture, mouldings and motifs."""
from room import *
from statuary import figure,group_study
def back(g,w,lo,hi,y,depth,key):
    rr=[]
    for t,wd,dep in [(0,.93,.63),(.05,1,.94),(.79,1.,1.),(.948,.962,.99),(1.,.82,.44)]:
        rr.append([(x,y-.074*t+v,lo+t*(hi-lo))for x,v in octagon(w*wd,depth*dep,.019)])
    g.loft(rr,key)
def octagon(w,d,b):
    b=min(b,w*.38,d*.38)
    return [(-w/2+b,-d/2),(w/2-b,-d/2),(w/2,-d/2+b),(w/2,d/2-b),
            (w/2-b,d/2),(-w/2+b,d/2),(-w/2,d/2-b),(-w/2,-d/2+b)]
def chair(style='main'):
    """+Y is the seated view. The blue seats use a pale enamel shell,
    a leather pad and a vent, a deliberate choice between two 1939 material studies."""
    g=Geo()
    color={'main':'hide','pre':'pine','small':'oxhide','ch1':'pine','ch2':'oxhide',
           'guest':'pine','desk':'pine','hall':'hide','blue':'velvet'}[style]
    modern=style=='main';guest=style=='guest';wide=style=='pre'
    w=.464 if modern else .509 if not guest else .470
    frm='edge'if modern else 'oak'if style not in ('small','ch2')else 'walnut'
    if guest:
        for s in (-1,1):
            for t in (-1,1):
                g.box(s*.18,t*.159,.215,.034,.039,.43,frm)
        g.box(0,.0,.398,.446,.411,.058,frm,b=.024)
        g.box(0,.0,.448,.455,.435,.078,color,b=.033,edge=.017)
        back(g,.431,.41,.934,-.161,.063,frm)
        back(g,.352,.508,.882,-.134,.055,color)
        g.box(0,-.239,.813,.245,.02,.016,'brass')
        return g
    g.box(0,.002,.029,w*.813,.409,.05,'iron',b=.023)
    g.box(0,-.022,.214,w*.36,.209,.352,frm,b=.021)
    g.box(0,.079,.204,w*.282,.022,.223,'bronze')
    g.box(0,.029,.368,w*.95,.434,.085,frm,b=.027)
    g.box(0,.044,.444,w-.052,.425,.098,color,b=.031,edge=.020)
    back(g,w*.958,.359,1.045 if wide else .96,-.165,.067,frm)
    back(g,w*.813,.449,.991 if wide else .915,-.117,.095,color)
    for s in (-1,1):
        g.box(s*(w/2-.02),.012,.505,.03,.274,.303,frm,b=.006)
        g.box(s*(w/2-.022),.01,.67,.043,.411,.047,'oak' if modern else frm,b=.012,edge=.007)
        g.box(s*(w/2-.022),.21,.666,.046,.034,.041,'bronze',b=.005)
    if modern:
        g.box(0,-.228,.586,.267,.028,.129,'brass',b=.012)
        for i in range(4):
            g.box(0,-.246-i*.003,.552+i*.021,.222,.024,.010,'shadow')
        g.box(0,-.259,.819,.104,.023,.032,'bronze',b=.006)
    else:
        g.box(0,-.255,.864,.172,.031,.02,'brass')
        g.box(0,-.258,.811,.022,.028,.075,'bronze')
    return g
def sofa(key='pine',length=3.3):
    g=Geo()
    g.slab(0,0,.064,.31,length,.874,'oak',b=.095)
    g.slab(0,-.015,.123,.166,length+.043,.899,'bronze',b=.076)
    for j in range(3):
        g.box((j-1)*(length-.339)/3,.077,.394,(length-.39)/3,.641,.228,key,b=.05,edge=.032)
        g.box((j-1)*(length-.339)/3,-.261,.733,(length-.4)/3,.25,.641,key,b=.048,edge=.05)
    g.box(0,-.406,.669,length-.053,.086,.814,'oak',b=.029,edge=.014)
    for s in (-1,1):
        x=s*(length*.5-.084)
        g.box(x,.005,.424,.194,.916,.617,'walnut',b=.05,edge=.02)
        g.box(x,.021,.762,.191,.869,.122,key,b=.042,edge=.026)
        g.box(x,.461,.454,.05,.022,.387,'brass')
    return g
def lamp(hood='lampgreen'):
    g=Geo()
    g.lathe(0,0,[(0,.128),(.021,.128),(.038,.092),(.048,.058),(.053,.026),(.291,.013),(.303,.021)],'brass',18)
    for s in (-1,1):
        g.rod((0,0,.193),(.172*s,0,.352),.009,'bronze',8)
        g.rod((.169*s,0,.35),(.169*s,0,.405),.009,'bronze',8)
    g.box(0,0,.398,.329,.194,.117,hood,b=.058,edge=.048)
    g.box(0,.003,.337,.296,.159,.02,'bulb',edge=.008)
    g.box(0,0,.462,.236,.095,.023,'brass',b=.024)
    return g
def table(size=(2.8,1.12),kind=0):
    g=Geo();w,d=size
    for s in (-1,1):
        x=s*(w/2-.326)
        g.box(x,0,.353,.457,d-.163,.706,'oak',b=.043,edge=.023)
        g.box(x,0,.071,.486,d-.092,.074,'brass',b=.036)
        for j in range(3):
            g.box(x,d/2-.081,.228+j*.16,.388,.043,.147,'walnut',b=.012,edge=.009)
            g.box(x,d/2-.048,.251+j*.16,.152,.031,.021,'brass',b=.006)
    if kind:g.box(0,-d*.322,.45,w-.183,.083,.491,'oak',b=.016)
    g.box(0,0,.706,w-.063,d-.067,.108,'walnut',b=.068)
    g.box(0,0,.762,w-.018,d-.02,.018,'brass',b=.059)
    g.box(0,0,.805,w,d,.071,'walnut',b=.054,edge=.012)
    g.box(0,0,.844,w-.233,d-.154,.013,'pine',b=.037)
    return g
def writing(g,x,y,z,variant=0):
    for j in range(3):g.box(x+.007*j,y+j*.008,z+.005+.006*j,.225,.312,.005,'ppr',ang=j*.078)
    g.box(x-.21,y-.009,z+.026,.102,.139,.049,'ink',b=.015)
    for j in (-1,1):
        g.cyl(x-.21,y+.035*j,z+.041,z+.093,.026,'brass',10)
        g.rod((x-.21,y+.035*j,z+.096),(x-.246,y+.076*j,z+.213),.004,'woodline',6)
    if variant:g.box(x+.24,y,z+.043,.181,.267,.087,'oldred',ang=-.04,edge=.011)
def apparatus(style):
    g=Geo()
    if style=='type':
        g.box(0,0,.05,.437,.357,.093,'ink',b=.034,edge=.023)
        g.box(0,-.12,.109,.408,.144,.157,'iron',b=.041,edge=.021)
        g.rod((-.247,-.119,.229),(.247,-.119,.229),.045,'ink',16)
        g.box(0,-.144,.307,.221,.018,.182,'ppr')
        for j in range(4):
            for i in range(10):
                x=(i-4.5)*.033+(j%2)*.012;y=.014+j*.044;z=.158-j*.016
                g.cyl(x,y,.083,z,.006,'bronze',5)
                g.cyl(x,y,z,z+.007,.013,'edge',8)
        g.box(0,.184,.094,.255,.015,.022,'chrome')
    if style=='phone':
        # Bakelite base, rotary finger plate and stop. The cable is a form detail.
        g.box(0.,0.,.023,.249,.276,.042,'ink',b=.046,edge=.008)
        g.box(0.,-.018,.061,.236,.225,.073,'ink',b=.044,edge=.014)
        g.box(0.,.056,.088,.186,.115,.053,'ink',b=.033,edge=.012)
        g.cyl(0.,.048,.093,.115,.085,'ink',36)
        g.cyl(.0,.048,.113,.119,.079,'brass',36)
        g.cyl(.0,.048,.119,.122,.068,'edge',36)
        g.cyl(0.,.048,.12,.125,.029,'bronze',28)
        g.cyl(0.,.048,.124,.127,.022,'ppr',24)
        for i in range(10):
            a=i*TAU*.081-.416
            x=.054*cos(a);y=.048+.054*sin(a)
            g.cyl(x,y,.121,.127,.01,'ink',12)
            g.ring(x,y,.124,.1271,.013,.003,'brass',12)
        g.box(.045,.006,.131,.043,.019,.008,'chrome',-.386,b=.004)
        for s in [-1,1]:
            g.box(.062*s,-.081,.144,.039,.043,.122,'ink',b=.013,edge=.011)
            for y in (-.108,-.059):g.cyl(.066*s,y,.182,.215,.011,'ink',8)
            g.lathe(.109*s,-.081,[(.127,.051),(.136,.056),(.15,.056),(.167,.046),(.203,.04),
                (.226,.033),(.234,.025)],'ink',20)
            g.ring(.109*s,-.081,.148,.151,.055,.004,'bronze',22)
        g.pipe([(-.121,-.081,.208),(-.082,-.081,.224),(-.044,-.081,.229),(.044,-.081,.229),
            (.086,-.081,.223),(.12,-.081,.209)],.021,'ink',12)
        g.pipe([(-.143,-.082,.188),(-.167,-.076,.181),(-.187,-.073,.132),(-.188,-.067,.063),
            (-.206,-.058,.022),(-.229,.013,.008),(-.216,.063,.007),(-.19,.085,.006),
            (-.146,.076,.009),(-.099,.047,.027)],.0045,'ink',8)
    if style=='mic':
        g.lathe(0,0,[(0,.102),(.018,.099),(.038,.043),(.048,.014),(.285,.012)],'bronze',12)
        g.rod((0,0,.273),(0,-.071,.411),.013,'brass',10)
        g.box(0,-.074,.438,.103,.082,.181,'chrome',b=.021,edge=.016)
        for j in range(7):g.box(0,-.116,.381+j*.018,.066,.01,.011,'iron')
    return g
def sconce(h=1.42):
    g=Geo();g.box(0,0,0,.31,.19,h,'bronze',b=.046,edge=.036)
    g.box(0,-.117,0,.231,.118,h*.857,'brass',b=.026)
    for j in (-1,0,1):
        x=j*.082;z=0
        g.cyl(x,-.194,-h*(.29 if j else .384),h*(.29 if j else .384),.041,'tube',10)
        for s in (-1,1):g.cyl(x,-.194,s*h*(.29 if j else .384)-.039,s*h*(.29 if j else .384)+.039,.047,'gold',10)
    return g
def lamp_round(sz=1.):
    g=Geo()
    for z,r0,r1,ht,m in [(-.02,.67,.86,.074,'bronze'),(-.072,.625,.68,.06,'gold'),(-.12,.53,.65,.066,'brass')]:
        g.ring(0,0,z-ht/2,z+ht/2,r1,r1-r0,m,32)
    g.ball((0,0,-.146),(.559,.559,.131),'op',24,8)
    g.cyl(0,0,-.304,-.23,.099,'gold',15)
    return g
def crystal(size=1):
    """Period interpretation with three tiers of glass rods and stepped brass reflectors."""
    g=Geo()
    g.lathe(0,0,[(-1.34,.133),(-1.30,.215),(-1.22,.173),(-1.178,.063),(-.19,.061),(-.097,.232),(.0,.28)],'brass',18)
    for k in range(3):
        z=-.92-.354*k;R=1.39-.318*k
        for i in range(8):
            a=i*TAU/8;g.rod((0,0,z+.185),radial(a,R-.014,z),.017,'gold',6)
            if k==0:g.rod((0,0,-.17),radial(a,R-.05,z+.064),.016,'bronze',6)
        g.ring(0,0,z-.105,z+.061,R+.044,.118,'gold',48)
        g.ring(0,0,z-.077,z+.013,R+.048,.024,'bronze',48)
        g.ring(0,0,z-.311,z-.094,R-.091,.156,'tube',48)
        for j in range(24-4*k):
            a=j*TAU/(24-4*k);x,y=polar(a,R)
            g.cyl(x,y,z-.412,z-.092,.057 if k==0 else .051,'gem',6,smooth=False)
            g.cyl(x,y,z-.451,z-.412,.051,'brass',6)
            g.lathe(x,y,[(z-.699,.009),(z-.568,.059),(z-.462,.026)],'gem',6,smooth=False)
    g.ball((0,0,-1.946),(.692,.692,.263),'op',24,9)
    g.lathe(0,0,[(-2.515,.014),(-2.311,.112),(-2.177,.096)],'gold',12)
    return g
def planter(variant=0):
    rng=random.Random(188+variant);g=Geo()
    g.lathe(0,0,[(.01,.26),(.082,.31),(.164,.219),(.624,.401),(.68,.399),(.704,.371)],'bronze',18)
    g.cyl(0,0,.68,.705,.36,'oak',18);g.ring(0,0,.617,.656,.407,.032,'gold',24)
    for j in range(16):
        a=j*2.3999;x,y=polar(a,.126);h=.87+rng.random()*1.08
        g.rod((x,y,.699),(x,y,h),.009,'leaf',6)
        for k in range(3):
            dx,dy=polar(a+.6*k,.128+.063*k)
            g.ball((x+dx,y+dy,h+k*.053),(.076,.229,.028),'leaf' if j%2 else 'leaf2',8,4,rot=(.18*(k-1),0,a+.6*k))
    return g
def star_shape(n=5,ro=1.,ri=.44,angle=pi/2):
    return [((ro if i%2==0 else ri)*cos(angle+i*pi/n),(ro if i%2==0 else ri)*sin(angle+i*pi/n))for i in range(2*n)]
def ceiling_badge(r=1):
    g=Geo();g.cyl(0,0,-.09,.025,.976,'plinth',32)
    g.ring(0,0,-.162,-.093,.872,.066,'gold',32)
    for j in range(12):
        a=j*TAU/12
        g.prism([polar(a,.188),polar(a-.146,.474),polar(a,.784),polar(a+.146,.474)],-.15,-.087,'pale')
    g.ball((0,0,-.219),(.198,.198,.125),'gold',14,6)
    return g
def new_statue(F,pose,k,pos,sz,ang=0,kind='Пластика',mat='white'):
    def build():
        g=figure(pose,k%2==0,k+1,2,stone=True,variant=k)
        g.mats=[mat if t in ('raise','sculpt')else 'cream'for t in g.mats];return g
    return F.use('Этюд '+pose+str(k)+' '+mat,build,kind,pos,ang,sz)
def group_work(F,id,pos,sz,angle=0,kind='Пластика'):
    return F.use('Многофигурная группа '+str(id),lambda:group_study(id),kind,pos,angle,sz)
def borrowed(F,name,key,pos,scale,angle=0,kind='Пластика',mat='pearl',alt='honey'):
    mesh=material_copy(name,key,mat,alt)
    cr=Vector((0,0,0))
    for b in ORIGINAL.objects[name].bound_box:cr+=Vector(b)*.125
    # Local facing and location of all the recast elements are deliberately independent.
    return F.link(mesh,key,kind,side(angle,pos,tuple(-v*scale for v in cr)),angle,scale)

