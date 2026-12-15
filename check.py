"""Independent, read-only scene check inside Blender 4.3.2."""
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from collections import Counter
from pathlib import Path
import hashlib,json


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def digest(file):
    with file.open('rb') as r:
        return hashlib.sha256(r.read()).hexdigest()


file=Path(bpy.data.filepath)
before=digest(file)
check(len(bpy.data.scenes)==2,'Expected two scenes')
check(not bpy.data.libraries and not bpy.data.texts, 'Unexpected dependency or script')
check(not any(im.filepath and not im.packed_file for im in bpy.data.images),'External file')
s=next(s for s in bpy.data.scenes if s.name[0]=='A')
t=next(s for s in bpy.data.scenes if s.name[0]=='B')
bpy.context.window.scene=s
bpy.context.view_layer.update()
obs=list(s.objects)
points=next(x for x in obs if x.name.startswith('20 999'))
base=next(x for x in bpy.data.objects if x.name.startswith('Reference'))
check(base not in obs, 'Base chair linked into the active scene')
unique=next(x for x in obs if x.name.startswith('001'))
check(len(points.data.vertices)==20999,'Vertex count')
check(len(base.data.vertices)==len(unique.data.vertices), 'Selected seat geometry')
check(all(abs((a.co-b.co).length)<1e-6 for a,b in zip(base.data.vertices,unique.data.vertices)),'Mesh geometry')
expected={tuple(round(k,3) for k in v.co) for v in points.data.vertices}
check(len(expected)==20999 and (0.,0.,0.) not in expected,'Seat collision')
observed=set()
counts=Counter()
for it in bpy.context.evaluated_depsgraph_get().object_instances:
    if it.object.original in (base,unique):
        counts['linked' if it.is_instance else 'direct']+=1
        observed.add(tuple(round(x,3)for x in it.matrix_world.translation))
check(observed==expected|{(0.,0.,0.)},'Evaluated positions')
check(counts==Counter(linked=20999,direct=1),str(counts))
check(len({x[0]for x in observed})==100,'Columns')
check(len({x[1]for x in observed})==210,'Rows')
check(int(s['Seats'])==len(observed),'Stored count')
for cam in (o for o in s.objects if o.type=='CAMERA'):
    xy=world_to_camera_view(s,cam,Vector((0,0,.655)))
    check(xy.z>0 and .04<xy.x<.96 and .12<xy.y<.88,'Selected seat outside framing: '+cam.name)
check(not set(s.objects).intersection(t.objects),'Independent object lists')
check(any(o.name.startswith('Typewriter / caps') and len(o.data.polygons)==3932 for o in t.objects),'Small parts')
for scene,codes in [(s,'A1 A2 A3'),(t,'B1 B2')]:
    check(scene.camera.type=='CAMERA','Active camera')
    check(set(o.name[:2]for o in scene.objects if o.type=='CAMERA')==set(codes.split()),'Camera codes')
    check((scene.render.resolution_x,scene.render.resolution_y)==(2048,1152),'Output dimensions')
    check(scene.render.engine=='CYCLES' and scene.cycles.samples==40,'Renderer')
    for ob in scene.objects:
        if ob.type=='MESH':
            check(not ob.data.validate(verbose=False),'Mesh validation '+ob.name)
check(before==digest(file),'Saved file was modified')
print('Verified: two scenes, five cameras, 20,999 linked seats + 1 selected seat. No external assets.')
print('SHA256:',before)
