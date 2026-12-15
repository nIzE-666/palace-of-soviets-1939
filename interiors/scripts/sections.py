# -*- coding:utf-8 -*-
"""Plane intersections of the evaluated interior. No source files changed.
In Blender 4.3.2 run after the model, with -- --output cuts.npz .
Coordinates of strokes stored as 1/1000 model metre, int32. Named NPZ keys:
    <PLANE>_<ZONE>_<B or I> : ordinary mesh or evaluated instance, N×4
    _seats_<ZONE> : seat anchors X,Y,Z (m) + horizontal chair x vector (unit)
    _planes : UTF-8 text with equations, bases and statistics as a uint8 array.
This is a sample through loose 3D parts, not a working or historical plan.
"""
import argparse,bpy,json,sys,time
from pathlib import Path
from math import pi,sin,cos
from collections import defaultdict,Counter
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from programme import HOUSE
p=argparse.ArgumentParser()
p.add_argument('--output',required=True,type=Path)
p.add_argument('--without-arrays',action='store_true')
args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
assert args.output.suffix=='.npz' and not args.output.exists(),'Choose a new .npz file.'
s=bpy.data.scenes[HOUSE];bpy.context.window.scene=s
dg=bpy.context.evaluated_depsgraph_get();dg.update()
t0=time.monotonic()
# n.p = intercept. Project endpoints onto u,v. All bases are orthonormal.
A=11*pi/16
C1=(cos(A),sin(A),0);R1=(sin(A),-cos(A),0)
X=(1,0,0);Y=(0,1,0);Z=(0,0,1)
# A one-millimetre bias avoids coincidence with large horizontal panels.
axial=[
 (Z,X,Y,[('B3',-11.399),('B2',-7.199),('B1',-2.999),('G0',1.201),
  ('G9',10.201),('G18',19.201),('R40',41.201),('T69',70.201),('T74',75.842),('T108',109.201)]),
 (X,Y,Z,[('LONG',.001),('WING',46.728)]),
 (Y,X,Z,[('CROSS',-.001)]),
 (C1,R1,Z,[('SPINE',-.447)]),
]
mats=[np.asarray([u,v,n],dtype=np.float64)for n,u,v,cuts in axial]
planes={key:dict(normal=n,u=u,v=v,dist=dist)for n,u,v,cuts in axial for key,dist in cuts}
def tri(me):
    V=np.empty(len(me.vertices)*3,np.float32)
    me.vertices.foreach_get('co',V);V=V.reshape((-1,3)).astype(np.float64)
    me.calc_loop_triangles()
    F=np.empty(len(me.loop_triangles)*3,np.int32)
    me.loop_triangles.foreach_get('vertices',F)
    return V,F.reshape((-1,3))
def cuts(V,F,z):
    # F rows index the three directed edges of each triangle.
    sign=V[:,2] > z
    sf=sign[F]
    keep=(sf[:,0]!=sf[:,1])|(sf[:,0]!=sf[:,2])
    if not keep.any():return None
    f=F[keep];u=sf[keep]
    i,j=np.nonzero(u!=u[:,[1,2,0]])
    a,b=V[f[i,j]],V[f[i,(j+1)%3]]
    t=((z-a[:,2])/(b[:,2]-a[:,2])).reshape((-1,1))
    xy=a[:,:2]+t*(b[:,:2]-a[:,:2])
    return np.rint(xy*1000.).astype(np.int32).reshape((-1,4))
def clean(a):
    a=np.concatenate(a,axis=0)
    # A face slicing through a vertex can leave an edge shorter than the grid.
    a=a[(a[:,0]!=a[:,2])|(a[:,1]!=a[:,3])]
    flip=(a[:,0]>a[:,2])|((a[:,0]==a[:,2])&(a[:,1]>a[:,3]))
    a[flip]=a[flip][:,[2,3,0,1]]
    return np.unique(a,axis=0)
objects=defaultdict(list);data={};seats=defaultdict(list)
stats=Counter();stage=Counter();kinds=Counter()
for it in dg.object_instances:
    if it.object.type!='MESH':continue
    o=it.object.original
    if (not it.is_instance and o.hide_render) or not len(o.data.polygons):continue
    parent=it.parent.original if it.is_instance else o
    k=parent.get('Зона','')
    assert k,k
    typ='I'if it.is_instance else 'B'
    m=np.asarray(it.matrix_world,dtype=np.float64)[:3]
    if it.is_instance and parent.get('Сектор вместимости'):
        d=m[:2,0];n=np.linalg.norm(d)
        seats[k].append([*m[:,3],*(d/n)])
    stats['indexed']+=1
    if typ=='I' and args.without_arrays:continue
    stats[typ]+=1
    nm=o.data.name
    if nm not in data:data[nm]=o.data
    objects[nm].append((m,k,typ))
    kinds[parent.get('Группа','База')]+=1
print('Object table',dict(stats),len(objects),'distinct meshes',flush=True)
parts=defaultdict(list);batch=0
for name,items in objects.items():
    V,F=tri(data[name]);mn=V.min(axis=0);mx=V.max(axis=0)
    center=(mn+mx)*.5;half=(mx-mn)*.5
    ii=np.stack([x[0] for x in items])
    for B,(_,_,_,pairs) in zip(mats,axial):
        P=B@ii
        mids=(P[:,2,:3]@center)+P[:,2,3];dists=np.abs(P[:,2,:3])@half
        for key,dist in pairs:
            ids=np.flatnonzero(np.abs(mids-dist)<=dists+1.e-7)
            for j in ids:
                _,zone,kind=items[j];m=P[j]
                pts=V@m[:,:3].T+m[:,3]
                u=cuts(pts,F,dist)
                if u is not None:
                    parts[key+'_'+zone+'_'+kind].append(u)
                    stage[key]+=u.shape[0]
    batch+=1
    if batch%200==0:print('mesh',batch,round(time.monotonic()-t0,2),flush=True)
result={}
for key in sorted(parts):
    q=clean(parts.pop(key))
    if len(q):result[key]=q
for k,a in seats.items():result['_seats_'+k]=np.array(a,dtype=np.float64)
for k,v in planes.items():
    p=[u for name,u in result.items()if name.startswith(k+'_')]
    v['segments']=sum(len(q)for q in p)
    assert v['segments']>0,k
    v['bounds_m']=np.round(np.array([np.min([m.reshape((-1,2)).min(axis=0)for m in p],axis=0),np.max([m.reshape((-1,2)).max(axis=0)for m in p],axis=0)],float)/1000,3).tolist()
    print(k,'segments',v['segments'],'bounds',v['bounds_m'],flush=True)
stats['seat_marks']=sum(map(len,seats.values()))
meta=dict(units='mm',planes=planes,stats=stats,arrays=not args.without_arrays)
result['_planes']=np.frombuffer(json.dumps(meta,ensure_ascii=False,sort_keys=True).encode('utf-8'),dtype=np.uint8)
args.output.parent.mkdir(parents=True,exist_ok=True)
np.savez_compressed(args.output,**result)
print(dict(stats),round(time.monotonic()-t0,2),'s',args.output.stat().st_size,'bytes',flush=True)
