# -*- coding:utf-8 -*-
"""A modern explanatory cutaway at 1:72 on a work table.
This is a reminder of model studies documented in the RGANTD collection,
not the replica of a specific acoustic apparatus, room or experiment.
The seating rake and four vault profiles use exactly the full-size sections.
"""
from furnish import *
from forum import ARCH
from layout import ARC,band
from signs import plaque
S=1/72
def plate():
    g=Geo()
    for x in (-1.022,1.022):
        for y in (-1.02,1.02):
            g.slab(x,y,.014,.831,.128,.128,'walnut',b=.015)
            g.slab(x,y,.014,.066,.131,.131,'brass',b=.015)
        g.slab(x,0,.133,.216,.114,2.,'oak')
        g.slab(x,0,.737,.832,.115,2.061,'oak')
    g.slab(0,0,.141,.236,2.086,.103,'oak')
    for y in (-.986,.986):
        g.slab(0,y,.673,.857,2.119,.111,'walnut',b=.022)
        g.slab(0,y,.702,.818,1.781,.139,'oak',b=.021,edge=.008)
        for x in (-.557,.557):g.ball((x,y*1.081,.758),(.038,.027,.033),'brass',16,9)
    g.slab(0,0,.824,.911,2.363,2.355,'walnut',b=.045,edge=.007)
    g.slab(0,0,.856,.872,2.373,2.365,'brass',b=.045)
    g.slab(0,0,.891,.913,2.316,2.312,'pine',b=.046)
    g.lathe(0,0,[(.91,1.093),(.919,1.099),(.954,1.099),(.969,1.068)],'walnut',100)
    g.ring(0,0,.94,.946,1.101,.014,'gold',108)
    g.cyl(0,0,.967,.986,1.046,'oak',144)
    g.ring(0,0,.969,.99,1.037,.0056,'gold',144)
    g.ring(0,0,.983,.989,1.018,.003,'honey',144)
    # An unlabelled ruler and sharpened drafting pencils.
    g.slab(.937,-.891,.913,.923,.081,.455,'honey',ang=.506)
    for j in range(44):
        y=(j-21.5)*.01;x=.027
        g.slab(.937-y*sin(.506)+x*cos(.506),-.891+y*cos(.506)+x*sin(.506),.922,.924,
            .021 if j%5==0 else .009,.00166,'bronze',ang=.506)
    for j in range(2):
        x=-1.008+j*.039
        g.rod((x,-1.036,.921),(x+.086,-.791,.921),.0098,'oldred'if j==1 else 'brass',7)
        g.rod((x+.086,-.791,.921),(x+.093,-.771,.921),.0098,'honey',7,.0015)
    return g
def auditorium():
    g=Geo()
    g.cyl(0,0,-.42,.023,72.43,'ash',144)
    g.ring(0,0,.019,.225,21.08,.417,'gold',100)
    g.cyl(0,0,.023,.129,20.7,'pearl',100)
    for j in range(-14,14):
        a=j*ARC;b=a+ARC
        for i in range(50):
            l,r,h=band(i)
            g.sector(0,0,l,r+.014,a+.39/l,b-.39/l,-.062,h,'oak',3)
            g.sector(0,0,l+.091,r-.106,a+.642/l,b-.642/l,h-.01,h+.415,'navy',3)
        g.sector(0,0,39.608,41.466,a,b,0.,9.,'honey',6)
    for j in range(-14,15):
        a=j*ARC
        for i in range(50):
            l,r,h=band(i);g.rbox(a,(l+r)/2,-.02,h+.097,.88,r-l+.056,'pearl')
    # The cut extends through the closest half of the ambulatory but preserves the seating bowl.
    g.sector(0,0,59.85,72.42,0,TAU*.5-.001,-.074,18.,'rose',72)
    g.sector(0,0,59.85,72.42,TAU*.5,TAU-.001,-.074,18.,'rose',72)
    for j in range(32):
        a=(j+.5)*ARC
        g.rbox(a,64.426,17.788,19.62,5.39,6.576,'bronze')
        if 8<=j<24:
            g.rbox(a,64.426,19.55,40.36,4.456,5.96,'pearl')
            g.rbox(a,64.426,40.28,42.12,5.139,6.517,'gold')
        else:g.rbox(a,64.426,19.581,20.688,4.459,5.932,'pearl')
    a=pi/2;b=3*pi/2
    g.sector(0,0,71.4,72.061,a,b,17.9,42.059,'oak',64)
    for j in range(16):
        g.sector(0,0,70.7,71.416,a+j*ARC+.004,a+(j+1)*ARC-.004,20.55,38.25,
             'teal'if j%2==0 else 'oldred',4)
    g.sector(0,0,60.433,72.044,a,b,41.368,42.128,'brass',64)
    for j in range(8):
        d=23.85+j*3.62
        for t in range(3):g.slab(0,d+t*1.04,0.,1.44+j*1.8+t*.36,d*.761,1.187,'oldred',b=.149)
    for y,z,w,d in [(30,5,11,4),(32.46,8.411,14,6.7),(36.84,15.325,11.39,11.557),(43.86,17.249,13.,13.4),(43.64,21.4,9.95,9.1)]:
        g.slab(0,y,-.016,z,w,d,'pearl')
        g.slab(0,y,z-.35,z+.21,w+.423,d+.412,'gold')
    return g
