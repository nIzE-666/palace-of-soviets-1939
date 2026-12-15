# -*- coding: utf-8 -*-
"""Light study | Three photographs, not an animation. Blender 4.3.2.

Open ../01-Model/Palace-1939-Interiors.blend in background mode and pass
-P Light-Study.py -- --to OUTPUT_FOLDER. See Readme.txt for commands.
Uses the anonymous period visitors in the companion exterior scene. Their
meshes are copied. No external images, packages, add-ons or network access.
Everything happens in memory: this file never saves a .blend or edits one
on disk. The lighting setups are interpretative, not a solar simulation.
"""
import argparse,sys,math,time,bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree as BVH
from math import cos,sin,pi,radians,floor,tan
from pathlib import Path
from collections import defaultdict
from itertools import product

parser=argparse.ArgumentParser()
parser.add_argument('--to',type=Path,required=True)
parser.add_argument('--only',default='A,B,C',help='A, B or C; also comma-separated')
parser.add_argument('--width',type=int,default=2560)
parser.add_argument('--spp',type=int,default=40)
parser.add_argument('--linear',action='store_true',help='Store a lossless 32-bit lighting pass for Finish-Study.py')
parser.add_argument('--check',action='store_true',help='Set up views and check floor contact only')
a=parser.parse_args(sys.argv[sys.argv.index('--')+1:])
if a.width<320 or a.width%16 or a.spp<1:parser.error('Choose width as a multiple of 16, minimum 320, and at least one sample.')
shots=a.only.upper().replace(' ','').split(',')
if not set(shots)<=set('ABC') or len(set(shots))<len(shots):parser.error('Use A, B, C once each.')
a.to=a.to.resolve()
if not a.check:a.to.mkdir(parents=True,exist_ok=True)
scene=bpy.data.scenes['01 · Дворец изнутри | 1939']
outside=bpy.data.scenes['Дворец Советов / срез 1939']
bpy.context.window.scene=scene
cams={ob['Код вида']:ob for ob in scene.objects if ob.type=='CAMERA'}
assert len(cams)==100,'Requires the companion 1939 interiors scene'
exhibits={ob.data.name[9:]:ob.data for ob in outside.objects
          if ob.type=='MESH' and ob.get('Стиль') and ob.data.name.startswith('Фигуры / ')}
assert len(exhibits)>100
base_lamps=[(ob,ob.data.energy,tuple(ob.data.color))for ob in scene.objects if ob.type=='LIGHT']
terrace=[ob for ob in scene.objects if ob.type=='MESH' and ob.get('Зона')=='K2' and 'Слепок' in ob.name]
emitters={m['Учебный шифр']:m for m in bpy.data.materials if m.get('Учебный шифр')}
powers={}
for k,m in emitters.items():
    node=m.node_tree.nodes.get('Principled BSDF') if m.use_nodes else None
    if node and node.inputs['Emission Strength'].default_value>0.:
        powers[k]=(node,node.inputs['Emission Strength'].default_value)
def log(*parts):print(*parts,flush=True)
def turn(t,p):
    x,y,z=p
    return Vector((x*cos(t)-y*sin(t),x*sin(t)+y*cos(t),z))
def axis(o,t):
    origin=Vector(o)
    return lambda p:origin+turn(t,p)
def camera(index,p,target,lens,shift,distance,aperture):
    c=cams[index]
    scene.frame_set(c['Кадр'])
    c.location=p;c.rotation_euler=(target-p).to_track_quat('-Z','Y').to_euler()
    c.data.lens=lens;c.data.shift_x=0.;c.data.shift_y=shift
    c.data.dof.use_dof=True;c.data.dof.focus_distance=distance
    c.data.dof.aperture_fstop=aperture;c.data.dof.aperture_blades=9
    c.data.clip_start=.042
    scene.camera=c
    return c
def add(group,name,data,pos):
    ob=bpy.data.objects.new(name,data);group.objects.link(ob);ob.location=pos
    return ob

