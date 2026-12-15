# -*- coding:utf-8 -*-
"""Placement, groups, arrays, lighting and static cameras for the study."""
from atelier import *
from programme import *
import numpy as np
import json,hashlib
MODEL=Path(__file__).resolve().parent
ORIGINAL=bpy.data.scenes.get(EXTNAME)
meta={};cues={};counts={};masters={};seat_clouds=[];footprints=[];fixtures=[]
DRAFT=int(os.environ.get('PAL_DRAFT','0'))
all_views=[]
def digest(path):
    h=hashlib.sha256()
    with Path(path).open('rb')as fp:
        for q in iter(lambda:fp.read(1<<20),b''):h.update(q)
    return h.hexdigest()
def public(mesg):return mesg.encode('utf-8')[:61].decode('utf-8','ignore')
def getmesh(key,build):
    if key not in masters:
        x=build()
        masters[key]=x.mesh(public('ИН· '+key))if isinstance(x,Geo)else x
    return masters[key]
def root(k):
    if k not in meta:
        if k not in ZONES:raise KeyError(k)
        t=ZONES[k];name=ROOTS[k[0]]+'/'+k+' · '+t['title'];meta[k]=name
        c=group(name)
        for a,b in [('Основание','ref'),('А • В источнике','archive'),('П • Чтение плана','plan'),('И • Интерпретация','art'),('? • Неизвестно','unknown')]:
            c[a]=t[b]
        c['Зона']=k
    return meta[k]
def unit(k,kind):
    return root(k)+('/'+kind if kind else '')
def prop(ob,k,kind):
    if ob:
        ob['Зона']=k;ob['Группа']=kind or 'Ограждения'
    return ob
def polar(a,r,d=0):
    return (r*sin(a)+d*cos(a),-r*cos(a)+d*sin(a))
def ring_mesh(r0,r1,a,b,h0,h1,m,n=48):
    g=Geo();g.sector(0,0,r0,r1,a,b,h0,h1,m,n);return g
def inv(o):return tuple(-x for x in o)
def material_copy(name,key,source_key='pearl',alt='honey'):
    def build():
        mesh=ORIGINAL.objects[name].data.copy();mesh.name='ИН· '+key
        for j,m in enumerate(mesh.materials):
            mesh.materials[j]=materials[alt if m.get('material_ID') in ('raise','brass','sculpt','medal','gold')else source_key]
        return mesh
    return getmesh(key,build)
def prepare_scene():
    s=bpy.data.scenes.new(HOUSE);bpy.context.window.scene=s
    s.unit_settings.system='METRIC';s.unit_settings.scale_length=1
    s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=64;c.preview_samples=12
    c.use_animated_seed=False;c.seed=1939;c.use_adaptive_sampling=True;c.adaptive_threshold=.024
    c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=3;c.transmission_bounces=3
    c.transparent_max_bounces=4;c.sample_clamp_indirect=3;c.blur_glossy=.74
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='ACCURATE'
    if hasattr(c,'denoising_quality'):c.denoising_quality='HIGH'
    c.denoising_input_passes='RGB_ALBEDO_NORMAL'
    if hasattr(c,'use_light_tree'):c.use_light_tree=True
    if hasattr(c,'use_auto_tile'):c.use_auto_tile=False
    s.render.resolution_x=1920;s.render.resolution_y=1200;s.render.resolution_percentage=100
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8';s.render.image_settings.color_mode='RGB'
    s.render.filepath='//Interior/Study-'
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-1.79
    s.world=bpy.data.worlds.new('ИН· свет за окнами');s.world.use_nodes=True
    bg=s.world.node_tree.nodes.get('Background');bg.inputs['Color'].default_value=(.56,.741,.92,1.0)
    bg.inputs['Strength'].default_value=1.24
    s['Подлинность']='Частичная визуальная реконструкция • не технический проект'
    s['Оси']=AXIS;s['Исходный ноль']='Местный z = 0 соответствует отметке 135,50 в издании.'
    s['Исходная сцена']=EXTNAME;s['SHA256 v1.3']=EXTERIOR
    s['Переключение вида']='Стрелка вправо / влево меняет камеру. Не фильм.'
    s['Введение']='См. текст 00 · Интерьеры. А — данные, П — план, И — гипотеза, ? — неизвестно.'
    return s
