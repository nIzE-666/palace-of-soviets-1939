# -*- coding:utf-8 -*-
"""Test framing against actual evaluated solids, including GN instances.
Samples first hits, before transparency, DOF and shader evaluation. This is
a conservative dependency aid for proofing, not an occlusion guarantee."""
from mathutils import Vector
from collections import Counter,defaultdict
from math import floor,ceil
from pathlib import Path
import sys,bpy,time,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import routes as rb
from routes import opts,build,grid,trees,BVH
def sight(O,N,far=550.):
    cell=[floor(t/4)for t in O];delta=[1 if x>=0 else -1 for x in N]
    invD=[1/x if abs(x)>1.e-10 else 1e12 for x in N]
    next_=[((i+(d>0))*4-u)*w for i,d,u,w in zip(cell,delta,O,invD)]
    step=[abs(v)*4 for v in invD]
    seen=set();best=far;item=None
    for _ in range(270):
        for b in grid.get(tuple(cell),()):
            h=id(b)
            if h in seen:continue
            seen.add(h)
            lo,hi,key,inv,ob,mesh=b
            t1=0.;t2=best
            for j in (0,1,2):
                x=(lo[j]-O[j])*invD[j];y=(hi[j]-O[j])*invD[j]
                if x>y:x,y=y,x
                if t1<x:t1=x
                if t2>y:t2=y
                if t1>t2:break
            else:
                a=inv@O;d=inv@(O+N*best)-a
                if mesh not in trees:trees[mesh]=BVH.FromObject(ob,rb.dg,deform=False)
                ln=d.length
                if ln<1e-6:continue
                pt,n,f,t=trees[mesh].ray_cast(a,d,ln)
                if t is not None:
                    best*=t/ln;item=key
        a=0 if next_[0]<next_[1] else 1
        if next_[2]<next_[a]:a=2
        if next_[a]>best+.001:break
        cell[a]+=delta[a];next_[a]+=step[a]
    return item,best
def inspect():
    t=time.monotonic();build();s=bpy.context.scene;checks=[];blanks=0
    cams=sorted([o for o in s.objects if o.type=='CAMERA'],key=lambda c:c['Код вида'])
    w=round(1/max(.006,opts.step));h=round(w*5/8)
    for c in cams:
        k=c['Зона']
        if opts.groups and k[0]not in opts.groups:continue
        m=c.matrix_world
        vv=c.data.view_frame(scene=s);x0,x1=min(v.x for v in vv),max(v.x for v in vv)
        y0,y1=min(v.y for v in vv),max(v.y for v in vv)
        origin=m.translation;rot=m.to_3x3();ids=Counter();surfaces=Counter();dists=[];holes=[]
        for i in range(w):
            for j in range(h):
                d=rot@Vector((x0+(x1-x0)*(i+.048)/(w-.904),y0+(y1-y0)*(j+.048)/(h-.904),vv[0].z));d.normalize()
                name,depth=sight(origin+d*c.data.clip_start,d)
                if name is None:
                    blanks+=1;holes.append([i,j]);continue
                ids[s.objects[name].get('Зона','?') if name in s.objects else '?']+=1
                surfaces[name]+=1;dists.append(depth+.062)
        checks.append(dict(id=c['Код вида'],zone=k,view=c.name,hits=dict(ids),samples=w*h,sky=len(holes),
                nearest=round(min(dists,default=0.),4),farthest=round(max(dists,default=0.),3),
                first_sky=holes[:6],subjects=surfaces.most_common(14)))
        print('FRAME',c.name,'sky',len(holes),'areas',dict(ids),'t',round(time.monotonic()-t,1),flush=True)
    doc=dict(note='Uniform screen sampling. Primary geometric hits, before transparency or shader effects.',width=w,height=h,tests=w*h*len(checks),background_hits=blanks,frames=checks)
    opts.output.write_text(json.dumps(doc,ensure_ascii=False,indent=1),encoding='utf-8')
    print('DONE',doc['tests'],'hits against sky',blanks,'seconds',round(time.monotonic()-t,1))
if __name__=='__main__':inspect()

