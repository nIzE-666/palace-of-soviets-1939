# -*- coding:utf-8 -*-
"""Chair point sets, all coordinates in metres. The realised seating plans are
a capacity study, not a claim that a surviving final seat chart was recovered.
Coordinates refer to the local centres of the rooms, +Y facing backstage for A.
"""
from math import pi,sin,cos,sqrt,floor,hypot
from collections import defaultdict
GATE={-8,0,8}
ARC=pi/16
STEP=.738
def band(i):
    r=21.2+i*STEP+(1.80 if i>=25 else 0.)
    h=(i+1)*.36
    return r,r+STEP,h
def open_vom(i):return i<10 or 25<=i<35
def gap(i,k):
    return .495+(1.08 if k in GATE and open_vom(i) else 0.)
def radial_p(r,a,z):return (r*sin(a),-r*cos(a),z,a)
def main_plan():
    groups=defaultdict(list)
    for i in range(50):
        r0,r1,z=band(i)
        # 28 radial wedges, giving the raised presidium a separate 45 degree sector.
        for j in range(-14,14):
            x0=gap(i,j);x1=gap(i,j+1)
            n=floor((r0*ARC-x0-x1)/.51)
            for u in range(n):
                a=j*ARC+x0/r0+(ARC-(x0+x1)/r0)*(u+.5)/n
                groups['R%02d'%(j+15)].append(radial_p(r0+.358,a,z))
    for j in range(24):
        r=1.40+j*.78
        n=max(0,floor((r*pi/8-.85)/.51))
        for k in range(-4,4):
            for t in range(n):
                a=k*pi/8+.425/r+(pi/8-.85/r)*(t+.5)/n
                groups['P1'].append(radial_p(r,a,0))
        # Straight part of the removable parterre, in two banks with a cross aisle.
        L=sqrt(20.35**2-r**2)-.72
        aisle=.83 if j<=19 else 0.
        m=floor((L-aisle)/.51)
        for sign in (-1,1):
            for t in range(m):
                w=(L-aisle)/m
                x=.72+(t+.5)*w+(.83 if aisle and t>=m//2 else 0.)
                groups['P2'].append((x*sign,r,0,0))
    # Two presidential side blocks on each of eight terraces. Leader seats nearest the lectern.
    for j,count in enumerate((12,14,16,18,22,24,26,28)):
        for i in range(3):
            y=23.85+3.62*j+i*1.027
            for sign in (-1,1):
                for t in range(count//2):
                    x=4.994+.955*j+.562*t+(.823 if j==2 else 0.)
                    if j==1 and i==2:x=7.727+.545*t
                    assert x+1.006<=(y-.12)*.41422,(x,y,count)
                    groups['T'].append((sign*x,y,1.44+1.80*j+.36*i,pi))
    for j in range(2):
        for i in range(8):
            groups['T'].append(((i-3.5)*.796,25.35+j*1.48,1.8+j*.36,pi))
    assert sum(map(len,groups.values()))==21000
    assert len(groups['P1'])+len(groups['P2'])==2506 and len(groups['T'])==496
    return dict(groups)
def small_plan():
    blocks=defaultdict(list)
    for k,r0,rs,n,d,zbase,dh in [('S',13.20,28,12,.92,0,.18),('B',37.70,14,14,.93,9,.27)]:
        for i in range(rs):
            r=r0+d*i;m=floor((r*pi/n-1.12)/.605)
            for j in range(n):
                for t in range(m):
                    a=pi/2+j*pi/n+.56/r+(pi/n-1.12/r)*(t+.5)/m
                    blocks[k+'%02d'%(j+1)].append(radial_p(r+d*.47,a,zbase+(i+1)*dh))
    for j in range(13):
        y=.7+j*.87
        L=sqrt(12.2**2-y*y)-.65
        m=floor(L/.605)-2
        for s in [-1,1]:
            for i in range(m):
                x=.65+(i+.5)*(L-.94)/m+(.94 if i>=m//2 else 0.)
                blocks['P'].append((x*s,y,0.,pi))
    assert sum(map(len,blocks.values()))==6000
    return dict(blocks)
def chamber_plan():
    rows=[]
    for j in range(24):
        for k in range(-2,3):
            for t in range(10):
                rows.append((k*7.39+(t-4.5)*.609,-10.9+j*1.032,.18*(j+1),pi))
    return rows
def tables():
    for y in range(6):
        for i in range(12):
            n=13 if (i in (0,11) and y not in(0,5))else 14
            x=(i-5.5)*9.74+(-.86 if i<6 else .86)
            yield x,(y-2.5)*3.04,n
def banquet_plan():
    pts=[]
    for x,y,n in tables():
        for t in range(n):
            for s in (-1,1):
                pts.append((x+.616*(t-(n-1)*.5),y+s*.925,0,pi if s==1 else 0.))
    assert len(pts)==2000
    return pts
if __name__=='__main__':
    g=main_plan();s=small_plan()
    for t in [g,s]:
        for c in sorted(set(k[0] for k in t)):print(c,sum(len(v)for k,v in t.items()if k.startswith(c)))
    print(len(chamber_plan()),len(banquet_plan()))

