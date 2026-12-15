# -*- coding:utf-8 -*-
"""A small sculptor's library for the architectural staffage.
Metric adult studies and low-complexity bas-relief variants. All are original
and static. The ten upper groups represent an interpretive programme; no
pose is asserted as a surviving final model by a historical sculptor."""
from atelier import *

def section(cx,cy,z,rx,ry,n=14,phase=0,squareness=1,ripple=0,lobes=7):
    q=[]
    for i in range(n):
        a=TAU*i/n;dx=math.copysign(abs(cos(a))**squareness,cos(a));dy=math.copysign(abs(sin(a))**squareness,sin(a))
        r=1+ripple*(.47*cos(a*lobes+phase)+.53*sin(a*(lobes-1)-phase))
        q.append((cx+rx*dx*r,cy+ry*dy*r,z))
    return q

def shape(g,rows,m,n=16,smooth=True,sq=1,gather=0):
    rr=[]
    for j,(z,x,y,u,v) in enumerate(rows):
        rr.append(section(x,y,z,u,v,n,j*.44,sq,gather))
    g.loft(rr,m,smooth)

def ellipse_band(g,x,y,z,rx,ry,h,m,n=18,sq=.92):
    shape(g,[(z,x,y,rx,ry),(z+h,x,y,rx,ry)],m,n,True,sq)

def face(g,x,y,z,skin,hair,style=0,detail=1,female=False,turn=0):
    """z is chin. Nominal stature 1.79 m, head c. 23 cm."""
    a=Geo()
    n=16 if detail>1 else (12 if detail else 8)
    shape(a,[(.0,0,-.037,.035,.038),(.024,0,-.024,.056,.069),(.078,0,-.001,.071,.088),
             (.113,0,0,.078,.094),(.160,0,.004,.076,.087),
             (.201,0,.012,.058,.067),(.218,0,.014,.032,.038)],skin,n,True,.896)
    a.ball((0,.013,.163),(.079,.09,.064),hair,n,7)
    # The occipital cap is a sculpted volume, not a flat strip across the back.
    if detail:
        a.ball((0,.059,.141),(.077,.049,.074),hair,n,7,rot=(-.21,0,.014))
        for s in (-1,1):
            a.ball((s*.069,.019,.138),(.016,.044,.037),hair,8,6,rot=(-.31,0,.038*s))
        if style%4==3 or female:
            for k in range(9):
                t=(k-4)/4
                ox=.063*t;oy=.058*max(0,1-t*t)**.43
                q=[(ox,.012+oy,.106),(ox*1.124,.023+oy,.151),
                   (ox*.926,.017+oy,.193),(ox*.729,.013,.217)]
                a.pipe(q,[.006,.012,.014,.009],hair,7)
    # profile shadow
    if detail:
        shape(a,[(.07,0,-.089,.015,.012),(.082,0,-.094,.018,.023),(.128,0,-.083,.008,.014)],skin,6,False,.87)
        for t in (-1,1):
            a.ball((t*.075,.002,.096),(.013,.015,.027),skin,8,5)
            if detail>1:
                a.ball((t*.028,-.085,.122),(.031,.011,.009),skin,9,5,rot=(0,t*-.106,0))
                shade='cut'if skin=='raise' else 'twig'
                a.rod((t*.016,-.095,.109),(t*.049,-.085,.111),.0034,shade,6)
                a.ball((t*.031,-.09,.104),(.006,.004,.005),shade,8,4)
                a.ball((t*.041,-.067,.076),(.019,.017,.014),skin,8,5)
                a.ball((t*.014,-.098,.076),(.009,.009,.007),skin,8,4)
        if detail>1:
            a.ball((.001,-.092,.052),(.021,.005,.006),skin,7,4)
            a.rod((-.015,-.095,.048),(.016,-.095,.048),.0017,'cut' if skin=='raise'else 'twig',6)
    if female:
        a.ball((0,.068,.112),(.081,.043,.095),hair,n,6)
        a.ball((0,.116,.092),(.058,.043,.049),hair,10,5)
        if style%3==0:a.ball((0,.0,.178),(.091,.107,.061),hair,n,6,rot=(.24,0,.08))
    elif style%4==0:
        a.ball((0,.006,.204),(.093,.109,.045),hair,n,6)
        a.ball((0,-.071,.176),(.075,.086,.011),hair,n,5,rot=(.05,.06,0))
    elif style%4==1:
        a.ball((0,.004,.197),(.096,.103,.035),hair,n,6,rot=(.13,0,.12))
        a.ball((0,-.079,.177),(.066,.061,.011),hair,n,5)
    elif style%4==2:
        a.ball((0,.002,.189),(.098,.109,.052),hair,n,6)
        a.ball((0,.006,.173),(.122,.142,.011),hair,n,5)
    elif detail>0:
        for k in range(4):a.ball((-.056+.033*k,-.039,.201),(.025,.046,.022),hair,8,5,rot=(.26,.08,.29))
    g.extend(a,(x,y,z),turn)

