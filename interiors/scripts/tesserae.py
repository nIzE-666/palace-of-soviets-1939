# -*- coding:utf-8 -*-
"""Original inlaid cartoons; *not* facsimiles of proposed compositions.
Small pieces are closed and separable from the wall. A common stylised
human figure takes different gestures in the three hall programmes.
"""
from room import *
class Relief:
    def __init__(self,r,seed):
        self.g=Geo();self.r=r;self.rng=random.Random(seed*99+143)
        self.level=0;self.extent=r*.5
    def poly(self,xy,key):
        # Coordinates are in units of the height. Z is measured from the lower side.
        xlimit=self.extent
        q=[(x,z)for x,z in xy]
        for dim,sign,limit in [(0,-1,xlimit),(0,1,xlimit),(1,1,1.),(1,-1,0.)]:
            if len(q)<3:return
            p=[]
            for a,b in zip(q[-1:]+q[:-1],q):
                left=sign*a[dim]<=limit
                right=sign*b[dim]<=limit
                if left!=right:
                    t=(sign*limit-a[dim])/(b[dim]-a[dim])
                    p.append((mix(a[0],b[0],t),mix(a[1],b[1],t)))
                if right:p.append(b)
            q=p
        if len(q)<3:return
        p=[]
        for a,b in zip(q[-1:]+q[:-1],q):
            if (abs(a[0]-b[0])+abs(a[1]-b[1]))>3e-5:p.append(b)
        if len(p)<3:return
        area=abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1])))
        if area<.000002:return
        self.level+=1;yf=-.00025-.000022*self.level
        self.g.xz([(x,z-.5) for x,z in p],yf,yf+.000361,'m_'+key)
    def rect(self,x0,z0,x1,z1,key):
        self.poly([(x0,z0),(x1,z0),(x1,z1),(x0,z1)],key)
    def circ(self,x,z,r,key,n=28):
        self.poly([(x+r*cos(j*TAU/n),z+r*sin(j*TAU/n)) for j in range(n)],key)
    def stroke(self,x0,z0,x1,z1,w,key):
        L=math.hypot(x1-x0,z1-z0);v=(z1-z0)*w*.5/L;u=(x1-x0)*w*.5/L
        self.poly([(x0-v,z0+u),(x1-v,z1+u),(x1+v,z1-u),(x0+v,z0-u)],key)
    def tree(self,x,y,h,k):
        s=self.poly;w=h*.105
        s([(x-w*.75,y+.028),(x-w,y+h*.5),(x-.001,y+h),(x+w*.88,y+h*.52),(x+w*.46,y+.025)],k)
        s([(x,y),(x+.022*h,y),(x+.009*h,y+.742*h)],'ground')
        self.stroke(x,y+h*.452,x-w*.62,y+.481*h,.004,'gilt')
    def skyline(self,theme,j):
        r=self.extent
        self.rect(-r,0,r,1,['chalk','sky','dust'][theme])
        k=(j%3-1)*.41*r
        self.circ(k,.739,.197,'gilt')
        self.circ(k,.739,.185,'cloud')
        if theme==1:
            for i in range(7):
                y=.57+.062*i
                self.poly([(-r,y),(-.34*r,y+.102),(.32*r,y+.137),(r,y+.19),(r,y+.212),(-.31*r,y+.147)],'cloud' if i%2 else 'coast')
        elif theme==0:
            self.poly([(-r,.84),(-r,.89),(-.112,.712),(.402,.721),(r,.798),(r,.745),(.21,.682),(-.376,.698)],'sky')
        marks=self.rng
        for i in range(9):
            x=-r*(1-.237*i);h=marks.uniform(.348,.626);w=marks.uniform(.112,.241)
            color=['dust','rust','ground','cloud','olive','gilt'][(i+j)%6]
            self.rect(x,.202,x+w,h,color)
            self.poly([(x-.011,h),(x+.065,h+.044),(x+w+.011,h)],'plum')
            for t in (0,1,2):
                self.rect(x+.024+t*.026,h-.068,x+.034+t*.026,h-.022,'ground')
        if theme==2:
            for i,x in enumerate([-.35*r,.56*r]):
                self.rect(x-.044,.3,x+.029,.811,'ground')
                self.rect(x-.043,.4,x-.012,.803,'rust')
                self.rect(x-.047,.776,x+.035,.812,'brick')
                self.poly([(x,.817),(x+.016,.868),(x-.116,.964),(x-.393,.998),(x-.147,.879)],'cloud')
            for q in (-1,1):
                x=q*r*.63
                self.stroke(x-.076,.369,x,.837,.023,'black')
                self.stroke(x+.076,.369,x,.837,.016,'ground')
                self.stroke(x-.21,.761,x+.323,.934,.021,'black')
                self.stroke(x+.291,.932,x+.284,.712,.005,'black')
                self.rect(x+.24,.682,x+.343,.723,'brick')
        elif theme==0:
            for x in [-.91*r,-.67*r,.884*r,.76*r]:
                self.tree(x,.29,.493+marks.uniform(.001,.195),'leaf')
            x=-.15*r
            self.rect(x-.043,.419,x+.051,.714,'brick')
            self.rect(x-.059,.666,x+.072,.697,'ground')
            self.poly([(x-.046,.698),(x,.888),(x+.053,.698)],'leaf')
            self.circ(x,.614,.035,'gilt')
            self.circ(x,.614,.027,'plum')
        self.poly([(-r,.15),(-r,.338),(-.126,.422),(.271,.344),(r,.465),(r,.096)],['coast','plum','coast'][theme])
        self.poly([(-r,.123),(-r,.183),(.171,.247),(r,.294),(r,.233)],'gilt')
        self.rect(-r,0.,r,.166,'ground'if theme!=1 else 'black')
    def person(self,x,y,h,view,coat,pose,gender=0):
        rng=self.rng
        def f(x1,y1):return (x+view*h*x1,y+h*y1)
        def cc(a,m):self.poly([f(*q)for q in a],m)
        def stroke(a,b,w,key):self.stroke(*f(*a),*f(*b),w*h,key)
        cc([(-.235,-.005),(-.101,.033),(.284,.012),(.249,-.013)],'black')
        st=[.046,.176,.101,.072,.15][pose]
        for sign in (-1,1):
            q=st*sign
            stroke((.047*sign,.395),(q,.061),.087,'black' if sign<0 else 'plum')
            cc([(q-.042,.003),(q-.039,.062),(q+.043,.067),(q+.112,.019),(q+.101,.003)],'black')
            stroke((q-.017,.081),(.067*sign,.314),.011,'rust')
        cc([(-.135,.725),(-.056,.782),(.127,.727),(.099,.591),(.156+gender*.053,.398-.17*gender),
            (-.181-.075*gender,.334-.148*gender),(-.091,.573)],coat)
        cc([(-.123,.681),(-.088,.516),(-.143,.344),(.025,.391),(.044,.713)],'plum'if coat=='brick' else 'ground')
        cc([(-.064,.712),(-.049,.865),(.049,.848),(.046,.736),(.013,.667)],'rust')
        cc([(-.069,.819),(-.087,.934),(-.024,.997),(.069,.976),(.093,.918),(.081,.893),(.111,.863),(.087,.857),(.071,.796),(.027,.791)],'chalk')
        cc([(-.084,.836),(-.098,.922),(-.042,.992),(.078,.985),(.09,.946),(.028,.951),(-.013,.883),(-.047,.898),(-.043,.85)],'black')
        cc([(-.097,.929),(-.128,.957),(-.024,1.015),(.082,1.008),(.137,.954),(.083,.943)],'brick'if gender else 'olive')
        if gender:cc([(-.017,.957),(-.089,1.),(-.109,.822),(-.176,.718),(-.057,.763),(-.046,.884)],'brick')
        stroke((.038,.91),(.082,.896),.014,'ground')
        stroke((.051,.832),(.085,.842),.009,'plum')
        cc([(.049,.759),(.107,.726),(.077,.647),(.032,.617)],'cloud')
        cc([(-.061,.758),(-.084,.718),(-.017,.61),(.019,.675)],'gilt')
        for i in range(3):self.circ(*f(.056,.589-i*.066),h*.008,'gilt',8)
        arms=[((-.175,.584),(-.056,.472),(.184,.561),(.255,.608)),
              ((-.156,.522),(-.248,.442),(.184,.628),(.271,.793)),
              ((-.169,.511),(-.183,.371),(.156,.529),(.053,.553)),
              ((-.146,.594),(-.046,.68),(.145,.582),(.103,.679)),
              ((-.123,.456),(-.067,.383),(.161,.75),(.233,.979))][pose]
        for i in (0,1):
            j,k=arms[i*2:i*2+2];q=(-.112 if not i else .112,.706)
            stroke(q,j,.094,coat);stroke(j,k,.072,coat)
            stroke((q[0]-.025,q[1]),(j[0]-.029,j[1]),.015,'rust'if coat!='rust'else 'dust')
            self.circ(*f(*k),.039*h,'dust',9)
        if pose in (2,3):
            cc([(-.044,.47),(-.084,.674),(.046,.624),(.159,.701),(.173,.625),(.081,.506)],'cloud')
            stroke((.044,.611),(.081,.522),.009,'ground')
        if pose==4:
            cc([(.149,.876),(.214,1.172),(-.114,1.216),(-.371,1.146),(-.793,1.183),(-.511,1.038),(-.277,1.042),(-.172,.981)],'brick')
            stroke((.314,.332),(.204,1.195),.013,'gilt')
    def build(self,theme,j):
        self.skyline(theme,j)
        r=self.extent;rng=self.rng
        for i in range(11):
            x=mix(-r*.947,r*.947,i/10)
            size=rng.uniform(.156,.264)
            self.circ(x,.225+size*.76,size*.107,'ground',8)
            self.poly([(x-.039,.188),(x-.018,.204+size*.721),(x+.035,.192+size*.678),(x+.041,.197)],
                ['dust','cloud','leaf','coast'][i%4])
        m=max(3,round(self.r*3.6))
        for i in range(m):
            q=(i*2-m+1)/m;x=q*(r-.038)
            pose=[0,1,3,2,4,1][(i+j)%6]
            h=rng.uniform(.476,.633)
            self.person(x,.105+rng.uniform(-.02,.017),h,1 if q<0. else -1,
                ['brick','olive','coast','cloud','dust','leaf','rust'][(i+j*2)%7],pose,(i+j)%2)
        self.rect(-r,.034,r,.049,'gilt')
        self.rect(-r,.02,r,.025,'dust')
        self.rect(-r,.935,r,.945,'gilt')
        for k in range(12):
            x=mix(-r,r,(k+.5)/12)
            self.poly([(x-.034,.975),(x,.956),(x+.034,.975),(x,.988)],'ground')
        return self.g
def tablet(F,p,w,h,theme,j=0,angle=0,kind='Панно'):
    key='Смальта %d.%d, %g'%(theme,j,round(w/h,5))
    F.use(key,lambda:Relief(w/h,j+theme*9).build(theme,j),kind,p,angle,h)

