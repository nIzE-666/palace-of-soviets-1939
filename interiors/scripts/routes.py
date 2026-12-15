# -*- coding:utf-8 -*-
"""Walking-line tests in Blender, including evaluated Geometry Nodes.
Coordinates in m. Geometrical probes only: not an evacuation, accessibility,
lift, crowd or safety calculation. Routes do not sweep every chair or room.
"""
import sys,bpy,math,json,argparse,time
from mathutils import Vector
from mathutils.bvhtree import BVHTree as BVH
from math import sin,cos,pi,ceil,sqrt,hypot
from pathlib import Path
from collections import defaultdict,Counter
from itertools import product
p=argparse.ArgumentParser()
p.add_argument('--output',type=Path,required=True)
p.add_argument('--step',type=float,default=.18)
p.add_argument('--groups',default='')
p.add_argument('--strict',action='store_true')
opts=p.parse_args(sys.argv[sys.argv.index('--')+1:])
TAU=2*pi
def polar(a,r,z,x=0.):return (r*sin(a)+x*cos(a),-r*cos(a)+x*sin(a),z)
def arc(a,b,r,z=0.,n=36):return [polar(a+(b-a)*i/n,r,z) for i in range(n+1)]
def rot(a,pts):return [polar(a,-y,z,x)for x,y,z in pts]
def shift(x,y,z,pts):return [(x+a,y+b,z+c) for a,b,c in pts]
def climb(x,y,z,count,ris=.155,run=.316,N=10):
    half=N*run/2
    pts=[(x-1.379,y-half-2.789,z)]
    for i in range(count):
        a=z+2*N*i*ris
        if i:pts.append((x-1.379,y-half-1.193,a))
        pts.extend([(x-1.379,y-half,a),(x-1.379,y+half,a+N*ris),(x-1.379,y+half+1.193,a+N*ris),
           (x+1.379,y+half+1.193,a+N*ris),(x+1.379,y+half,a+N*ris),(x+1.379,y-half,a+2*N*ris),
           (x+1.379,y-half-1.193,a+2*N*ris)])
    pts.append((x+1.379,y-half-2.789,z+2*count*N*ris))
    return pts