# Shoulder above hip at +0.52. Arm joints below use the local hip as origin.
GESTURES={
    'walk':[((-.27,.085,.245),(-.298,.11,-.018)),((.252,-.112,.249),(.238,-.209,.041))],
    'reverse':[((-.251,-.134,.254),(-.21,-.22,.052)),((.292,.106,.261),(.267,.124,-.014))],
    'discuss':[((-.27,.07,.218),(-.223,-.17,.10)),((.33,-.104,.289),(.448,-.255,.427))],
    'fold':[((-.254,-.029,.264),(-.059,-.189,.343)),((.247,-.022,.276),(.04,-.19,.27))],
    'read':[((-.266,-.056,.275),(-.168,-.31,.361)),((.24,-.067,.25),(.146,-.299,.354))],
    'bear':[((-.298,-.052,.274),(-.212,-.258,.146)),((.26,-.108,.354),(.11,-.266,.531))],
    'rise':[((-.28,-.048,.283),(-.14,-.181,.078)),((.382,-.073,.693),(.551,-.118,.922))],
    'lift':[((-.368,-.11,.694),(-.558,-.105,.884)),((.222,-.064,.219),(.166,-.203,.067))],
    'wide':[((-.44,-.091,.419),(-.659,-.175,.49)),((.437,.0,.428),(.58,-.158,.534))],
    'labor':[((-.344,-.109,.342),(-.218,-.268,.187)),((.234,-.127,.252),(.035,-.28,.134))],
    'ward':[((-.246,-.065,.298),(-.092,-.218,.141)),((.403,-.144,.481),(.334,-.335,.577))],
    'plain':[((-.257,.031,.24),(-.233,-.029,.001)),((.264,-.035,.246),(.23,-.079,.002))],
    'torch':[((-.29,-.039,.228),(-.149,-.206,.092)),((.288,-.098,.729),(.312,-.151,.983))],
    'point':[((-.227,.065,.233),(-.192,.048,-.048)),((.438,-.089,.565),(.694,-.182,.606))],
}