# Probe actual scene solids before dressing the set. Every instance retains its
# own matrix. The spatial index covers only potential standing/camera positions.
up=Vector((0.,0.,1.))
elevations=(9.,18.,108.)
class Floor:
    def __init__(self):
        self.dg=bpy.context.evaluated_depsgraph_get()
        self.dg.update()
        self.cache={};self.grid=defaultdict(list);self.probes=0
        for inst in self.dg.object_instances:
            ob=inst.object.original
            if ob.type!='MESH' or not ob.data.polygons or (not inst.is_instance and ob.hide_render):continue
            m=inst.matrix_world.copy()
            bb=list(zip(*(tuple(m@Vector(c))for c in inst.object.bound_box)))
            lo=tuple(min(b)-.006 for b in bb);hi=tuple(max(b)+.006 for b in bb)
            if all(hi[2]<h-.5 or lo[2]>h+2.7 for h in elevations):continue
            item=(ob,m.inverted(),lo,hi)
            for k in self.vox(lo,hi):self.grid[k].append(item)
        log('PROBE GRID',len(self.grid),'cells')
    @staticmethod
    def vox(lo,hi):
        return product(*(range(floor(s/4),floor(t/4)+1) for s,t in zip(lo,hi)))
    def local(self,p):
        fuzz=Vector((.62,.62,.47));lo=p-fuzz;hi=p+fuzz+up*2.
        seen=set()
        for key in self.vox(lo,hi):
            for item in self.grid.get(key,()):
                if id(item)in seen:continue
                seen.add(id(item))
                ob,inv,b,c=item
                if any(c[i]<lo[i] or b[i]>hi[i] for i in (0,1,2)):continue
                yield item
    def cut(self,local,u,v):
        self.probes+=1
        result=None;dist=1.001
        for ob,inv,lo,hi in local:
            p=inv@u;q=inv@v-p
            if q.length<1e-7:continue
            k=ob.data.name
            if k not in self.cache:self.cache[k]=BVH.FromObject(ob,self.dg,deform=False)
            xyz,n,i,d=self.cache[k].ray_cast(p,q,q.length)
            if d is None:continue
            t=d/q.length
            if t<dist:dist=t;result=(u.lerp(v,t),ob.name)
        return result
    def support(self,datum,mesh,t,scale):
        local=list(self.local(datum))
        least=min(v.co.z for v in mesh.vertices)
        soles=[turn(t,v.co)*scale for v in mesh.vertices if v.co.z<least+.001]
        assert len(soles)>=4,(mesh.name,len(soles))
        hits=[]
        for d in soles:
            p=datum+Vector((d.x,d.y,0.))
            f=self.cut(local,p+up*.13,p-up*.13)
            if not f:raise RuntimeError('Missing floor: '+str(tuple(round(x,3) for x in p)))
            hits.append(f[0].z)
        assert max(hits)-min(hits)<.002,(mesh.name,hits)
        base=Vector((datum.x,datum.y,max(hits)))
        for j in range(13):
            b=2*pi*j/12;r=.254 if j<12 else 0
            l=base+Vector((r*cos(b),r*sin(b),0.))
            obj=self.cut(local,l+up*.096,l+up*(1.89*scale))
            if obj:raise RuntimeError('No clearance: '+obj[1]+' at '+str(tuple(round(x,3)for x in base)))
        return base-up*(least*scale+.001),len(hits),max(hits)-min(hits)
    def lens(self,loc):
        local=list(self.local(loc))
        for l in product((-1,0,1),repeat=3):
            if not any(l):continue
            bad=self.cut(local,loc,loc+Vector(l).normalized()*.125)
            if bad:raise RuntimeError('Camera too close to '+bad[1])