def plans():
    # A/B/C • the three public axes.
    for mark,a,w,r,L in [('K',0.,75.,113.10,100.10),('M',-pi/2,52.,107.50,97.50),('V',pi/2,52.,107.50,97.50)]:
        rc=(r+72.36)/2;d=r-72.36
        for ht,stop in ((0.,21.163),(9.,41.523),(18.,67.817)):
            yield 'A%s-%02d'%(mark,ht),[polar(a,r+6.321 if ht<18 else L,ht),polar(a,stop,ht)]
        for side in (-1,1):
            x=side*(w*.5+.32+8.9)
            for b in (0,1):
                z=9.*b;lo=-.309*d;hi=.308*d
                for t,u in enumerate((-3.861,-1.569,.723,3.365)):
                    pts=[(x-10.311*side,lo,z),(x+u,lo,z),(x+u,-7.875,z),(x+u,7.875,z+9.)]
                    if b:
                        ye=rc-L
                        pts.extend([(x+u,hi,z+9),(x-side*6.673,hi,z+9),(x-side*6.673,ye,z+9),
                           (side*(w*.5-1.093),ye,z+9)])
                    else:pts.extend([(x+u,hi,z+9),(x-side*10.374,hi,z+9)])
                    yield 'C%s%+d/%d:%d'%(mark,side,b,t),rot(a,shift(0,-rc,0,pts))
            link=(L-(13 if mark=='K'else 10)-.32+72.354)/2
            yield 'B%s%+d-portal'%(mark,side),[polar(a,link,18,x-side*6.641),polar(a,link,18)]
    for h in (0,9,18):yield 'A-ring-%02d'%h,arc(0,TAU,68.412,h,145)
    for j in (4,12,20,28):
        a=j*pi/16
        yield 'G-media-%02d'%j,[polar(a,68.412,18),polar(a,79.113,18)]
    for q in (-1,1):
        yield 'G-cafe-%+d'%q,[(q*49.611,-80.4,0),(q*69.968,-80.4,0),(q*69.968,-87.35,0)]
        yield 'G-perimeter-%+d'%q,[(q*49.611,-80.4,0),(q*80.414,-80.4,0),(q*80.414,-39.954,0)]
        yield 'G-post-%+d'%q,[(q*67.533,-80.4,0),(q*67.533,-75.831,0),(q*61.496,-75.831,0),
             (q*61.496,-61.59,0),(q*66.225,-61.59,0),(q*66.225,-57.441,0)]
        yield 'E-bridge-%+d'%q,[(0.,68.412,18),(0,87.85,18),(q*28.945,87.85,18),(q*28.945,76.63,18),
            (q*31.404,76.63,18),(q*31.404,78.462,18),(q*31.404,94.212,9),
            (q*31.404,96.073,9),(q*35.319,96.073,9),(q*35.319,80.399,9),
            (q*39.92,80.399,9),(q*39.92,74.319,9),(q*46.806,74.319,9),(q*46.806,78.676,9)]
        yield 'E-chamber-%+d'%q,[(q*39.92,80.399,9),(q*39.92,115.461,9),(q*49.858,115.461,9),(q*49.858,121.313,9)]
        yield 'E-press-%+d'%q,[(q*35.319,87.85,9),(q*25.171,87.85,9)]
        yield 'E-front-%+d'%q,[(q*35.319,96.073,9),(q*35.319,112.414,9)]
        t=q*78.32
        yield 'F-stair-%+d'%q,[(t,-119.06,9),(t,-104.05,9),(t-1.379,-96.026,9)]+climb(t,-89,9,10)
        yield 'F-than-%+d'%q,[(t+1.379,-93.369,40),(t+1.379,-95.19,40),(t-8.12*q,-95.19,40),
           (t-8.12*q,-89.,40),(q*58.762,-89.,40)]
        yield 'F-recept-%+d'%q,[(t-8.12*q,-89.,40),(t-8.12*q,-82.627,40),
           (q*83.041,-82.627,40),(q*83.041,-51.343,40)]
        yield 'F-food-%+d'%q,[(q*83.041,-75.303,40),(q*58.997,-75.303,40)]
        t=q*69.52
        yield 'H-access-%+d'%q,[(q*67.533,-80.4,0),(q*67.533,-75.816,0),(t+1.379,-75.816,0)]+list(
            reversed(climb(t,-69.739,-12.6,3,.15,.3,14)))+[(q*64.869,-75.113,-12.6),
            (q*64.869,-64.869,-12.6),polar(q*pi/4,88.95,-12.6)]
    yield 'E-spine',[(0.,68.412,18),(0.,101.297,18)]
    yield 'F-banquet',[(-58.762,-89.,40),(58.762,-89.,40)]
    yield 'F-kitchen',[(0,-89.,40),(0.,-75.163,40)]
    # Small Hall • side approaches, full lower/upper ring and stair samples.
    def small(pts):return shift(0.,118.,9.,pts)
    for i in (2,7,14,15,22,27):
        a=pi/2+(i+.5)*pi/30
        yield 'D-in-%02d'%i,small([polar(a,77.432,0),polar(a,61.621,0)])
    for k in (0.,9.):yield 'D-ring-%d'%k,small(arc(pi/2+.055,1.5*pi-.055,59.57 if not k else 61.639,k,126))
    for i in range(1,12):
        a=pi/2+i*pi/12
        yield 'D-stalls-%02d'%i,small([polar(a,61.639,0.),polar(a,52.43,0.),polar(a,41.4225,5.04),polar(a,39.737,5.04)])
    for i in range(1,14):
        a=pi/2+i*pi/14
        yield 'D-gallery-%02d'%i,small([polar(a,61.639,9.),polar(a,58.032,9.),polar(a,53.223,12.78),polar(a,51.647,12.78)])
    for i in (4,11,19,26):
        a=pi/2+i*pi/30
        for s in (-1.,1.):
            r=69.048-s*1.368
            yield 'D-side-%02d-%+d'%(i,s),small([polar(a,r,0,-9.943),polar(a,r,0,-8.67),polar(a,r,9,8.67),polar(a,r,9,9.455)])
    # Artist circulation and technical rooms.
    for j in range(3):
        h=-12.6+4.2*j
        for r in (76.823,89.44):yield 'H%dring%.1f'%(j,r),arc(0.,TAU,r,h,167)
        for n in range(48):
            a=n*TAU/48
            yield 'H%d/%02d'%(j,n),[polar(a,89.44,h),polar(a,76.823,h)]
    for i in range(8):
        a=(i+.5)*TAU/8
        yield 'H-pit-%d'%i,[polar(a,76.823,-12.6),polar(a,21.716,-12.6)]
    # Transfer outside the cupola; fifteen doorways and the common gallery above.
    a=11*pi/16
    t=[(0.,-68.412,18),(0.,-72.937,18),(2.31,-72.937,18)]
    t+=shift(.931,-78.035,0,rot(pi,climb(0.,0.,18,17,.15,.29)))
    t+=[(-.448,-69.831,69.),(-2.879,-63.036,69.)]
    t+=climb(-1.50,-53.82,69,13,.15,.29)
    t+=[(-.121,-58.227,108.),(-6.182,-58.227,108.),(-6.182,-47.163,108.),(0.,-41.665,108.),(0.,-18.739,108.)]
    yield 'J-lift',rot(a,t)
    yield 'K-terrace',rot(a,[(-.448,-69.831,69.),(5.341,-69.831,69.),(5.341,-85.951,69.),
        (4.836,-88.896,69.),(4.836,-100.03,74.641),(4.836,-102.86,74.641),(19.779,-102.86,74.641)])
    yield 'G-print',[(-9.161,-92.73,9.),(-26.384,-92.73,9.)]
    yield 'J-ring',arc(0.,TAU,25.337,108,112)
    for j in range(16):
        t=a+j*pi/8
        yield 'J-office-%02d'%j,([polar(t,25.337,108),polar(t,33.6,108),polar(t,33.6,108,5.014),polar(t,39.954,108,5.014)] if j==12 else [polar(t,25.337,108),polar(t,36.007,108)])
    for j in range(4):
        t=a+j*pi/2
        yield 'J-conference-%d'%j,[polar(t,25.337,108),polar(t,5.,108)]