def figure(pose='walk',female=False,style=1,detail=1,relief=False,stone=False,variant=0):
    """Return a complete dressed figure, origin at feet. No animation rig.
    detail 0: distant street; detail 1: architectural relief; 2: freestanding group."""
    g=Geo();n=8 if detail==0 else (10 if detail==1 else 16)
    if stone:
        main='raise' if style%3==1 else 'sculpt'; leg='sculpt';shoe='sculpt';hair='sculpt';skin='raise';edge='sculpt';shirt='raise'
    else:
        main=['coat','cream','coat2','coat3','blue','shale','rear','coat','white'][variant%9]
        leg=['coat','frame','rear','blue','coat2'][variant%5]
        shoe='tyre';hair=['oak','twig','black','hair'][style%4];skin='skin';edge='frame';shirt='cream'
    moving=pose in ['walk','reverse','wide','rise','lift','point','labor']
    pace=.31 if moving else .121
    if pose in ('reverse','lift'):pace*=-1
    brace=pose in ('labor','rise','wide','lift','torch','point')
    half=.178 if brace else .105
    h=.885 if brace else (.929 if moving else .941)
    lean=.061 if pose in ('rise','point') else (-.057 if pose in ('lift',) else 0)
    forward=-.113 if pose=='labor' else (-.027 if moving else -.006)
    if detail==0:h-=.003
    hip=.165 if female else .159
    # Foot studies and the slightly bowed line of each supporting leg.
    for j,sg in enumerate((-1,1)):
        fx=sg*half;fy=sg*pace*.49
        # heel, forefoot and sole
        if detail:
            shoegeo=Geo()
            shape(shoegeo,[(.008,0,-.052,.061,.135),(.035,0,-.052,.068,.139),(.062,0,-.048,.064,.136),(.09,0,-.032,.047,.099),(.14,0,.004,.046,.063)],shoe,10,True,.63)
            g.extend(shoegeo,(fx,fy,0),sg*.117)
        else:g.ball((fx,fy-.046,.047),(.055,.128,.046),shoe,8,5)
        knee=(sg*(half*.62+.041),fy*.46-.063-(.071 if pose=='labor' else 0),h*.522)
        pts=[(fx,fy,.091),(fx-sg*.005,fy+.007,h*.231),
             (mix(fx,knee[0],.62),mix(fy,knee[1],.53),h*.396),knee,
             (sg*(half*.23+.075),fy*.153-.052,h*.768),(sg*.09,0,h*.991)]
        radii=[(.064,.074),(.061,.069),(.069,.073),(.068,.073),(.084,.096),(.09,.111)]
        if female:
            radii=[(.043,.045),(.036,.041),(.052,.062),(.053,.053),(.063,.076),(.084,.089)]
        g.pipe(pts,radii,leg if not female or stone else 'coat2',n,n>7,(1,0,0),.039 if detail else 0,5)
        if detail>1 and not female:
            g.pipe([(fx,fy-.072,.124),(knee[0],knee[1]-.074,knee[2]),(sg*.10,-.136,h*.883)],
                   [.004,.007,.004],main,5,False)
    if female:
        f=.09 if moving else .028
        shape(g,[(.31,-.011,.03,.183+f,.13+f),(.351,-.011,.023,.185+f,.124+f),
                 (.666,0,-.035,.182+f*.27,.144),(h-.021,0,0,.174,.127),(h+.186,0,0,.126,.088)],main,n*2,True,.92,.15)
    fwd=forward;shoulder=.177 if female else .207
    lower=h-.079 if female else h-.121
    shoulder_c=(lean,fwd,h+.507)
    shape(g,[(lower,0,.017,hip,.122),(h+.009,0,.005,hip+.013,.119),
             (h+.168,lean*.26,fwd*.27,.132 if female else .152,.099),
             (h+.313,lean*.57,fwd*.65,shoulder*.879,.126),
             (h+.443,lean*.91,fwd*.91,shoulder,.138),
             (h+.495,lean,fwd,shoulder+.006,.117),
             (h+.542,lean,fwd,shoulder*.703,.099),
             (h+.57,lean,fwd,.072,.076)],main,n+4,True,.866,.062 if detail else .028)
    if detail:
        ellipse_band(g,lean*.218,fwd*.25,h+.119,.146 if female else .164,.112,.045,edge,n+2)
        g.box(lean*.218,fwd*.25-.118,h+.14,.062,.025,.039,'raise' if stone else 'bronze',b=.006)
        # Lapels and shirt
        g.xz([(-.076+lean,h+.522),(.074+lean,h+.524),(lean*.72,h+.31)],fwd-.145,fwd-.066,shirt)
        for sg in (-1,1):
            g.xz([(sg*.056+lean,h+.539),(sg*.129+lean,h+.51),(sg*.108+lean,h+.448),
                (sg*.126+lean,h+.403),(lean*.6,h+.251)],fwd-.149,fwd-.096,main)
        if detail>1:
            for k in range(4):g.ball((.013+lean*.36,fwd*.65-.126,h+.203+k*.029),(.008,.008,.009),edge,7,4)
    # Head and neck
    g.pipe([(lean,fwd,h+.521),(lean,fwd-.015,h+.646)],[.065,.054],skin,n)
    face(g,lean,fwd-.028,h+.601,skin,hair,style,detail,female,turn=(-.238 if variant%2 else .183))
    for j,sg in enumerate((-1,1)):
        el,wr=GESTURES[pose][j]
        origin=Vector((lean+sg*(shoulder-.020),fwd,h+.463))
        elbow=Vector((el[0]+lean,el[1]+fwd,h+el[2]));wrist=Vector((wr[0]+lean,wr[1]+fwd,h+wr[2]))
        mid=origin.lerp(elbow,.39);rad=.067 if female else .078
        g.pipe([origin,mid,elbow,elbow.lerp(wrist,.31),elbow.lerp(wrist,.92),wrist],
           [rad*1.08,rad,rad*.81,rad*.845,rad*.604,rad*.556],main,n,True,None,.047 if detail else 0,5)
        g.ball(origin,(rad*1.071,rad*1.11,rad*1.132),main,n,5)
        d=(wrist-elbow).normalized()
        if detail:
            g.pipe([wrist-d*.021,wrist+d*.02],[rad*.596,rad*.588],edge,8)
        hand=wrist+d*.088
        g.pipe([wrist,hand,hand+d*.049],[.034,.041,.024],skin,n)
        if detail:
            g.ball(wrist+d*.051+Vector((-sg*.029,-.015,.004)),(.023,.019,.032),skin,7,4)
        if detail>1:
            for jj in range(4):
                off=Vector((.0133*(jj-1.5),-.013*cos(.8*jj),0))
                g.rod(hand+off,hand+d*(.063+(jj%2)*.011)+off*.73,.011,skin,6,.008)
    if pose=='read':
        g.xz([(-.158,h+.323),(.164,h+.323),(.175,h+.515),(-.169,h+.52)],-.361+fwd,-.318+fwd,'raise' if stone else 'cream')
        g.box(0,-.364+fwd,h+.423,.016,.017,.193,main)
    if pose=='bear':
        # A scroll carried close to the body.
        g.rod((-.26,-.311,h+.077),(.15,-.344,h+.613),.036,'raise' if stone else 'cream',9)
    return g