def vault():
    g=Geo()
    for j,path in enumerate(ARCH):
        for i in range(16):
            a=pi/2+i*ARC
            cuts=[(a+.005,a+ARC-.005,'cream'),(a-.006,a+.006,'gold')]
            if i==15:cuts.append((a+ARC-.006,a+ARC+.006,'gold'))
            for lo,hi,mat in cuts:
                n=5 if mat=='cream' else 1
                rr=[]
                for k in range(n+1):
                    ang=mix(lo,hi,k/n)
                    d=.21 if mat=='gold' else 0.
                    face=[radial(ang,r-d,z-d) for r,z in path]
                    back=[radial(ang,r+1.29+d,z+1.18+d) for r,z in reversed(path)]
                    rr.append(face+back)
                g.loft(rr,mat)
        x,z=path[-1]
        g.sector(0,0,x-.283,x+.467,pi/2,3*pi/2,z-.597,z+.377,'brass',64)
    g.lathe(0.,0.,[(95.722,11.627),(96.037,14.717),(97.617,13.6),(99.44,10.772),(100.,9.073)],'brass',60)
    g.cyl(0,0,95.263,95.866,9.943,'navy',48)
    g.prism(star_shape(5,8.998,4.927),94.774,95.41,'lit')
    g.prism(star_shape(5,8.996,4.926),99.91,100.18,'gold')
    return g
def build():
    M=Frame('H3').polar(5*pi/24,83.25,-12.6)
    # The clear axial route is on the right of the model. Looking into the cut from the landing.
    F=M.shift(-2.463,0.,0.,pi*.215)
    # Rotate the cutaway sculpture on the fixed square table, not the table itself.
    M.shift(-2.463).send(plate(),'Стол и деления линейки','Учебный разрез')
    F.send(auditorium(),'Чаша • масштаб 1 к 72','Учебный разрез',(0,0,.986),scale=S)
    F.send(vault(),'Полусвод • масштаб 1 к 72','Учебный разрез',(0,0,.986),scale=S)
    F.area((.774,-1.761,2.84),(-.047,.465,1.212),48,1.362,1.266,PEACH,'Выделение среза')
    F.area((-1.525,.211,2.671),(0.,.612,1.844),24,.517,.676,WARM,'Кромка разреза')
    F.area((.086,-.311,1.416),(-.124,.293,2.046),11,1.029,.429,WARM,'Свет внутри разреза')
    F.view(97,'Дворец на рабочем столе',(.845,-3.29,1.981),(-.041,.039,1.419),36.531,.017,5.6)
    F.view(98,'Полусвод · модель',(.231,-1.725,1.693),(-.158,.52,1.51),47.382,.022,4.9)