def cast(seq,group,space,ground):
    placed=[];err=0.;tests=0
    for i,(x,y,deg,key,h) in enumerate(seq):
        mark=space((x,y,0.))
        angle=radians(deg)+THETA
        mesh=exhibits[key]
        log('  +',i+1,key,x,y)
        pos,n,spread=ground.support(mark,mesh,angle,h);err=max(err,spread);tests+=n
        assert all((q-pos).length>.846 for q in placed),'Overlapping group'
        placed.append(pos)
        ob=add(group,'Посетитель %02d'%(i+1),mesh.copy(),pos)
        ob.rotation_euler.z=angle;ob.scale=(h,h,h)
    log('CONTACT',len(placed),'visitors',tests,'sole checks; maximum floor range %.4f m'%err)


# Low sun through the existing muntins. Keep the drawn materials and geometry.
# For shadow rays only let the matte window backing transmit direct light.
def lampglass():
    # Vertical transmission in the reading lamp shades. This is an optical
    # variant, not a replacement mesh or a claim about the historical glass.
    m=emitters['lampgreen'];nodes=m.node_tree.nodes
    new=lambda t:nodes.new('ShaderNode'+t)
    link=m.node_tree.links.new;bs=nodes.get('Principled BSDF')
    bs.inputs['Roughness'].default_value=.194
    bs.inputs['Base Color'].default_value=(.023,.213,.104,1.)
    bs.inputs['Coat Weight'].default_value=.437
    bs.inputs['Coat Roughness'].default_value=.168
    z=new('SeparateXYZ');link(new('TexCoord').outputs['Object'],z.inputs[0])
    r=new('MapRange');link(z.outputs['Z'],r.inputs[0])
    r.inputs[1].default_value=.3395;r.inputs[2].default_value=.4565
    c=new('ValToRGB');link(r.outputs[0],c.inputs[0])
    c.color_ramp.elements[0].color=(.54,.952,.571,1.)
    c.color_ramp.elements[1].color=(.015,.097,.064,1.)
    c.color_ramp.elements.new(.30).color=(.025,.45,.239,1.)
    link(c.outputs['Color'],bs.inputs['Emission Color'])
def sky():
    m=emitters['day'];nodes=m.node_tree.nodes
    new=lambda t:nodes.new('ShaderNode'+t)
    link=m.node_tree.links.new
    out=nodes.get('Material Output');bs=nodes.get('Principled BSDF')
    ray=new('LightPath');window=new('MixShader')
    trans=new('BsdfTransparent')
    link(ray.outputs['Is Shadow Ray'],window.inputs[0])
    link(bs.outputs[0],window.inputs[1]);link(trans.outputs[0],window.inputs[2])
    link(window.outputs[0],out.inputs['Surface'])
    z=new('SeparateXYZ');link(new('NewGeometry').outputs['Position'],z.inputs[0])
    r=new('MapRange');link(z.outputs['Z'],r.inputs[0])
    shade=new('ValToRGB');link(r.outputs[0],shade.inputs[0])
    for stop,rgb in zip(shade.color_ramp.elements,[(1.,.751,.474,1.),(.309,.561,1.,1.)]):stop.color=rgb
    tint=new('MixRGB')
    tint.inputs[2].default_value=(.044,.099,.186,1.)
    bs.inputs['Base Color'].default_value=(.137,.214,.283,1.)
    link(ray.outputs['Is Diffuse Ray'],tint.inputs[0])
    link(shade.outputs[0],tint.inputs[1]);link(tint.outputs[0],bs.inputs['Emission Color'])
    return r
