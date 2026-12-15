# -*- coding:utf-8 -*-
"""Cross-check preserved v1.3 and the actual Geometry Nodes output.
The metrics refer to separate closed solids, not a Boolean union or code clearance.
"""
import os,sys,json,bpy,argparse,hashlib,numpy as np
from pathlib import Path
from collections import Counter
SRC=Path(__file__).resolve().parent
sys.path.insert(0,str(SRC))
from programme import *
import frozen
p=argparse.ArgumentParser()
p.add_argument('--output',type=Path,required=True)
p.add_argument('--work',action='store_true')
p.add_argument('--only-fingerprint',action='store_true')
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
save=a.output
res={};errors=[]
def test(v,name,*args):
    if not v:errors.append([name,*args]);print('PROBLEM:',name,args,flush=True)
def checkpoint():
    save.parent.mkdir(parents=True,exist_ok=True)
    save.write_text(json.dumps(dict(**res,errors=errors),ensure_ascii=False,indent=2),encoding='utf-8')
def begin():
    native=bpy.context.scene
    test(native.name==HOUSE,'Wrong active scene',native.name)
    test(len(bpy.data.scenes)==2,'Scene count',len(bpy.data.scenes))
    for nm in ['00 · Интерьеры','01 · Реестр зон','02 · Видовые точки','03 · Источники']:
        test(nm in bpy.data.texts and len(bpy.data.texts[nm].as_string())>400,'Missing guide',nm)
    res['internal_texts']={q.name:frozen.sha(q.as_string().encode())for q in bpy.data.texts if q.name.startswith(('00 ·','01 ·','02 ·','03 ·'))}
    reference=json.loads((SRC/'exterior-reference.json').read_text())
    old=bpy.data.scenes[EXTNAME];s=bpy.data.scenes[HOUSE]
    bpy.context.window.scene=old
    proof=frozen.make()
    same={k:reference['sha256'][k]==v for k,v in proof['sha256'].items()}
    res['exterior_match']=same
    print('REFERENCE',same,flush=True)
    for k,v in same.items():test(v,'v1.3 mismatch',k,proof['sha256'][k])
    test(not(set(old.objects)&set(s.objects)),'Shared objects')
    test(not({o.data for o in old.objects if o.type=='MESH'}&{o.data for o in s.objects if o.type=='MESH'}),'Shared exterior geometry')
    test(not bpy.data.libraries,'Linked libraries')
    bpy.context.window.scene=s;s.frame_set(1)
    res['reference_protocol']=proof['protocol'];res['blender']=bpy.app.version_string
    checkpoint();return s
def geom(s):
    meshes={o.data for o in s.objects if o.type=='MESH'}
    stat=Counter();hlist={};openEdges=deg=badv=0
    for me in sorted(meshes,key=lambda m:m.name):
        sz=len(me.vertices);npf=len(me.polygons);stat['vertices']+=sz;stat['polygons']+=npf
        if not npf:
            hlist[me]=frozen.shape(me);stat['point_sets']+=1
            continue
        stat['mesh_shapes']+=1
        xyz=np.empty(sz*3,dtype='<f4');me.vertices.foreach_get('co',xyz)
        test(np.isfinite(xyz).all(),'Nonfinite coordinates',me.name)
        k=len(me.loops)
        idx=np.empty(k,dtype='<i4');me.loops.foreach_get('vertex_index',idx)
        eid=np.empty(k,dtype='<i4');me.loops.foreach_get('edge_index',eid)
        start=np.empty(npf,dtype='<i4');me.polygons.foreach_get('loop_start',start)
        ends=np.r_[start[1:],k]-1
        stop=np.roll(idx,-1);stop[ends]=idx[start]
        ct=np.bincount(eid,minlength=len(me.edges))
        dirn=np.bincount(eid,weights=(stop>idx)*2-1,minlength=len(me.edges))
        nc=int(np.count_nonzero(ct!=2));bad=int(np.count_nonzero(dirn))
        openEdges+=nc;badv+=bad
        test(not nc and not bad,'Edge count/orientation',me.name,nc,bad)
        areas=np.empty(npf,dtype='<f4');me.polygons.foreach_get('area',areas)
        errs=np.where(areas<1.e-11)[0]
        if len(errs):test(False,'zero area',me.name,len(errs),errs[:10].tolist())
        deg+=len(errs)
        test(all(m and m.name.startswith('ИН·') for m in me.materials),'Missing or external material',me.name)
        stat['closed_triangles']+=int(len(me.loop_triangles))
        h=hashlib.sha256(frozen.shape(me).encode())
        h.update(frozen.buffer(me.polygons,'material_index',1,'<i4'))
        for m in me.materials:h.update(m.name.encode('utf8'))
        hlist[me]=h.hexdigest()
    labels=[];repeated=0
    for ob in s.objects:
        lane=(ob.name,ob.type,ob.get('Зона'),ob.get('Группа'),tuple(c.name for c in ob.users_collection),ob.hide_render,ob.hide_viewport)
        mat=frozen.sha(frozen.f32(ob.matrix_world))
        if ob.type=='MESH':
            extra=[hlist[ob.data]]
            if ob.get('Число экземпляров'):
                ang=ob.data.attributes['angle'].data
                extra.extend([frozen.sha(frozen.buffer(ang,'value',1,'<f4')),ob.get('Модуль')])
            elif not ob.hide_render:
                repeated+=len(ob.data.loop_triangles)
        elif ob.type=='CAMERA':
            extra=[ob.data.lens,ob.data.shift_y,ob.get('Кадр'),ob.get('Код вида')]
        elif ob.type=='LIGHT':extra=[ob.data.energy,tuple(ob.data.color),ob.data.size,ob.data.shape]
        else:extra=[]
        labels.append((lane,mat,extra))
    stat['objects']=len(s.objects);stat['uninstanced_triangles']=repeated
    stat['bad_edge_pairs']=openEdges;stat['zero_area']=deg;stat['orientation_errors']=badv
    res['mesh_statistics']=dict(stat);res['placements_sha256']=frozen.seal(labels)
    res['material_graphs_sha256']=frozen.seal([(m.name,tuple(m.diffuse_color),frozen.nodes(m))for m in bpy.data.materials if m.name.startswith('ИН·')])
    print('GEOMETRY',res['mesh_statistics'],flush=True)
    checkpoint()
