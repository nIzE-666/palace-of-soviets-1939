# -*- coding:utf-8 -*-
"""Optional overlay for one of ten pre-checked itineraries; not an animation.
Create a NEW copy with a selectable viewport curve above the walking line.
The original .blend and the original exterior scene remain unchanged.
"""
from pathlib import Path
import sys,bpy,argparse,os
from math import pi,sin,cos
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
from walks import Graph,MARKS,ITINS,read_files
from programme import HOUSE
p=argparse.ArgumentParser()
p.add_argument('--output',required=True,type=Path)
p.add_argument('--pick',type=int,choices=range(1,11),default=1)
p.add_argument('--reference',type=Path,default=Path(__file__).resolve().parent.parent/'reference')
o=p.parse_args(sys.argv[sys.argv.index('--')+1:])
o.output=o.output.resolve()
if o.output.exists() or o.output.suffix.lower()!='.blend':raise FileExistsError('Choose a new .blend filename.')
if o.output==Path(bpy.data.filepath).resolve():raise ValueError('Pass a separate path for the annotated copy.')
g=Graph(read_files(o.reference));code,title,marks=ITINS[o.pick-1]
t=g.tour(marks)
s=bpy.data.scenes[HOUSE];bpy.context.window.scene=s
name='МАРШРУТ '+code
if s.collection.children.get(name):raise ValueError('Start with a fresh Interior file.')
c=bpy.data.collections.new(name);s.collection.children.link(c)
c.hide_render=True
c['Описание']=title
c['Порядок']=' → '.join(marks)
c['Метры']=t['metres']
c['Примечание']='Цветная линия проходит условно на 0,28 м выше контрольной ломаной. Скрыта в рендере.'
def mat(nm,rgb):
    m=bpy.data.materials.new(nm);m.diffuse_color=(*rgb,1)
    m.use_nodes=True;a=m.node_tree.nodes;links=m.node_tree.links
    for node in list(a):a.remove(node)
    out=a.new('ShaderNodeOutputMaterial')
    node=a.new('ShaderNodeEmission')
    node.inputs[0].default_value=(*rgb,1.);node.inputs[1].default_value=4.
    links.new(node.outputs[0],out.inputs['Surface'])
    return m
sea=mat('Маршрут • бирюза',(.009,.704,.623));amber=mat('Маршрут • янтарь',(1.,.405,.028))
def line(name,parts,material,r=.058):
    d=bpy.data.curves.new(name,'CURVE');d.dimensions='3D';d.resolution_u=1
    d.fill_mode='FULL';d.bevel_depth=r;d.bevel_resolution=3;d.use_fill_caps=True
    d.materials.append(material)
    for path in parts:
        u=d.splines.new('POLY');u.points.add(len(path)-1)
        for v,(x,y,z)in zip(u.points,path):v.co=(x,y,z,1.)
    ob=bpy.data.objects.new(name,d);c.objects.link(ob)
    ob.hide_render=True;ob.show_in_front=True;ob.color=material.diffuse_color
    return ob
guide=[(x,y,z+.28)for x,y,z in t['polyline']]
main=line(name+' • '+title,[guide],sea)
for i,key in enumerate(marks):
    x,y,z=g.marks[key]
    stem=[(x,y,z+.28),(x,y,z+1.403)]
    ring=[(x+.45*sin(j*pi/16),y+.45*cos(j*pi/16),z+.28)for j in range(33)]
    ob=line('%02d  %s  %s'%(i+1,key,MARKS[key][2]),[stem,ring],amber,.047)
    ob['Станция']=key;ob['Название']=MARKS[key][2];ob['Номер']=i+1
# The user can toggle this one collection in the outliner. No frame keys.
for a in bpy.context.screen.areas:
    if a.type=='VIEW_3D':
        sp=a.spaces.active;sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
        sp.region_3d.view_perspective='ORTHO'
        from mathutils import Euler
        sp.region_3d.view_rotation=Euler((0.,0.,0.)).to_quaternion()
        lo=Vector(tuple(min(q[j]for q in guide)for j in range(3)))
        hi=Vector(tuple(max(q[j]for q in guide)for j in range(3)))
        sp.region_3d.view_location=(lo+hi)*.5
        sp.region_3d.view_distance=max(58.,.9561*(hi.x-lo.x),1.332*(hi.y-lo.y))
o.output.parent.mkdir(exist_ok=True,parents=True)
bpy.ops.wm.save_as_mainfile(filepath=str(o.output),compress=True,copy=True,check_existing=True)
print('WALK',code,title,len(guide),len(c.objects),t['metres'],'m',flush=True)
