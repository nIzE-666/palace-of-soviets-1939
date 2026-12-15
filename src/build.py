"""One seat in 21,000. Independent still-life and counting scenes, Blender 4.3.
Run from a fresh instance using the commands in docs/build.md. No add-ons.
The regular field is a count diagram, explicitly NOT the proposed hall layout.
"""
from pathlib import Path
import sys, argparse
from math import radians, pi, atan2
import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0, str(HERE))
from models import Geo, obj, group, materials, collections, chair, lamp, table, apparatus, fittings

def colour(hexcode):
    def decode(c):
        v = int(c, 16) / 255
        return v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4
    return tuple(decode(hexcode[i:i+2]) for i in (0,2,4)) + (1.,)

def surface(key, hexcode, metal=0., rough=.42, glow=0., grain=None):
    m = bpy.data.materials.new('Sample / '+key)
    m.use_nodes = True
    m.diffuse_color = colour(hexcode)
    n, l = m.node_tree.nodes, m.node_tree.links
    bs = n.get('Principled BSDF')
    bs.inputs['Base Color'].default_value = m.diffuse_color
    bs.inputs['Metallic'].default_value = metal
    bs.inputs['Roughness'].default_value = rough
    if glow:
        bs.inputs['Emission Color'].default_value = m.diffuse_color
        bs.inputs['Emission Strength'].default_value = glow
    if grain:
        # Follow object coordinates so the leather/walnut scale is constant.
        mapping = n.new('ShaderNodeTexCoord'); mapping.location=(-1020, 100)
        stretch = n.new('ShaderNodeVectorMath'); stretch.operation='MULTIPLY'
        stretch.inputs[1].default_value=grain[0]; stretch.location=(-815, 100)
        noise = n.new('ShaderNodeTexNoise'); noise.inputs['Scale'].default_value=grain[1]
        noise.inputs['Detail'].default_value=3.; noise.location=(-600,100)
        bump = n.new('ShaderNodeBump'); bump.location=(-295,20)
        bump.inputs['Strength'].default_value=.21
        bump.inputs['Distance'].default_value=grain[2]
        l.new(mapping.outputs['Object'],stretch.inputs[0])
        l.new(stretch.outputs[0],noise.inputs['Vector'])
        l.new(noise.outputs[0],bump.inputs['Height'])
        l.new(bump.outputs['Normal'],bs.inputs['Normal'])
    materials[key] = m
    return m

def palette():
    leather=((1,1,1),275,.00084)
    timber=((1,11,5),13,.002)
    surface('edge', '47636C', .20, .29)
    surface('hide','1A3D46', .01, .32, grain=leather)
    surface('single','BF3A19', .05, .28, grain=leather)
    surface('ivory','E8D1A1', .14, .27)
    surface('oak','613828', .03, .33,grain=timber)
    surface('walnut','67341D', .06, .27,grain=timber)
    surface('iron','111F21', .36, .33)
    surface('shadow','0A0F10', 0., .62)
    surface('brass','E3A958', .81, .24)
    surface('bronze','B77436', .74, .38)
    surface('chrome','B9CAD2', .90, .24)
    surface('ground','101E27', .19, .42)
    surface('ink','100F17', .24, .25)
    surface('pine','10443A', .05, .37,grain=leather)
    surface('ppr','EDE1BC', 0, .70)
    surface('woodline','9E5934', .0, .46)
    surface('oldred','813828', .02, .40)
    surface('lampgreen','087F63', .09, .19, .09)
    surface('bulb','FFD192', .0, .33, 5.)

def new_stage(name, first=False):
    s = bpy.context.scene if first else bpy.data.scenes.new(name)
    bpy.context.window.scene=s
    s.name=name
    collections.clear()
    s.unit_settings.system='METRIC'
    s.render.engine='CYCLES'
    s.cycles.device='CPU'; s.cycles.samples=40; s.cycles.use_denoising=True
    s.cycles.max_bounces=5; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=3
    s.cycles.seed=1939; s.cycles.use_animated_seed=False
    s.cycles.sample_clamp_indirect=7.
    s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=96
    s.render.resolution_x=2048; s.render.resolution_y=1152; s.render.resolution_percentage=100
    s.render.use_stamp=False; s.render.use_stamp_filename=False
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    s.render.filepath='//Images/'
    s.world = bpy.data.worlds.new('Ambient / '+name)
    s.world.use_nodes=True
    sky=s.world.node_tree.nodes.get('Background')
    sky.inputs[0].default_value=colour('A6BED3')
    sky.inputs[1].default_value=.46 if first else .15
    s['Status']='New scale experiment, not a historical room or a seating chart.'
    return s

def look(o, target):
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
    return o

def light(name, pos, at, watts, tone, w, h=None, sun=False):
    d=bpy.data.lights.new(name,'SUN' if sun else 'AREA')
    d.energy=watts
    d.color=colour(tone)[:3]
    if sun:d.angle=radians(w)
    else:d.shape='RECTANGLE';d.size=w;d.size_y=h or w
    return look(obj('03 | Light',name,d,pos),at)