class Frame:
    """Local X to the right, Y into a room, Z up; angle in radians."""
    def __init__(self,k,pos=(0.,0.,0.),a=0.):
        self.k=k;self.o=pos;self.a=a
    def pt(self,*p):return side(self.a,self.o,p)
    def shift(self,x=0,y=0,z=0,a=0,k=None):
        return Frame(k or self.k,self.pt(x,y,z),self.a+a)
    def polar(self,t,r,z=0,dx=0,k=None):return self.shift(*radial(t,r,z,dx),a=t,k=k)
    def send(self,g,n,kind='',p=(0,0,0),a=0,scale=None,data=None):
        if not g.v:return None
        return prop(g.finish(unit(self.k,kind),public(self.k+'  '+n),self.pt(*p),self.a+a,scale,data),self.k,kind)
    def link(self,mesh,n,kind='',p=(0,0,0),a=0,scale=None,data=None):
        return prop(obj(unit(self.k,kind),public(self.k+'  '+n),mesh,self.pt(*p),self.a+a,scale,data),self.k,kind)
    def use(self,key,build,kind='',p=(0,0,0),a=0,scale=None,n=None,data=None):
        return self.link(getmesh(key,build),n or key,kind,p,a,scale,data)
    def area(self,p,q,watts,w=4,h=0,col=(1.,.815,.626),n='Скрытый свет',shape='RECTANGLE',diff=1.0,gl=1.):
        return illum(self.k,self.pt(*p),self.pt(*q),watts,w,h or w,col,n,shape,diff,gl)
    def view(self,num,title,p,q,lens=25,shift=0,ap=0,roll=0):
        return camera(self.k,num,title,self.pt(*p),self.pt(*q),lens,shift,ap,roll)
    def field(self,key,build,kind,rows,seat=None,label=None,scale=1.):
        """A genuine linked mesh per type, placed by a non-destructive Geometry Nodes modifier.
        The point attributes are editable, no scripts or drivers required after opening.
        """
        if not rows:return
        proto=getmesh(key,build)
        cloud(self,key,proto,kind,rows,seat,label or key,scale)
def illum(k,p,q,watts,w,h,col,n,shape,diff,gl):
    name=public(k+'  '+n)
    data=bpy.data.lights.new(name,'AREA');data.shape=shape;data.size=w
    if shape in ('RECTANGLE','ELLIPSE'):data.size_y=h
    data.energy=watts;data.color=col;data.diffuse_factor=diff;data.specular_factor=gl
    ob=prop(obj(unit(k,'Освещение'),name,data,p),k,'Освещение')
    v=Vector(q)-Vector(p);ob.rotation_euler=v.to_track_quat('-Z','Y').to_euler()
    fixtures.append((k,n,watts));return ob