# Two-stage acceleration: building coordinates in a 3D voxel dictionary;
# one local BVH per used mesh. Instances share a BVH and carry their own transforms.
grid=defaultdict(list);trees={};totals=Counter()
def vox(lo,hi):
    return product(*(range(math.floor(q/4),math.floor(r/4)+1)for q,r in zip(lo,hi)))
def build():
    global dg
    dg=bpy.context.evaluated_depsgraph_get()
    dg.update()
    for it in dg.object_instances:
        if it.object.type!='MESH':continue
        ob=it.object.original
        if not it.is_instance and ob.hide_render:continue
        if not ob.data.polygons:continue
        key=it.parent.original.name if it.is_instance else ob.name
        m=it.matrix_world.copy();inv=m.inverted()
        bb=list(zip(*(tuple(m@Vector(c))for c in it.object.bound_box)))
        lo=tuple(min(t)-.003 for t in bb);hi=tuple(max(t)+.003 for t in bb)
        item=(lo,hi,key,inv,ob,ob.data.name)
        for k in vox(lo,hi):grid[k].append(item)
        totals['objects_indexed']+=1
        if it.is_instance:totals['instances_indexed']+=1
    print('INDEX',len(grid),dict(totals),flush=True)
def near(p):
    x,y,z=p
    lo=(x-.287,y-.287,z-.466);hi=(x+.287,y+.287,z+2.18)
    seen=set()
    for key in vox(lo,hi):
        for b in grid.get(key,()):
            (x0,y0,z0),(x1,y1,z1)=b[:2]
            if x0>hi[0]or x1<lo[0]or y0>hi[1]or y1<lo[1]or z0>hi[2]or z1<lo[2]or id(b)in seen:continue
            seen.add(id(b));yield b