def lens(name, pos, at, focal, fnumber, target=None, shift=0.0):
    d=bpy.data.cameras.new(name)
    d.lens=focal; d.clip_start=.01; d.clip_end=900.; d.shift_x=shift
    d.dof.use_dof=fnumber>0
    d.dof.aperture_fstop=max(fnumber,.8)
    d.dof.aperture_blades=9
    d.dof.focus_distance=(Vector(target or at)-Vector(pos)).length
    return look(obj('04 | Camera',name,d,pos),at)

def grid():
    s=new_stage('A   /   21 000     ·     Count, not a floor plan',True)
    rows=210; width=100
    select=(4,44)
    def x(col):return col*.616+(col//10)*.814
    def y(row):return row*.921+(row//15)*.864
    x0=x(select[1]);y0=y(select[0])
    def p(row,col):return (x(col)-x0,y0-y(row),.261*(row-select[0]))
    pts=[p(r,j)for r in range(rows)for j in range(width)if (r,j)!=select]
    assert len(set(pts))==20999 and not (0.,0.,0.) in pts
    cloud=bpy.data.meshes.new('Diagram / 20 999 points')
    cloud.from_pydata(pts,[],[]);cloud.update()
    carrier=obj('01 | Seats','20 999  ·  Vertices',cloud)
    # Keep the editable base chair in an unlinked collection. It must not
    # appear as an extra direct object at the selected seat's location.
    library=bpy.data.collections.new('Master seat  /  Source only')
    library.use_fake_user=True
    source=chair().finish(library,'Reference  ·  One seat')
    tree=bpy.data.node_groups.new('Pitch  /  One chair per point','GeometryNodeTree')
    tree.interface.new_socket(name='Points',in_out='INPUT',socket_type='NodeSocketGeometry')
    tree.interface.new_socket(name='Instances',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    def node(kind,x,y):
        block=tree.nodes.new(kind)
        block.location=x,y
        return block
    inp=node('NodeGroupInput',-490,220)
    out=node('NodeGroupOutput',140,200)
    ref=node('GeometryNodeObjectInfo',-495,20)
    ref.inputs['Object'].default_value=source
    ref.inputs['As Instance'].default_value=True
    repeat=node('GeometryNodeInstanceOnPoints',-140,220)
    tree.links.new(inp.outputs[0],repeat.inputs['Points'])
    tree.links.new(ref.outputs['Geometry'],repeat.inputs['Instance'])
    tree.links.new(repeat.outputs['Instances'],out.inputs[0])
    carrier.modifiers.new('20 999 copies','NODES').node_group=tree
    one=chair().finish('01 | Seats','001  ·  Highlighted seat')
    for slot in one.material_slots:
        if slot.material==materials['hide']:slot.material=materials['single']
        if slot.material==materials['edge']:slot.material=materials['ivory']
    s['Seats']=rows*width
    s['Columns']=width; s['Rows']=rows
    s['Selected seat, zero based']=list(select)
    geometry=Geo()
    left=-x0-1.4; right=x(width-1)-x0+1.4
    for r in range(rows):
        z=p(r,0)[2]-.004
        near=p(r,0)[1]+.448; far=p(r+1,0)[1]+.448
        geometry.box((left+right)/2,(near+far)/2,z-.1335,right-left,near-far,.267,'ground',edge=.008)
        geometry.box((left+right)/2,near-.031,z,right-left,.012,.007,'bronze')
        for j in range(9):
            a=(x(10*j+9)+x(10*j+10))/2-x0
            geometry.box(a,near-.16,z+.003,.022,.18,.006,'brass')
    geometry.finish('02 | Support','Index lines  ·  210 levels')
    t=(0,0,.655)
    light('Warm lateral key',(10,-3,7),t,5.6,'FFDCAD',4.,sun=True)
    light('Blue fill',(-3,-10,5),t,1.65,'BDD8FF',9.,sun=True)
    light('One seat',(1.7,1.5,2.4),t,132,'FFDDA7',.72,1.08)
    light('Overhead reflection',(-4,-2,3),t,256,'FFDBC6',3.,5.)
    s.camera=lens('A1  /  One',(-1.32,4.86,2.24),(-.69,-.18,.665),57,2.4,t)
    lens('A2  /  Rows',(21.,16.4,16.),(-1.,-4.,1.),59,5.,t)
    centre=Vector((.5*(left+right),.5*(y0+y0-y(rows-1)),.5*(p(0,0)[2]+p(rows-1,0)[2])))
    overhead=lens('A3  /  All',centre+Vector((36.,171.,166.)),centre,48,0)
    overhead.data.type='ORTHO';overhead.data.ortho_scale=227.
    span=Vector(p(rows-1,0))-Vector(p(0,0))
    local=overhead.rotation_euler.to_matrix().transposed()@span
    overhead.rotation_euler.rotate_axis('Z',atan2(local.y,local.x)+pi)
    light('Wide wash',(4,13,15),(0,0,0),3.32,'FFEBD2',10.,sun=True)
    field=Geo()
    field.box(0,-93.,-2.01,630.,640.,.09,'ground')
    field.finish('02 | Support', 'Matte backdrop')
    return s

def desk():
    s=new_stage('B   /   40 keys     ·     The writing table')
    cl='01 | Study'
    table((2.52,1.16),1).finish(cl,'Writing table')
    base=.8505
    apparatus('type').finish(cl,'Typewriter  ·  4 rows',(0.,.097,base))
    caps=fittings(cl,(0.,.097,base))
    for slot in caps.material_slots:
        if slot.material==materials['edge']:slot.material=materials['ivory']
    apparatus('phone').finish(cl,'Telephone  ·  rotary',(.752,-.107,base),-.41)
    lamp().finish(cl,'Reading lamp',(-.668,-.097,base))
    b=Geo()
    for j in range(5):b.box(.627+j*.008,.232+j*.007,base+.001+j*.002,.196,.285,.0019,'ppr',ang=j*.016,edge=.00028)
    b.box(.647,.254,base+.032,.177,.239,.044,'oldred',ang=.067,b=.007,edge=.0021)
    b.box(.637,.245,base+.028,.159,.228,.035,'ppr',ang=.067,b=.005,edge=.00115)
    for i in range(3):b.box(.629,.316-i*.012,base+.0544,.084-i*.014,.0016,.0009,'brass',ang=.067)
    b.finish(cl,'Notebook')
    g=Geo()
    g.box(0.,-2.,-.045,25.,20.,.09,'ground')
    g.box(0.,-2.72,2.45,15.,.08,5.,'pine')
    g.finish('02 | Support','Photographic sweep')
    t=(0,.097,base+.15)
    light('On the backdrop',(1.,-.1,1.5),(-.33,-2.655,1.17),65,'FFCB8D',.58,.35)
    light('Pool',(-.668,-.09,base+.322),(-.66,0,base),2.26,'FFD89B',.25,.096)
    light('Window',(2.818,-.447,2.13),t,193,'FFE3B0',1.55,2.89)
    light('Edge',(-1.45,-1.15,1.48),t,40,'FFB667',1.,1.)
    light('Skylight',(-.12,.226,3.17),t,75,'B9D8FF',2.1,1.06)
    light('Front',(0,2,1.45),t,31,'C8DAEB',1.02,.1)
    s.camera=lens('B1  /  Desk',(.625,2.716,1.87),(.045,.104,.976),48,3.9,t)
    lens('B2  /  Keys',(-.192,.774,1.375),(.0,.172,1.006),56,7.1,(0.,.19,.99))
    return s

def run():
    opt=argparse.ArgumentParser()
    opt.add_argument('--save',type=Path,help='Write a NEW standalone .blend')
    opt.add_argument('--output',type=Path,help='Folder for images')
    opt.add_argument('--cameras',default='A1,A2,A3,B1,B2',help='Comma separated camera codes')
    opt.add_argument('--width',type=int,default=2048)
    opt.add_argument('--samples',type=int,default=40)
    argv=sys.argv[sys.argv.index('--')+1:] if '--'in sys.argv else []
    args=opt.parse_args(argv)
    if args.width<160 or args.samples<1:opt.error("Invalid image size or samples.")
    if args.save and args.save.exists():raise FileExistsError(args.save)
    if not args.save and not args.output:opt.error('Choose --save and/or --output.')
    bpy.ops.wm.read_factory_settings(use_empty=True)
    palette(); a=grid(); b=desk()
    bpy.context.window.scene=a
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                area.spaces.active.region_3d.view_perspective='CAMERA'
                area.spaces.active.overlay.show_overlays=False
                area.spaces.active.clip_end=900.
    if args.save:
        args.save.parent.mkdir(parents=True,exist_ok=True)
        bpy.context.preferences.filepaths.save_version=0
        bpy.ops.wm.save_as_mainfile(filepath=str(args.save.resolve()),compress=True)
    if args.output:
        args.output.mkdir(parents=True,exist_ok=True)
        for code in args.cameras.split(','):
            code=code.strip()
            s=next(u for u in (a,b)if u.name[0]==code[0])
            cam=next(o for o in s.objects if o.type=='CAMERA'and o.name[:2]==code)
            bpy.context.window.scene=s
            s.camera=cam
            path=(args.output/(code+'.jpg')).resolve()
            if path.exists():raise FileExistsError(path)
            s.render.resolution_x=args.width
            s.render.resolution_y=round(args.width*9/16)
            s.cycles.samples=args.samples
            s.render.filepath=str(path)
            bpy.ops.render.render(write_still=True,scene=s.name)
            print('Proof',code,path.name,flush=True)

if __name__=='__main__':run()
