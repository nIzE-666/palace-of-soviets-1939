# -*- coding:utf-8 -*-
"""Two supplementary views looking OUT from +74.641 m in the preserved
exterior, not two extra floor claims. Only sets temporary render settings in
a background copy of Blender; no scene changes are saved to the file.
"""
import bpy,sys,time,argparse
from mathutils import Vector
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from programme import EXTNAME
p=argparse.ArgumentParser()
p.add_argument('--output',type=Path,required=True)
p.add_argument('--samples',type=int,default=16)
p.add_argument('--width',type=int,default=1920)
p.add_argument('--skip',action='store_true')
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
a.output.mkdir(parents=True,exist_ok=True)
S=bpy.data.scenes[EXTNAME];bpy.context.window.scene=S;S.frame_set(1)
# Marker-bound production cameras otherwise override the temporary camera at render.
# Only muted in this unsaved background render process.
for marker in list(S.timeline_markers):marker.camera=None
S.render.use_stamp_filename=False
S.render.resolution_x=a.width;S.render.resolution_y=round(a.width*.625)
S.render.resolution_percentage=100;S.render.image_settings.file_format='JPEG'
S.render.image_settings.quality=97;S.render.use_persistent_data=True
S.cycles.device='CPU';S.cycles.samples=a.samples
S.render.use_border=False
for name,pt,target,f in (
    ('T1',(-73.428,-85.976,76.365),(-387.7,-948.84,27.792),42.166),
    ('T2',(-85.995,-23.817,76.39),(-369.843,-199.774,14.636),29.346)):
    out=a.output/(name+'.jpg')
    if a.skip and out.exists():continue
    obj=bpy.data.objects.new(name,bpy.data.cameras.new(name))
    S.collection.objects.link(obj)
    obj.location=pt;obj.rotation_euler=(Vector(target)-Vector(pt)).to_track_quat('-Z','Y').to_euler()
    obj.data.lens=f;obj.data.clip_end=7500.;obj.data.clip_start=.137
    S.camera=obj;S.render.filepath=str(out)
    start=time.monotonic()
    print('VIEW_BEGIN',name,flush=True)
    bpy.ops.render.render(write_still=True,scene=S.name)
    print('VIEW_END',name,round(time.monotonic()-start,2),out.stat().st_size,flush=True)

