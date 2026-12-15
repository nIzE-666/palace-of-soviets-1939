# -*- coding:utf-8 -*-
"""CPU reference workflow for stills. No changes to the .blend."""
import sys,os,argparse,bpy,time,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from programme import HOUSE
p=argparse.ArgumentParser()
p.add_argument('--output',type=Path,required=True)
p.add_argument('--views',default='all')
p.add_argument('--width',type=int,default=1920)
p.add_argument('--samples',type=int,default=64)
p.add_argument('--quality',type=int,default=96)
p.add_argument('--png',action='store_true')
p.add_argument('--isolate',default='')
p.add_argument('--exposure',type=float,default=0.)
p.add_argument('--open',action='store_true')
p.add_argument('--local-lights',action='store_true',help='Switch off distant area lights per camera family')
p.add_argument('--skip',action='store_true')
a=p.parse_args(sys.argv[sys.argv.index('--')+1:]);a.output.mkdir(parents=True,exist_ok=True)
s=bpy.data.scenes[HOUSE];bpy.context.window.scene=s
s.render.use_persistent_data=True
s.render.use_stamp_filename=False  # Do not record local file paths.
s.render.resolution_x=a.width;s.render.resolution_y=round(a.width*5/8)
s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG' if a.png else 'JPEG';s.render.image_settings.quality=a.quality
s.cycles.samples=a.samples;s.cycles.use_adaptive_sampling=a.samples>12
if a.samples<20:s.cycles.max_bounces=4
s.view_settings.exposure+=a.exposure
cams={o['Код вида']:o for o in s.objects if o.type=='CAMERA'}
items=[int(i)for i in a.views.split(',')]if a.views!='all'else sorted(cams)
if a.isolate:
    for col in s.collection.children:
        if col.name[0] not in a.isolate+'XL':col.hide_render=True
if a.open:
    removed=0
    for ob in s.objects:
        if ob.get('Группа')=='Кресла партера':
            removed+=ob.get('Число экземпляров',0);ob.hide_render=True
    assert removed==2506,removed
def districts(i):
    # Keep every mesh, world, emitter and directly visible background.
    # Only distant area lamps can be disabled, in groups. The full main
    # dome studies use all lamps. Isolation is for quick proofs only.
    if i in {1,2,3,8,10,99,100}:return ''
    if i<12:return 'ABCGJ'
    if i<20:return 'ABCK'
    if i<28:return 'ABCGK'
    if i<37:return 'DEGK'
    if i<45:return 'ADEGK'
    if i<56:return 'F'
    if i<59:return 'DEG'
    if i<62:return 'AG'
    if i<65:return 'CG'
    if i<74:return 'H'
    if i==74:return 'ACH'
    if i<90:return 'AJK'if i==76 else 'JK'
    if i<93:return 'CGK'
    if i<95:return 'H'
    if i<97:return 'JK'
    return 'H'
lamps=[o for o in s.objects if o.type=='LIGHT']
# The mirror in the diplomatic reception room would otherwise reflect
# the rectangular studio fills. Leave real geometry, lamps, window glass
# and diffuse lighting intact. Only the printed close-up needs this mask.
softboxes=[(light,light.visible_glossy) for light in lamps
           if light.get('Зона')=='F3' and light.data.energy in (197.,632.,2228.)]
normal_ev=s.view_settings.exposure
last=None
for i in items:
    ob=cams[i]
    out=a.output/('%02d%s%s'%(i,'-Arena' if a.open else '', '.png' if a.png else '.jpg'))
    if a.skip and out.is_file()and out.stat().st_size>2000:continue
    keep=districts(i) if a.local_lights else ''
    if keep!=last:
        for lamp in lamps:lamp.hide_render=bool(keep and lamp['Зона'][0]not in keep)
        last=keep
        print('LIGHTS',keep or 'all',sum(not q.hide_render for q in lamps),'of',len(lamps),flush=True)
    if a.local_lights:
        # Balance the missing studio reflections on the rest of the room.
        s.view_settings.exposure=normal_ev+(.235 if i==53 else 0.)
        for lamp,original in softboxes:
            lamp.visible_glossy=False if i==53 else original
        if i==53:
            print('MIRROR 053 | fill panels out of glossy rays:',len(softboxes),flush=True)
    s.frame_set(ob['Кадр']);s.camera=ob
    s.render.filepath=str(out)
    now=time.monotonic()
    assert s.camera==ob,'Resolution of camera marker failed'
    print('VIEW_BEGIN',ob.name,flush=True)
    bpy.ops.render.render(write_still=True,scene=s.name)
    assert out.is_file()and out.stat().st_size>=1888
    print('VIEW_END',ob.name,'%.2fs'%(time.monotonic()-now),out.stat().st_size,flush=True)