def seating(s):
    dg=bpy.context.evaluated_depsgraph_get();dg.update()
    arrays={o.name:o for o in s.objects if o.get('Число экземпляров')}
    expect={name:len(o.data.vertices) for name,o in arrays.items()}
    seen=Counter();nt=seenT=0;placements={k:[]for k in arrays}
    for item in dg.object_instances:
        if not item.is_instance or not item.parent:continue
        p=item.parent.original
        if p.name not in expect:continue
        seen[p.name]+=1;seenT+=len(item.object.data.loop_triangles)
        placements[p.name].append(tuple(item.matrix_world.translation))
    capacity=Counter();drift=[]
    for name,n in expect.items():
        ob=arrays[name]
        test(seen[name]==n==ob.get('Число экземпляров'),'Realised count',name,seen[name],n)
        if ob.get('Сектор вместимости'):capacity[ob['Сектор вместимости']]+=seen[name]
        if n==seen[name]:
            expected=np.array([tuple(ob.matrix_world@v.co) for v in ob.data.vertices])
            found=np.array(placements[name])
            q=np.max(np.abs(expected-found))
            if q>.0001:
                # The dependency graph is not required to preserve point order.
                def sort(b):return b[np.lexsort(np.round(b.T,4))]
                q=np.max(np.abs(sort(expected)-sort(found)))
            drift.append(float(q));test(q<.0001,'GN transform drift',name,float(q))
    ideal={'Большой':21000,'Малый':6000,'Союз':1200,'Национальности':1200,'Банкет':2000}
    if not a.work:test(ideal==dict(capacity),'Capacity',dict(capacity))
    res['instances']={'arrays':len(expect),'expected':sum(expect.values()),'realised':sum(seen.values()),
        'seats':dict(capacity),'max_difference_m':max(drift,default=0.),'placed_triangles':seenT,
        'total_scene_triangles_with_instances':seenT+res['mesh_statistics']['uninstanced_triangles']}
    print('INSTANCES',res['instances'],flush=True);checkpoint()
def cameras(s):
    views=[o for o in s.objects if o.type=='CAMERA']
    ids=sorted([o.get('Код вида',-1) for o in views])
    test(len(set(ids))==len(ids)==len(s.timeline_markers),'Views')
    test(ids==list(range(1,len(ids)+1)),'Sequential IDs',ids)
    for m in s.timeline_markers:
        s.frame_set(m.frame)
        test(s.camera==m.camera and m.camera.get('Кадр')==m.frame,'Marker',m.frame)
        test(m.camera.name in s.objects,'Marker camera outside',m.frame)
    s.frame_set(1)
    t={o.get('Зона')for o in s.objects if o.type=='MESH'and not o.hide_render}
    z={c.get('Зона')for c in bpy.data.collections if c.get('Зона')in ZONES}
    for c in bpy.data.collections:
        if c.get('Зона')in z:
            for key in ('Основание','А • В источнике','П • Чтение плана','И • Интерпретация','? • Неизвестно'):
                test(bool(c.get(key)),'Missing annotation',c.name,key)
    if not a.work:test(set(ZONES)==z and z<=t,'Zones unused',sorted(set(ZONES)-t))
    res['cameras']=len(ids);res['zones']=sorted(z);res['area_lights']=sum(o.type=='LIGHT' for o in s.objects)
    print('VIEWS',len(ids),len(z),res['area_lights'],flush=True);checkpoint()
s=begin()
if not a.only_fingerprint:
    geom(s);seating(s);cameras(s)
print('INSPECTION',len(errors),'failures',flush=True)
if errors:raise RuntimeError('See JSON results')