def fire(choices,p,q):
    totals['rays']+=1;dist=1.0001;pick=None
    for lo,hi,key,inv,ob,name in choices:
        x=inv@p;y=inv@q-x;length=y.length
        if length<1e-8:continue
        if name not in trees:trees[name]=BVH.FromObject(ob,dg,deform=False)
        uv,normal,face,L=trees[name].ray_cast(x,y,length)
        if L is None:continue
        totals['contacts']+=1
        t=L/length
        if t<dist:pick=(key,tuple(p+(q-p)*t));dist=t
    return pick
def scale(p):return [round(q,3) for q in p]
def survey(name,pts):
    under=Vector((0,0,-.413));lift=Vector((0,0,.351))
    length=0;issues=[];tested=0;limit=0.
    for p,q in zip(pts,pts[1:]):
        p=Vector(p);q=Vector(q)
        v=q-p;size=v.length
        if size<1e-6:continue
        n=ceil(size/opts.step)
        off=Vector((v.y,-v.x,0));off.normalize();off*=.226
        for i in range(n+1):
            base=p+v*(i/n);local=list(near(base));tested+=1
            fail=[]
            for dx in (off,Vector((0,0,0)),-off):
                pos=base+dx
                floor=fire(local,pos+lift,pos+under)
                if not floor:fail.append(('no_floor',None,scale(pos)));continue
                delta=floor[1][2]-pos.z
                if abs(delta)>.231:
                    fail.append(('floor-%.2f'%delta,floor[0],scale(floor[1])));continue
                limit=max(limit,abs(delta))
                h=Vector(floor[1])
                obstruction=fire(local,h+Vector((0,0,.269)),h+Vector((0,0,1.933)))
                if obstruction:fail.append(('vertical',obstruction[0],scale(obstruction[1])))
            for level in (.461,1.063,1.621):
                a=base+Vector((0,0,level));obs=fire(local,a-off,a+off)
                if obs:fail.append(('lateral',obs[0],scale(obs[1])))
                if i:
                    obs=fire(local,a-v/n,a)
                    if obs:fail.append(('longitudinal',obs[0],scale(obs[1])))
            if fail:
                totals['stations_failed']+=1
                for kind,ob,c in fail:
                    if not any(x['obstacle']==ob and x['kind']==kind and x['idx']==tested for x in issues[-8:]):
                        issues.append(dict(idx=tested,kind=kind,p=scale(base),obstacle=ob,hit=c))
        length+=size
    totals['stations']+=tested;totals['length']+=length
    if issues:print('CHECK',name,len(issues),issues[0],flush=True)
    return dict(name=name,polyline=[scale(t)for t in pts],length_m=round(length,3),stations=tested,max_support_offset_m=round(limit,4),hits=issues)
def main():
    start=time.time();build();results=[]
    for label,path in plans():
        if opts.groups and label[0]not in opts.groups:continue
        results.append(survey(label,path))
        if len(results)%30==0:print('VISITS',len(results),len(trees),dict(totals),round(time.time()-start,1),flush=True)
    errors=sum(bool(x['hits'])for x in results)
    doc=dict(method='Static, non-regulatory spot checks on scripted centre lines. Three supports, three vertical rays to 1.933 m, transverse/longitudinal bands. Not exhaustive.',step_m=opts.step,half_width_m=.226,
        tested=len(results),flagged=errors,summary=dict(totals),routes=results)
    opts.output.parent.mkdir(exist_ok=True,parents=True)
    opts.output.write_text(json.dumps(doc,ensure_ascii=False,indent=1),encoding='utf-8')
    print('RESULT',len(results),'flagged',errors,'Checks',dict(totals),round(time.time()-start,1),flush=True)
    if opts.strict and errors:raise RuntimeError('Inspect routes JSON')
if __name__=='__main__':main()