def camera(k,num,title,p,q,lens=25,shift=0,ap=0,roll=0):
    assert num not in cues and lens>9
    t=public('%03d · '%num+title);c=bpy.data.cameras.new(t);c.lens=lens;c.clip_start=.062;c.clip_end=1800
    c.sensor_width=36;c.sensor_fit='HORIZONTAL';c.shift_y=shift;c.display_size=.68
    ob=obj(ROOTS['L']+'/'+ROOTS[k[0]],t,c,p)
    ob.rotation_euler=((Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler()
    if ap:
        c.dof.use_dof=True;c.dof.focus_distance=(Vector(q)-Vector(p)).length;c.dof.aperture_fstop=ap
    ob['Код вида']=num;ob['Зона']=k;ob['Название']=title
    ob['Точка наведения']=[float(v) for v in q]
    cues[num]=ob;all_views.append(dict(id=num,title=title,zone=k,loc=list(p),target=list(q),lens=lens,shift=shift))
    return ob
def mark(s):
    for f,i in enumerate(sorted(cues),1):
        ob=cues[i];m=s.timeline_markers.new(ob.name,frame=f);m.camera=ob;ob['Кадр']=f
    import handbook
    handbook.install(all_views,meta)
    s.frame_start=1;s.frame_end=len(cues);s.camera=cues[min(cues)];s.frame_set(1)
    for a in bpy.context.screen.areas:
        if a.type=='VIEW_3D':
            space=a.spaces.active;space.clip_start=.028;space.clip_end=4700;space.overlay.show_overlays=False
            space.shading.type='SOLID';space.shading.color_type='MATERIAL';space.shading.light='STUDIO'
            space.shading.show_cavity=True;space.shading.cavity_type='WORLD';space.shading.curvature_ridge_factor=1.12
            space.region_3d.view_perspective='CAMERA';space.region_3d.view_camera_zoom=7.3
        elif a.type=='PROPERTIES':
            try:a.spaces.active.context='SCENE'
            except Exception:pass
def cloud(F,key,mesh,kind,rows,seat,label,scale):
    title=public(F.k+'  '+label);tab='INK|'+key
    if tab not in masters:
        prototype=obj(ROOTS['X']+'/Инстансы',public('Образец · '+key),mesh)
        prototype.hide_render=True;prototype.hide_viewport=True
        prototype['Только образец']=True
        x=bpy.data.node_groups.new(public('Ряд · '+key),'GeometryNodeTree')
        x.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry')
        x.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
        def node(t,p):
            a=x.nodes.new(t);a.location=p;return a
        inp=node('NodeGroupInput',(-520,150));out=node('NodeGroupOutput',(460,100))
        src=node('GeometryNodeObjectInfo',(-510,-49));src.transform_space='ORIGINAL'
        src.inputs['Object'].default_value=prototype;src.inputs['As Instance'].default_value=True
        src.label='Общая форма'
        attr=node('GeometryNodeInputNamedAttribute',(-518,-380));attr.data_type='FLOAT'
        attr.inputs['Name'].default_value='angle';attr.label='Угол в радианах'
        rot=node('ShaderNodeCombineXYZ',(-207,-260))
        inst=node('GeometryNodeInstanceOnPoints',(110,117));inst.label='Экземпляры'
        x.links.new(inp.outputs[0],inst.inputs['Points']);x.links.new(src.outputs['Geometry'],inst.inputs['Instance'])
        x.links.new(attr.outputs['Attribute'],rot.inputs['Z']);x.links.new(rot.outputs[0],inst.inputs['Rotation'])
        x.links.new(inst.outputs['Instances'],out.inputs[0]);masters[tab]=x
    pts=bpy.data.meshes.new(title);pts.from_pydata([tuple(r[:3])for r in rows],[],[])
    attr=pts.attributes.new('angle','FLOAT','POINT');attr.data.foreach_set('value',[float(r[3])for r in rows])
    pts.update()
    ob=F.link(pts,label,kind,scale=scale)
    mod=ob.modifiers.new('Посадка • редактируемые точки','NODES');mod.node_group=masters[tab]
    ob['Число экземпляров']=len(rows);ob['Модуль']=key
    if seat:
        counts[seat]=counts.get(seat,0)+len(rows)
        ob['Сектор вместимости']=seat
        seat_clouds.append(dict(o=ob.name,seat=seat,k=F.k,n=len(rows)))
    ob['Пояснение']='Координаты и угол каждого повторения — на точках. Сетка-образец размещена отдельно в X.'
    return ob
def publish(manifest,stage):
    s=bpy.context.scene
    z={k:sum(o.type=='MESH' for o in group(v).all_objects)for k,v in meta.items()}
    u=dict(stage=stage,objects=len(s.objects),placed_by_zone=z,arrays=seat_clouds,seats=counts,areas=len(fixtures),
       views=sorted(all_views,key=lambda d:d['id']),zone_count=len(z),exterior=EXTERIOR,
       parts=len(set(o.data for o in s.objects if o.type=='MESH')))
    manifest.parent.mkdir(exist_ok=True,parents=True)
    manifest.write_text(json.dumps(u,ensure_ascii=False,indent=2),encoding='utf-8')
    print('PROGRAMME',len(z),len(s.objects),len(fixtures),len(cues),counts,flush=True)
WARM=(1.,.726,.427);PEACH=(1.,.814,.629);DAY=(.744,.876,1.);SKY=(.584,.769,1.)
NEUTRAL=(1.,.916,.81);SAND=(1.,.85,.66);ICE=(.81,.922,1.)

