# -*- coding:utf-8 -*-
"""Independent consistency check for a saved maquette, Blender 4.3.x.
Not a byte-for-byte check on .blend containers: session IDs, paths, previews
and compression may change. Static shape hashes ignore labels, draw material
and shared-vs-private data, but include position, topology, smooth flags and
visibility of EVERY placed mesh. Use the separate action, camera, finish,
label and sky digests to diagnose other differences. Not a pixel guarantee.
  blender -b out/Palace-of-Soviets-1939.blend -P src/fingerprint.py
"""
import bpy, os, json, hashlib, struct
from pathlib import Path
import numpy as np

def pack(obj):
    return json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'),
                      allow_nan=False).encode('utf-8')
def sha(buf):
    return hashlib.sha256(buf).hexdigest()
def seal(items):
    return sha(b'\x00'.join(sorted(pack(x)for x in items)))
def buffer(rows,attr,count,dtype):
    a=np.empty(len(rows)*count,dtype=dtype)
    rows.foreach_get(attr,a)
    return a.tobytes()
def f32(a):
    return np.asarray(a,dtype='<f4').tobytes()
def shape(mesh):
    h=hashlib.sha256()
    h.update(struct.pack('<4I',len(mesh.vertices),len(mesh.edges),len(mesh.loops),len(mesh.polygons)))
    for rows,attr,n,d in ((mesh.vertices,'co',3,'<f4'),
                   (mesh.loops,'vertex_index',1,'<i4'),(mesh.polygons,'loop_start',1,'<i4'),
                   (mesh.polygons,'use_smooth',1,'?')):
        h.update(buffer(rows,attr,n,d))
    # Blender's mesh update may emit the SAME edges in a different order
    # with a different thread count. Preserve incidence and multiplicity,
    # not the implementation-dependent edge list permutation.
    pairs=np.frombuffer(buffer(mesh.edges,'vertices',2,'<i4'),dtype='<u4').reshape(-1,2)
    lo=np.minimum(pairs[:,0],pairs[:,1]).astype('<u8')
    hi=np.maximum(pairs[:,0],pairs[:,1]).astype('<u8')
    ids=(lo<<32)|hi
    ids.sort()
    h.update(ids.tobytes())
    return h.hexdigest()

def coerce(x):
    if x is None or isinstance(x,(str,int,float,bool)):return x
    if isinstance(x,bpy.types.ID):return [x.bl_rna.identifier,x.name]
    try:return [coerce(t)for t in x]
    except TypeError:return x.bl_rna.identifier

def nodes(block):
    if not block.use_nodes:return None
    t=block.node_tree
    records=[]
    for n in t.nodes:
        record=[n.name,n.bl_idname,bool(n.mute)]
        for attr in ('operation','blend_type','axis','convert_from','convert_to','image',
                     'noise_dimensions','noise_type','offset','offset_frequency',
                     'squash','squash_frequency','interpolation','extension',
                     'distribution','projection','normalize','use_clamp','vector_type'):
            if hasattr(n,attr):record.append((attr,coerce(getattr(n,attr))))
        for i,d in enumerate(n.inputs):
            if not d.is_linked:record.append((i,d.identifier,coerce(getattr(d,'default_value',None))))
        if hasattr(n,'color_ramp'):
            record.append((n.color_ramp.interpolation,[(e.position,list(e.color))for e in n.color_ramp.elements]))
        records.append(record)
    links=[(e.from_node.name,e.from_socket.identifier,e.to_node.name,e.to_socket.identifier)for e in t.links]
    return seal(records),seal(links)
def curves(block):
    a=getattr(block,'animation_data',None)
    if not a or not a.action:return []
    rows=[]
    for c in a.action.fcurves:
        points=c.keyframe_points
        points_hash=sha(b''.join(buffer(points,k,2,'<f4')for k in ('co','handle_left','handle_right')))
        interpolation=sha(pack([(p.interpolation,p.easing)for p in points]))
        rows.append((c.data_path,c.array_index,c.extrapolation,bool(c.mute),len(points),points_hash,interpolation))
    return seal(rows)
def make():
    s=bpy.context.scene
    s.frame_set(s.frame_start)
    # The inactive scene loaded with a different active scene can have identity-valued
    # raw matrices even when all transforms are preserved. Compare evaluated truth.
    dg=bpy.context.evaluated_depsgraph_get();dg.update()
    shapes={};indices={};looks=[];cameras=[];lamps=[];objects=[];labels=[]
    actions=[('scene',curves(s)),('world',curves(s.world))]
    for ob in s.objects:
        mat=sha(f32(ob.evaluated_get(dg).matrix_world));conditions=(ob.hide_render,ob.hide_viewport)
        tags=sorted(c.name for c in ob.users_collection)
        labels.append((ob.name,ob.type,mat,tags))
        ac=curves(ob)
        if ac:actions.append(('ob',ob.name,ac))
        if ob.type=='MESH':
            m=ob.data
            if m not in shapes:
                shapes[m]=shape(m)
                indices[m]=sha(buffer(m.polygons,'material_index',1,'<i4'))
            key=shapes[m],mat,conditions
            objects.append(key)
            looks.append((key,indices[m],[x.material.name if x.material else None for x in ob.material_slots]))
        elif ob.type=='CAMERA':
            c=ob.data
            cameras.append((ob.name,mat,c.lens,c.shift_x,c.shift_y,c.clip_start,c.clip_end,
                c.type,c.sensor_width,c.sensor_height,c.sensor_fit,c.ortho_scale,curves(c)))
        elif ob.type=='LIGHT':
            v=ob.data
            lamps.append((ob.name,mat,v.type,v.energy,tuple(v.color),getattr(v,'angle',None),nodes(v),curves(v)))
    seq=sorted((k.frame,k.name,k.camera.name if k.camera else '-')for k in s.timeline_markers)
    mats=[(m.name,m.get('material_ID',''),tuple(m.diffuse_color),nodes(m))for m in bpy.data.materials if not m.name.startswith('ИН·')]
    hdr=[(p.name,sha(p.packed_file.data))for p in bpy.data.images if p.packed_file]
    return {'protocol':2,'blender':bpy.app.version_string,'base_frame':s.frame_start,
        'placed_meshes':len(objects),'mesh_datablocks':len(shapes),'forms':len(set(shapes.values())),
        'materials':len(mats),'cameras':len(cameras),'frame_count':s.frame_end+1-s.frame_start,
        'sha256':{'forms_transforms':seal(objects),'labels_placement':seal(labels),
         'assigned_materials':seal(looks),'material_graphs':seal(mats),
         'camera_data_and_markers':seal(cameras+[seq]),
         'object_and_scene_motion':seal(actions),'lights_and_sky':seal(lamps+[nodes(s.world)]),
         'packed_textures':seal(hdr)}}
if __name__=='__main__':
    out=Path(os.environ.get('DS_DIGEST',str(Path(__file__).resolve().parent.parent/'logs'/'fingerprint.json')))
    data=make()
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    print('FINGERPRINT',data['placed_meshes'],'placed meshes, shapes',data['sha256']['forms_transforms'],flush=True)