def haze(group,center,side,density):
    if not density:return
    mat=bpy.data.materials.new('Световая среда');mat.use_nodes=True
    nt=mat.node_tree
    nt.nodes.remove(nt.nodes.get('Principled BSDF'))
    vol=nt.nodes.new('ShaderNodeVolumeScatter')
    vol.inputs['Color'].default_value=(.86,.926,1.,1.)
    vol.inputs['Density'].default_value=density;vol.inputs['Anisotropy'].default_value=.37
    nt.links.new(vol.outputs[0],nt.nodes.get('Material Output').inputs['Volume'])
    x,y,z=(n*.5 for n in side)
    corners=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    mesh=bpy.data.meshes.new('Граница подсветки')
    mesh.from_pydata(corners,[],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    mesh.materials.append(mat)
    v=add(group,'Воздух',mesh,center);v.rotation_euler.z=THETA;v.display_type='WIRE'
def addlight(group,pos,target,watt,w,h,tint):
    light=bpy.data.lights.new('Локальный свет','AREA');light.shape='RECTANGLE'
    light.energy=watt;light.color=tint;light.size=w;light.size_y=h
    ob=add(group,'Отражённый свет',light,pos)
    ob.rotation_euler=(target-pos).to_track_quat('-Z','Y').to_euler()
    ob.visible_glossy=False
def daylight(group,vec,angle,energy,color,softness):
    x,y=vec
    direction=turn(THETA,(x,y,math.hypot(x,y)*tan(radians(angle)))).normalized()
    sun=bpy.data.lights.new('Боковой свет','SUN');sun.angle=radians(softness)
    sun.energy=energy;sun.color=color;sun.use_shadow=True
    ob=add(group,'Боковой свет',sun,direction*105.)
    ob.rotation_euler=(-direction).to_track_quat('-Z','Y').to_euler()
def ambient(letter,sky_range,ev,glass,mainshade,other,tint,settings):
    scene.view_settings.exposure=ev
    grad.inputs[1].default_value=sky_range[0]
    grad.inputs[2].default_value=sky_range[1]
    science={'day':glass/7.6,'bulb':1.3,'op':.31,'lampgreen':1.3,'tube':.46,'sun':.7}
    for key,(node,strength)in powers.items():
        node.inputs['Emission Strength'].default_value=strength*science.get(key,1.)
    sky=scene.world.node_tree.nodes.get('Background')
    sky.inputs['Color'].default_value=(*tint,1.);sky.inputs['Strength'].default_value=1.11
    # The cloned relief of the tower is an opaque distance backdrop for the
    # terrace view, not a second shutter in the working room.
    for ob in terrace:ob.visible_shadow=letter!='C'
    for ob,power,rgb in base_lamps:
        zone=ob['Зона'];ob.hide_render=zone[0]not in mainshade+other
        if ob.hide_render:continue
        key=ob.name.split('  ')[-1].split('.')[0]
        strength,c= settings.get(key,(.21,rgb)) if zone==mainshade else (.17,rgb)
        if letter=='C' and zone==mainshade:
            if (ob.location-Vector((0,0,108))).length>28.:
                x,y,z=turn(-THETA,ob.location)
                if abs(x)>13. or y>-.1:ob.hide_render=True;continue
        ob.visible_glossy=False
        ob.data.energy=power*strength;ob.data.color=c
def film():
    r=scene.render;r.engine='CYCLES';r.resolution_x=a.width;r.resolution_y=a.width*9//16;r.resolution_percentage=100
    r.image_settings.file_format='JPEG';r.image_settings.quality=98;r.image_settings.color_mode='RGB'
    r.use_persistent_data=True;r.film_transparent=False
    r.use_stamp_filename=False  # Omit private file paths in JPEG metadata
    c=scene.cycles;c.samples=a.spp;c.volume_bounces=0
    c.use_adaptive_sampling=a.spp>15;c.adaptive_threshold=.016
    c.use_denoising=True;c.transparent_max_bounces=8
    c.sample_clamp_direct=175.
    c.sample_clamp_indirect=5.2
    c.max_bounces=4 if a.spp<12 else 6
    c.diffuse_bounces=2;c.glossy_bounces=3
    # Very mild optical halation from the actual light sources.
    scene.use_nodes=True;nt=scene.node_tree;nt.nodes.clear()
    base=nt.nodes.new('CompositorNodeRLayers');glow=nt.nodes.new('CompositorNodeGlare')
    glow.glare_type='FOG_GLOW';glow.quality='HIGH';glow.size=8 if a.width>=1800 else 7
    glow.threshold=2.43;glow.mix=-.842
    out=nt.nodes.new('CompositorNodeComposite')
    nt.links.new(base.outputs['Image'],glow.inputs['Image'])
    # Cool the shadow side without colouring the warm highlights.
    scale=nt.nodes.new('CompositorNodeMath');scale.operation='DIVIDE'
    scale.inputs[1].default_value=3.665
    nt.links.new(base.outputs['Image'],scale.inputs[0])
    tint=nt.nodes.new('CompositorNodeValToRGB')
    tint.color_ramp.interpolation='EASE'
    tint.color_ramp.elements[0].color=(.708,.944,1.202,1.)
    tint.color_ramp.elements[1].color=(1.,.966,.93,1.)
    tint.color_ramp.elements.new(.389).color=(.837,.945,1.091,1.)
    nt.links.new(scale.outputs[0],tint.inputs[0])
    grade=nt.nodes.new('CompositorNodeMixRGB');grade.blend_type='MULTIPLY'
    grade.inputs[0].default_value=1.
    nt.links.new(glow.outputs['Image'],grade.inputs[1])
    nt.links.new(tint.outputs[0],grade.inputs[2]);nt.links.new(grade.outputs[0],out.inputs['Image'])
COLD=(.441,.671,1.)
WARM=(1.,.572,.263)
WOOL=(1.,.734,.522)

# Detachable tabletop dressing for C. The stylised key marks use the same
# home-drawn stroke alphabet as the interior signs. This is not a keyboard
# restoration or a transcription of an archival letter.
MARKS={'А': '003A60 1454', 'Б': '6A0A00005061645505', 'В': '000A5A69665505646150 0050', 'Г': '000A6A', 'Д': '0102 022A5A52 026260', 'Е': '6A0A0060 0555', 'Ё': '6A0A0060 0555 1B2B 4B5B', 'Ж': '0002340A 303A 6062356A', 'З': '091A5A696655156461501001', 'И': '0A006A60', 'Й': '0A006A60 193857', 'К': '000A 6A0460', 'Л': '002A6A60', 'М': '000A346A60', 'Н': '000A 606A 0565', 'О': '1001091A5A69615010', 'П': '000A6A60', 'Р': '000A5A69665505', 'С': '685A1A0901105062', 'Т': '0A6A 3A30', 'У': '0A356A2000', 'Ф': '303A 16071858676453041316', 'Х': '006A 0A60', 'Ц': '0A0101515A 516160', 'Ч': '0A061555 606A', 'Ш': '0A00606A 303A', 'Щ': '0A01515A 313A 516160', 'Ъ': '0A2A205061645525', 'Ы': '0A003044352505 606A', 'Ь': '0A005061645505', 'Э': '081A5A6961501001 1565', 'Ю': '000A 0525 3021293A5A69615030', 'Я': '0045 606A1A09061555', '0': '1001091A5A69615010', '1': '083A30 0050', '2': '081A5A6967040060', '3': '091A5A696655156461501001', '4': '0A0565 5A50', '5': '6A0A05556461501001', '6': '695A1A0901105061645505', '7': '0A6A10', '8': '100104156555696A1A0906155564615010', '9': '015061695A1A09061565', '-': '0555', '·': '2535', '+': '0565 3238'}
def desk_fittings(group,space):
    keys=('ink','edge','brass','chrome','bronze','oldred','woodline','ppr')
    verts=[];faces=[];ids=[]
    def facet(idx,key):
        faces.append(idx);ids.append(keys.index(key))
    def pipe(p,q,r,mat,n=10):
        p,q=Vector(p),Vector(q);d=(q-p)
        if d.length<1e-7:return
        d.normalize()
        u=d.orthogonal().normalized()*r;v=d.cross(u)
        ring=[cos(2*pi*i/n)*u+sin(2*pi*i/n)*v for i in range(n)]
        a=len(verts);verts.extend(tuple(x+b)for x in (p,q)for b in ring)
        facet(tuple(range(a+n-1,a-1,-1)),mat)
        facet(tuple(range(a+n,a+2*n)),mat)
        for i in range(n):
            j=(i+1)%n
            facet((a+i,a+j,a+n+j,a+n+i),mat)
    def glyph(ch,o,X,Y,h,m):
        o,X,Y=Vector(o),Vector(X),Vector(Y)
        for segment in MARKS[ch].split():
            marks=[o+X*(int(segment[j],16)-3)*h*.1+Y*(int(segment[j+1],16)-5)*h*.1 for j in range(0,len(segment),2)]
            for p,q in zip(marks,marks[1:]):pipe(p,q,h*.065,m,5)
    # P and Q are two sides of the paper bail; the original roller is retained.
    for sign in (-1.,1.):
        x=sign*.245
        for r,u,v,k in [(.041,.000,.008,'chrome'),(.032,.006,.022,'ink'),(.03,.021,.025,'brass'),(.023,.024,.028,'ink')]:
            pipe((x+u*sign,-.119,.229),(x+v*sign,-.119,.229),r,k,24)
        pipe((x*.776,-.116,.137),(x*.882,-.094,.23),.018,'ink')
        pipe((x*.769,-.061,.204),(x*.773,-.116,.285),.0034,'brass')
        for t in (-1.,1.):
            x1=sign*(.064+.003*t)
            pipe((x1,-.129,.285),(x1+sign*.0065,-.129,.285),.005,'ink')
        # Ribbon spools on the shoulders beside the paper.
        for r,lo,hi,k in [(.037,.186,.192,'ink'),(.033,.191,.199,'bronze'),(.036,.198,.203,'ink'),(.012,.202,.205,'chrome')]:
            pipe((.129*sign,-.091,lo),(.129*sign,-.091,hi),r,k,24)
        pipe((sign*.189,-.046,.151),(sign*.189,.126,.103),.0043,'brass')
    pipe((-.191,-.129,.285),(.191,-.129,.285),.0022,'chrome')
    pipe((.221,-.108,.23),(.258,-.044,.272),.005,'chrome')
    pipe((.258,-.044,.272),(.296,-.029,.271),.0095,'ink')
    pipe((-.161,-.043,.174),(.161,-.043,.174),.004,'brass')
    for i in range(27):
        x=.0117*(i-13)
        pipe((x,-.041,.167),(x*.771,-.023,.127),.0021,'chrome')
    for j,row in enumerate(('1234567890','ЙЦУКЕНГШЩЗ','ФЫВАПРОЛДЖ','ЯЧСМИТЬБЮЭ')):
        for i,ch in enumerate(row):
            x=(4.5-i)*.033+(j%2)*.012;y=.014+j*.044;z=.165-j*.016
            pipe((x,y,z-.00025),(x,y,z+.0008),.01127,'ink',16)
            glyph(ch,(x,y,z+.0012),(-1,0,0),(0,-1,0),.0101,'edge')
    # A provisional inventory slip, unnumbered, with no date, signature or seal.
    for j,ch in enumerate('ОПИСЬ'):
        glyph(ch,((2-j)*.0132,-.13478,.379),(-1,0,0),(0,0,1),.0112,'ink')
    for row in range(6):
        w=.093;z=.365-row*.0121
        pipe((-w,-.13482,z),(w,-.13482,z),.00041,'bronze')
        if row<4:
            for col in range(9 if row!=1 else 5):
                x=.087-col*.01337
                pipe((x,-.13482,z-.0058),(x-.0101,-.13482,z-.0058),.00126,'ink',6)
    for x in (-.093,-.033,-.064,.093):pipe((x,-.13482,.365),(x,-.13482,.3045),.00047,'oldred')
    # A loose pencil on the green writing surface.
    pipe((.31,.187,-.0001),(.453,.198,-.0001),.0043,'woodline',6)
    pipe((.453,.198,-.0001),(.469,.199,-.0001),.0031,'edge',6)
    pipe((.469,.199,-.0001),(.472,.199,-.0001),.00151,'ink',6)
    mesh=bpy.data.meshes.new('Рабочие мелочи');mesh.from_pydata(verts,[],faces)
    for k in keys:mesh.materials.append(emitters[k])
    mesh.polygons.foreach_set('material_index',ids)
    mesh.update()
    assert not mesh.validate() and len(mesh.polygons)==len(ids)
    ob=add(group,'Дополнительная сервировка стола',mesh,space((3.759,-35.595,.869)))
    ob.rotation_euler.z=THETA-pi/2
    log('FOREGROUND',len(mesh.polygons),'facets')


def setup(letter,group):
    global THETA
    if letter=='A':
        # Set the lens just behind the parapet to the second fan staircase.
        THETA=pi+2*pi/15
        f=axis((69.048*sin(THETA),118.-69.048*cos(THETA),18.),THETA)
        c=camera(34,f((-10.841,2.336,1.633)),f((12.43,5.274,2.298)),28.5,.047,12.8,5.91)
        cast([
            (-.224,4.46,129,'discuss.0.0.2.7',1.018),(1.337,5.56,-47,'fold.1.3.2.3',.926),
            (4.23,9.437,82,'read.1.2.2.6',.965),
            (11.84,3.91,123,'bear.0.0.2.7',.99),(13.34,5.28,96,'plain.1.2.2.6',.937),
            (13.05,-2.635,164,'plain.1.3.2.7',.921),(15.48,-2.074,-116,'discuss.0.3.2.2',1.033),
            (22.51,-.84,116,'plain.1.0.2.4',.955),(23.43,1.42,-144,'plain.0.2.2.5',1.02),
            (20.32,6.441,-27,'read.0.3.2.2',.968),
            (26.75,13.88,-69,'plain.0.1.2.4',1.01)
        ],group,f,ground)
        ambient(letter,(18.97,27.4),-2.778,14.,'D4','DEGK',COLD,{
            'Свет с площади':(.594,COLD),'Распределение':(.39,WOOL),'Над порталом':(.41,WOOL)})
        daylight(group,(.304,-1.),13.8,137.,(1.,.583,.267),.765)
        haze(group,f((8.,1.41,4.134)),(58.,32.,10.45),.0036)
        addlight(group,f((3.07,-2.912,6.173)),f((2.,5.,.1)),425,9.2,4.7,COLD)
    elif letter=='B':
        THETA=0.
        f=axis((0.,-100.1,18.),THETA)
        c=camera(12,f((28.918,4.15,1.544)),f((-10.7,-3.736,3.428)),32.7,.087,18.12,4.13)
        cast([
            (16.488,2.789,-116,'read.1.0.2.4',.982),
            (11.361,-1.783,-37,'discuss.0.1.2.0',.992),(10.26,-3.354,122,'fold.1.3.2.7',.932),
            (7.429,-8.941,164,'plain.0.2.2.5',1.013),
            (2.394,2.06,-108,'read.0.1.2.0',.955),
            (-3.19,-.821,129,'bear.0.1.2.4',1.04),(-2.679,.415,-27,'fold.0.3.2.6',1.),
            (-7.541,6.671,175,'plain.1.2.2.2',.943),(-8.54,7.251,169,'discuss.1.1.2.5',.974),
            (-14.131,-3.192,-82,'plain.0.3.2.2',1.037),(-16.49,-2.783,-94,'read.1.0.2.4',.958),
            (-24.878,1.586,149,'read.1.0.2.0',.957),(-26.158,3.087,39,'discuss.0.2.2.5',1.037)
        ],group,f,ground)
        ambient(letter,(19.683,34.411),-2.323,15.,'B1','ABCK',COLD,{
            'Хрусталь':(.48,WARM),'Дневной свет':(.486,COLD),'Рассеянный свет • кессоны':(.55,COLD),
            'Портал':(.62,WOOL),'Смальта':(.45,WOOL),'Отражение с набережной':(.105,WOOL)})
        daylight(group,(+.446,-1.),11.51,229.,(1.,.496,.168),.891)
        haze(group,f((0.,0.,8.17)),(75.3,26.7,17.95),.002625)
        addlight(group,f((-32.48,-.021,6.14)),f((-39.48,.03,3.41)),640.,5.54,3.04,COLD)
        addlight(group,f((14.48,-5.021,3.145)),f((14.48,1.42,1.41)),228,4.8,3.721,COLD)
    else:
        THETA=23*pi/16
        f=axis((0.,0.,108.),THETA)
        c=camera(83,f((4.978,-34.037,1.527)),f((2.558,-37.322,1.181)),31.11,-.029,2.406,5.81)
        cast([
            (-1.078,-43.596,-19,'read.0.1.2.4',.971),
            (-3.64,-44.957,93,'bear.1.1.2.1',.963),
            (-2.831,-50.639,206,'discuss.1.3.2.7',.977),(-3.511,-49.712,6,'fold.0.1.2.0',1.025),
            (4.057,-56.009,-24,'plain.0.3.2.2',1.014)
        ],group,f,ground)
        desk_fittings(group,f)
        lampglass()
        ambient(letter,(109.1,113.765),-1.818,13.72,'J2','JK',COLD,{
            'Плафон':(.403,WOOL),'Боковой свет':(.553,COLD),'Тёплая стена':(.17,WOOL)})
        daylight(group,(-.221,-1.),9.12,158.,(1.,.568,.261),.91)
        haze(group,f((0.,-44.235,3.087)),(24.53,31.768,7.174),.00213)
        addlight(group,f((5.093,-35.536,2.153)),f((3.666,-36.2,.875)),49.51,1.456,.874,COLD)
        addlight(group,f((4.495,-36.536,1.718)),f((3.659,-36.982,.912)),13.07,.617,.483,WOOL)
        addlight(group,f((3.898,-34.828,1.246)),f((3.76,-35.619,.96)),1.551,.346,.227,WOOL)
        for j in range(4):
            for s in (-1,1):
                x=s*(3.475+.616*j);y=-35.976-j*6.027+s*.93
                addlight(group,f((x+s*.085,y,1.191)),f((x-s*.1,y,.875)),.853,.158,.237,(1.,.707,.34))
    if a.check:return
    return c
files={'A':'A-Gallery.jpg','B':'B-Marble.jpg','C':'C-Office.jpg'}
scene.frame_set(1);bpy.context.view_layer.update()
film();grad=sky()
ground=Floor()
previous=None
for letter in shots:
    now=time.monotonic()
    dest=a.to/files[letter]
    if not a.check and dest.exists():raise FileExistsError(str(dest))
    if previous:previous.hide_render=True
    group=bpy.data.collections.new('Световая проба / '+letter);scene.collection.children.link(group)
    log('BEGIN',letter)
    target=setup(letter,group)
    bpy.context.view_layer.update()
    ground.lens(scene.camera.location)
    previous=group
    log('CHECK',letter,'original visitor library',len(exhibits),'objects; probes:',ground.probes)
    if a.check:continue
    assert scene.camera==target
    if a.linear:
        dest=dest.with_suffix('.exr')
        if dest.exists():raise FileExistsError(str(dest))
        scene.render.use_persistent_data=False
        scene.render.use_compositing=False
        scene.cycles.use_denoising=False
        scene.view_layers[0].cycles.denoising_store_passes=True
        scene.view_layers[0].use_pass_vector=True
        scene.view_layers[0].use_pass_z=True
        scene.render.use_motion_blur=False
        settings=scene.render.image_settings
        settings.file_format='OPEN_EXR_MULTILAYER';settings.color_depth='32'
        settings.exr_codec='ZIP'
    scene.render.filepath=str(dest)
    bpy.ops.render.render(write_still=True,scene=scene.name)
    assert dest.is_file() and dest.stat().st_size>1500
    log('RADIANCE' if a.linear else 'COMPLETE',letter,dest.name,dest.stat().st_size,round(time.monotonic()-now,2))