def drape(variant=0):
    """A carved banner, waved at its corners but static. Both skins are manifold."""
    g=Geo()
    rr=[]
    for i in range(20):
        u=i/19
        zz=1.753+.083*sin(6.5*u)+.11*u
        centre=.117+.47*u+.094*sin(u*14+variant*.7)
        dy=.09*cos(u*12+.58*variant)
        x=.331-u*1.312
        a=[]
        for k in range(12):
            v=k/11
            a.append((x-.098*(1-v)*u,centre+.063*sin(v*3.1+dy)+.024,zz+(.736+.064*cos(5*u))*(v-.53)+.029*sin(v*7+u*11)))
        # Looking in -X direction: +Z to -Y points +X; reverse below.
        a.extend([(xx,yy-.067,z) for xx,yy,z in a[::-1]])
        rr.append(a[::-1])
    g.loft(rr,'sculpt',True)
    g.rod((.311,.115,.014),(.331,.117,2.223),.032,'sculpt',9)
    g.ball((.331,.117,2.228),(.047,.045,.092),'raise',8,5)
    return g

def backward_fold(k):
    '''Carved drapery tucked behind a freestanding group. These are not
    historical sculptors' maquettes. Keep the upper silhouette oblique and
    avoid changing bodily proportions to meet an overall height.'''
    g=Geo();sign=1 if k in (1,4) else -1
    layers=[]
    n=16
    for i in range(19):
        t=i/18
        # A folded panel curving back in depth. Its upper boundary is tipped
        # on a diagonal, and its bottom is embedded in the rock.
        row=[]
        for j in range(n+1):
            u=j/n
            x=(u-.5)*(.781+.20*sin(t*pi))+.13*sign*t+.021*sin(t*8+u*6)
            y=.411+.145*t+.045*sin(6.*t+u*14)+.049*cos(u*19-4.*t)-.06*abs(x)
            z=.047+t*(1.855+.397*(u if sign>0 else 1-u)+.041*sin(6.*u+k*.31))
            row.append((x,y,z))
        row.extend([(x,y+.085,z)for x,y,z in row[::-1]])
        layers.append(row)
    g.loft(layers,'sculpt',True)
    return g

def group_study(k):
    """Three different work figures and an optional fourth. The shoulder rhythm
    and a diagonal drape are used to keep one silhouette above each pylon."""
    s=Geo();rng=random.Random(941+k*13)
    with_flag=k in (0,2,5,7,9)
    p0='torch' if with_flag else ['read','lift','rise','bear','point'][k%5]
    p1=['ward','labor','read','walk','discuss'][k%5]
    p2=['walk','bear','labor','ward','reverse'][k%5]
    s.extend(figure(p0,k%3==1,k+3,2,stone=True,variant=k),(-.04,.148,.085),-.04,1.037)
    s.extend(figure(p1,k%3==2,k+4,2,stone=True,variant=k+3),(-.535,-.234,.039),-.32,.893)
    s.extend(figure(p2,k%3==0,k+2,2,stone=True,variant=k+1),(.474,-.179,.039),.228,.949)
    if k%3!=2:
        s.extend(figure('fold' if k%2 else 'reverse',True,k+7,1,stone=True,variant=k),(.452,.372,.055),.697,.875)
    if with_flag:s.extend(drape(k),(-.028,-.079,.069),-.085)
    else:s.extend(backward_fold(k))
    n=24
    # Continuous faceted slab with a rough hewn upper edge; feet sink into stone.
    rr=[]
    stone=[1+rng.uniform(-.043,.043) for j in range(n)]
    for i,(z,w,d) in enumerate([(0,1.016,.62),(.023,1.044,.655),(.119,.935,.553)]):
        rr.append([(w*cos(j*TAU/n)*stone[j],d*sin(j*TAU/n)*stone[j],
                    z+(rng.uniform(-.023,.024) if i==2 else 0))for j in range(n)])
    s.loft(rr,'sculpt')
    return s

