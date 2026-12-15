# -*- coding:utf-8 -*-
"""Independent support and spacing checks on the evaluated assembly.
Rays measure sampled ground, not structural support or a crowd simulation.
The small oriented body rectangles model the armrest envelope only."""
import bpy,sys,json,time,math
from pathlib import Path
from collections import Counter,defaultdict
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
from routes import build,near,fire,scale,totals,opts,vox,grid
def corners(p):
    # Broad-phase AABB, extended to cover the four base-plate sample positions.
    x,y,z=p
    lo=(x-.324,y-.324,z-.188);hi=(x+.324,y+.324,z+1.573);seen=set()
    for key in vox(lo,hi):
        for b in grid.get(key,()):
            (x0,y0,z0),(x1,y1,z1)=b[:2]
            if x0>hi[0]or x1<lo[0]or y0>hi[1]or y1<lo[1]or z0>hi[2]or z1<lo[2]or id(b)in seen:continue
            seen.add(id(b));yield b
def sat(delta,U,V,wi,wj,di,dj):
    # Return the minimum projection margin for chairs on the same floor.
    x,y=U;u,v=V
    return min(wi*abs(x.dot(n))+di*abs(y.dot(n))+wj*abs(u.dot(n))+dj*abs(v.dot(n))-abs(delta.dot(n)) for n in [x,y,u,v])
def survey_seats():
    begin=time.time();build()
    dg=bpy.context.evaluated_depsgraph_get();scene=bpy.context.scene
    parents={o.name:o['Сектор вместимости'] for o in scene.objects if o.get('Сектор вместимости')}
    seen=Counter(); maxgap=Counter();minfloor=Counter();stats=Counter()
    issues=[];contact=Counter();contacts=defaultdict(Counter)
    buckets=defaultdict(list);fault=Counter()
    def flag(kind,key,pt,*rest):
        fault[kind]+=1
        if fault[kind]<=240:issues.append([kind,key,scale(pt),*rest])
    for inst in dg.object_instances:
        if not inst.is_instance or not inst.parent:continue
        name=inst.parent.original.name
        if name not in parents:continue
        room=parents[name];seen[room]+=1
        m=inst.matrix_world.copy()
        x,y,z=p=m.translation;guest=room=='Банкет'
        modern=(room=='Большой' and not name.startswith('A3'))
        wid=.464 if modern else .47 if guest else .509
        X=.18 if guest else wid*.355;Y=.159 if guest else .176
        A=m.to_3x3().col[0].normalized();B=m.to_3x3().col[1].normalized()
        XG=(A,B);hw=.5*wid;hd=.206 if guest else .208
        seq=(math.floor(x),math.floor(y),math.floor(z))
        for cell in vox_for_seats(*seq):
            for p2,u2,ww,dd in buckets[cell]:
                d=p-p2
                if abs(d.z)>.063 or d.length_squared>.55:continue
                stats['seat_pairs']+=1
                sep=sat(d,XG,u2,hw,ww,hd,dd)
                if sep>.003:flag('rectangle_overlap',name,p,round(sep,4),scale(p2))
        buckets[seq].append((p.copy(),XG,hw,hd))
        local=[b for b in corners(p) if b[2]not in parents]
        for sx,sy in ((0.,0.),(X,Y),(X,-Y),(-X,-Y),(-X,Y)):
            probe=p+sx*A+sy*B
            hit=fire(local,probe+Vector((0.,0.,.192)),probe-Vector((0,0,.162)))
            stats['support_probes']+=1
            if not hit:flag('unsupported',name,probe);continue
            lab,pos=hit;gap=pos[2]-p.z;contact[lab]+=1;contacts[room][lab]+=1
            maxgap[room]=max(maxgap[room],gap)
            minfloor[room]=min(minfloor[room],gap)
            if abs(gap)>.036:flag('support_height',name,probe,lab,round(gap,3))
        for sx,sy in ((0.,0.),(.172,.13),(.172,-.13),(-.172,.13),(-.172,-.13)):
            query=p+sx*A+sy*B
            obs=fire(local,query+Vector((0,0,.081)),query+Vector((0.,0.,1.569)))
            stats['centre_probes']+=1
            if obs:flag('seated_centre',name,p,obs[0],scale(obs[1]))
    # Optical centre and 4 near-frustum corners must not lie in furniture.
    cameras=[]
    for c in sorted([o for o in scene.objects if o.type=='CAMERA'],key=lambda x:x.name):
        p=c.matrix_world.translation;M=c.matrix_world.to_3x3()
        local=list(near(p))
        tested=Counter()
        for v in list(c.data.view_frame(scene=scene))+[Vector((0,0,-1))]:
            v.normalize();q=p+M@v*.17
            obs=fire(local,p,q);stats['lens_probes']+=1
            if obs:tested[obs[0]]+=1
        if tested:cameras.append([c.name,dict(tested)])
    if sum(seen.values())!=31400:fault['seat_total']+=1
    doc=dict(note='Evaluated Geometry Nodes. Five probes at nominal base; five central clearance probes from 0.081 to 1.569 m above base; nominal 2D armrest windows at same elevation. Not a code-compliance check.',counts=dict(seen),
        tests=dict(stats),support_high_m=dict(maxgap),support_low_m=dict(minfloor),faults=dict(fault),examples=issues,near_lens=cameras,
        surfaces={room:c.most_common()for room,c in contacts.items()})
    opts.output.write_text(json.dumps(doc,ensure_ascii=False,indent=1),encoding='utf-8')
    print('SEATS',dict(seen),dict(stats),dict(fault),flush=True)
    print('SUPPORT',dict(minfloor),dict(maxgap),flush=True)
    print('OPTICS',cameras[:15],flush=True)
    print('ELAPSED',round(time.time()-begin,2),flush=True)
    if opts.strict and (fault or cameras):raise RuntimeError('Inspect seating and close views')
def vox_for_seats(x,y,z):
    for a in range(x-1,x+2):
        for b in range(y-1,y+2):
            for c in range(z-1,z+2):yield (a,b,c)
if __name__=='__main__':survey_seats()

