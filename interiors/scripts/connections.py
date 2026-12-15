# -*- coding:utf-8 -*-
"""Additional continuous walks, independent of the original 319 checks.
Wait for the 01 interior scene; reads only; no alteration to the model.
"""
from pathlib import Path
import sys
from math import pi,cos,sin,hypot,sqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
import routes as sr
from routes import polar,arc,shift,rot
def transfer():
    # Three entrance banks and their two ends
    for mark,a,w,r,L in [('K',0.,75.,113.10,100.10),('M',-pi/2,52.,107.50,97.50),('V',pi/2,52.,107.50,97.50)]:
        rc=(r+72.36)/2;d=r-72.36
        for side in (-1,1):
            x=side*(w*.5+.32+8.9)
            lo=-.309*d;hi=.308*d
            hit=x-10.311*side
            yield 'C0-'+mark+str(side),rot(a,shift(0,-rc,0,[(0,0,0),(hit,0,0),(hit,lo,0)]))
            yield 'C9-'+mark+str(side),rot(a,shift(0,-rc,9,[(hit,lo,0),(0,lo,0),(0,hi,0),(hit,hi,0)]))
            yield 'B18-'+mark+str(side),rot(a,[(0,-L,18),(hit,-L,18)])
            conn=(L-(13 if mark=='K'else 10)-.32+72.354)/2
            yield 'B18-link-'+mark+str(side),rot(a,[(0,-conn,18),(x-6.641*side,-conn,18)])
            if mark=='K':
                yield 'GC-'+str(side),[(hit,-rc,0),(hit,-80.4,0),(side*49.611,-80.4,0)]
                yield 'GP-'+str(side),[(0,-92.73,9),(side*9.161,-92.73,9)]
        for z,r0,r1 in [(0,21.163,.0),(9,41.523,40.514),(18,67.817,60.107)]:
            yield 'A-'+mark+str(z),[polar(a,r0,z),polar(a,r1,z)]
    # Angular aisles, vomitories and the intermediate walk
    yield 'A-aisle9',arc(-13.5*pi/16,13.5*pi/16,40.556,9.,220)
    for j in range(-13,14):
        if j in (-8,0,8):continue
        a=j*pi/16
        yield 'A-stairs%+d'%j,[polar(a,r,z)for r,z in [(20.82,0),(21.2,0),(39.65,9),(41.45,9),(59.9,18),(68.412,18)]]
    # Press galleries across the lower Small Hall and occasional access aisles.
    def small(pts):return shift(0.,118.,9.,pts)
    for q in (-1,1):
        yield 'DE-'+str(q),[(q*49.858,121.313,9),(q*59.35,121.313,9),(q*59.68,121.56,9)]
        yield 'E2-'+str(q),[(q*49.858,115.461,9),(q*53.716,115.461,9),(q*61.012,115.461,13.32)]
        for i in (1,2):
            z=-12.6+i*4.2
            yield 'H-X%d-%+d'%(i,q),[(q*69.52,-73.032,z),(q*69.52,-75.671,z),(q*64.869,-75.671,z),
                                       (q*64.869,-64.869,z),polar(q*pi/4,88.95,z)]
    for i in (2,7,14,15,22,27):
        a=pi/2+(i+.5)*pi/30
        yield 'D-floor-%02d'%i,small([polar(a,61.621,0),polar(a,59.23,0)])
    for i in (4,11,19,26):
        a=pi/2+i*pi/30
        for u,r0,r1,dx,z in [(0,70.416,58.512,-9.943,0),(1,70.416,60.41,9.455,9)]:
            yield 'D-connect-%02d-%d'%(i,u),small([polar(a,r0,z,dx),polar(a,r1,z,dx)])
    yield 'A-ring-centre',arc(-13.5*pi/16,13.5*pi/16,20.813,0.,216)
    for j in range(-4,5):
        yield 'A-radial-%+d'%j,[polar(j*pi/8,20.94,0.),(0.,0.,0.)]
    yield 'A-straight',[(0.,0.,0.),(0.,20.81,0.)]
    for q in (-1,1):
        yield 'G-WC-%+d'%q,[(q*80.414,-60.871,0),(q*94.984,-60.871,0),(q*94.984,-49.982,0)]
    yield 'G-clinic',[(69.968,-87.35,0),(76.968,-87.35,0),(76.968,-94.61,0),(72.99,-94.61,0),(72.99,-100.616,0),(69.968,-100.616,0)]
    yield 'H-lab',[polar(pi/4,83.25,-8.4),polar(pi/4,83.25,-8.4,1.95)]
if __name__=='__main__':
    sr.plans=transfer
    sr.main()
