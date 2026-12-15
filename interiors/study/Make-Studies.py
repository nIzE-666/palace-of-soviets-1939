# -*- coding: utf-8 -*-
"""Create Three-Distances.blend from the published interiors and Light-Study.py.
Blender 4.3.2 in background mode only. Use the command in Readme.txt.
No panels or startup scripts need to be installed. Output must be a new file.
"""
from pathlib import Path
import bpy,sys,runpy,argparse,hashlib,json
from mathutils import Vector

def sha256(f):
    h=hashlib.sha256()
    with f.open('rb') as rd:
        for block in iter(lambda:rd.read(2**20),b''):h.update(block)
    return h.hexdigest()
def log(*v):print(*v,flush=True)
def group(label,tag='COLOR_04'):
    c=bpy.data.collections.new(label);c.color_tag=tag
    return c
def short(s):return s.encode('utf8')[:60].decode('utf8','ignore')
def arrange(nt):
    # Lay out generated node graphs without altering any sockets.
    levels={v:0 for v in nt.nodes}
    for n in range(len(levels)):
        step=False
        for a in nt.links:
            k=levels[a.to_node]+1
            if levels[a.from_node]<k:levels[a.from_node]=k;step=True
        if not step:break
    columns={}
    for node in nt.nodes:columns.setdefault(levels[node],[]).append(node)
    for x,stack in columns.items():
        cursor=0
        for node in stack:
            node.location=(460.-x*330.,280.-cursor)
            cursor+=max(435,122+len(node.inputs)*32,len(node.outputs)*34+180)
            node.select=False
def rigstats(s,links):
    return [(tuple(float(q)for row in ob.matrix_world for q in row),ob.data.type,
             float(ob.data.energy),tuple(ob.data.color),ob.visible_glossy)
            for ob in links if ob.type=='LIGHT' and not ob.hide_render]
def settings(s):
    cam=s.camera
    return (tuple(cam.location),tuple(cam.rotation_euler),cam.data.lens,cam.data.shift_y,
            cam.data.dof.focus_distance,cam.data.dof.aperture_fstop,s.view_settings.exposure,
            tuple(s.world.node_tree.nodes['Background'].inputs['Color'].default_value))
def nested(col):
    yield col
    for n in col.children:yield from nested(n)
def clean_display():
    for area in bpy.context.screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.use_local_camera=False
            space.clip_start=.028;space.clip_end=4700
            space.overlay.show_overlays=False
            space.shading.type='SOLID';space.shading.color_type='MATERIAL'
            space.shading.light='STUDIO';space.shading.show_cavity=True
            space.shading.cavity_type='WORLD'
            space.region_3d.view_perspective='CAMERA'
            space.region_3d.view_camera_zoom=5.2
            space.region_3d.view_camera_offset=(0.,0.)
        elif area.type=='PROPERTIES':
            try:area.spaces.active.context='SCENE'
            except (TypeError,ValueError):pass
def main():
    if not bpy.app.background:
        raise RuntimeError('Run a new background Blender process. See Readme.txt.')
    inp=Path(bpy.data.filepath).resolve(strict=True)
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,required=True)
    conf=parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    out=conf.out.resolve()
    if out==inp or out.suffix.lower()!='.blend' or out.exists()or conf.out.is_symlink():
        raise FileExistsError('Choose a new .blend file, not an existing file or the source.')
    before=sha256(inp)
    if len(bpy.data.libraries)or not any(k.name.startswith('01 · Дворец изнутри')for k in bpy.data.scenes):
        raise RuntimeError('Pass the interiors .blend, not a lighting study or the city.')
    external_script=Path(__file__).resolve().with_name('Light-Study.py')
    saved_args=sys.argv[:]
    try:
        sys.argv=['blender','--','--to',str(out.parent),'--only','A','--check']
        study=runpy.run_path(str(external_script))
    finally:sys.argv=saved_args
    root=study['scene']
    assert len(root.timeline_markers)==100 and root.camera==study['cams'][34]
    old=set(bpy.data.scenes)
    shared=group('01 · Архитектура | Общая','COLOR_04')
    letters='ABC'
    title=['Над лестницей','Зал Конституции','Секретариат']
    eyes=[1.633,1.544,1.527]
    views=[34,12,83]
    human=[11,13,5]
    dynamic={study['emitters'][k]for k in ('day','lampgreen')}
    stage=study['group']
    base=set(root.objects)-set(stage.objects)
    assert len(base)==8527
    moving={o for o in base if o.type=='MESH' and any(s.material in dynamic for s in o.material_slots)}
    moving.update(study['terrace'])
    assert not any(ob.get('Только образец',False) for ob in moving)
    lamps=[o for o,_,_ in study['base_lamps']]
    to_unlink=moving|set(lamps)|set(study['cams'].values())
    static=base-to_unlink
    assert not any(ob.type in ('LIGHT','CAMERA')for ob in static)
    snapshots=[];controls=[];staged=[]
    log('Shared objects',len(static),'optical objects',len(moving))
    for idx,k in enumerate(letters):
        if idx:
            bpy.context.window.scene=root
            stage.hide_render=True
            stage=bpy.data.collections.new('Световая проба / '+k)
            root.collection.children.link(stage)
            study['setup'](k,stage)
            bpy.context.view_layer.update()
            study['ground'].lens(root.camera.location)
        assert root.camera==study['cams'][views[idx]] and root.frame_current==views[idx]
        staged.append(stage)
        # Scene.copy isolates the compositor, view and Cycles settings.
        target=root.copy()
        assert target.collection!=root.collection and target.node_tree!=root.node_tree
        target.name=k+' · '+title[idx]
        target.world=root.world.copy();target.world.name='Небо · '+k
        while len(target.timeline_markers):target.timeline_markers.remove(target.timeline_markers[0])
        for ch in list(target.collection.children):target.collection.children.unlink(ch)
        for ob in list(target.collection.objects):target.collection.objects.unlink(ob)
        assert len(target.objects)==0
        target.collection.children.link(shared)
        devices=group('02 · Оптика | '+k,'COLOR_05')
        original=group('03 · Светильники | '+k,'COLOR_03')
        guests=group('04 · Посетители | '+k,'COLOR_02')
        studio=group('05 · Постановка | '+k,'COLOR_06')
        for block in (devices,original,guests,studio):target.collection.children.link(block)
        cam=root.camera.copy();cam.data=root.camera.data.copy()
        for prop in ('Код вида','Кадр','Название','Точка наведения'):
            if prop in cam:del cam[prop]
        cam.name='Камера '+k+' · '+title[idx]
        cam.data.name='Объектив · '+k
        cam['Глаз, м']=eyes[idx];cam['Вид для сравнения']=views[idx]
        ray=cam.rotation_euler.to_matrix()@Vector((0.,0.,-1.))
        cam['Точка фокуса']=list(cam.location+ray*cam.data.dof.focus_distance)
        studio.objects.link(cam);target.camera=cam
        target.frame_start=target.frame_end=views[idx]
        target['Переключение вида']='В списке сцен выберите A, B или C. Каждая статична.'
        target['Исходная сцена']='01 · Дворец изнутри | 1939 в модели Palace-1939-Interiors.blend'
        target['Назначение']='Статический световой этюд • постановка по мотивам проекта 1939 года'
        target['Сравнить']=str(views[idx])+'.jpg в 03-Views. Похожее место, другая точка наблюдения.'
        target['Введение']='См. текст 00 · Три расстояния. Общая архитектура, отдельные свет и посетители.'
        target.render.filepath='//Study-'+k+'-'
        target.render.use_stamp_filename=False
        for layer in target.node_tree.nodes:
            if layer.type=='R_LAYERS':layer.scene=target
        arrange(target.node_tree)
        swaps={m:m.copy() for m in dynamic}
        for oldmat,newmat in swaps.items():
            newmat.name=short(k+' · '+oldmat.name)
            arrange(newmat.node_tree)
        for ob in sorted(moving,key=lambda o:o.name):
            copy=ob.copy();copy.name=short(k+' · '+ob.name)
            for source_slot,local_slot in zip(ob.material_slots,copy.material_slots):
                if source_slot.material in swaps:
                    local_slot.link='OBJECT';local_slot.material=swaps[source_slot.material]
            assert all(slot.material not in dynamic for slot in copy.material_slots)
            devices.objects.link(copy)
        # A dormant light is not copied into a still that does not use it.
        lit={}
        for ob in lamps:
            if ob.hide_render:continue
            cp=ob.copy()
            if ob.data not in lit:
                lit[ob.data]=ob.data.copy()
                lit[ob.data].name=short(k+' · '+ob.data.name)
            cp.data=lit[ob.data];cp.name=short(k+' · '+ob.name)
            original.objects.link(cp)
        for ob in list(stage.objects):
            if ob.name.startswith('Посетитель'):
                ob.name=k+' · Гость %02d'%(len(guests.objects)+1)
                ob['Статус']='Условная фигура для масштаба'
                guests.objects.link(ob)
            else:
                ob.name=short(k+' · '+ob.name)
                studio.objects.link(ob)
        assert len(guests.objects)==human[idx]
        active=rigstats(root,lamps)
        assert settings(root)==settings(target)
        assert sorted(active)==sorted(rigstats(target,original.objects))
        globalsnap=(settings(root),sorted(active),len(studio.objects),len(guests.objects))
        controls.append(globalsnap);snapshots.append(target)
        log('Captured',k,'lights',len(active),'guests',len(guests.objects),'optics',len(moving))
    # Strip temporary cameras and optical overrides from a private, in-memory
    # hierarchy. No datablock in the on-disk input is written to.
    for coll in list(nested(root.collection)):
        if coll in staged:continue
        for ob in list(coll.objects):
            if ob in to_unlink:coll.objects.unlink(ob)
    for ob in root.collection.objects:
        if ob in static:shared.objects.link(ob)
    for collection in root.collection.children:
        if collection not in staged:shared.children.link(collection)
    assert set(shared.all_objects)==static
    for target,stef in zip(snapshots,controls):
        assert settings(target)==stef[0]
        assert len([ob for ob in target.objects if ob.type=='CAMERA'])==1
        assert len([ob for ob in target.objects if ob.name[1:].startswith(' · Гость ')])==stef[-1]
        assert len(set(ob.get('Зона')for ob in shared.all_objects if ob.get('Зона')))>=35
    first=snapshots[0]
    bpy.context.window.scene=first
    # Drop the two source scenes from memory only, then make a separate
    # self-contained file with no library links and no executable text.
    for source in old:bpy.data.scenes.remove(source,do_unlink=True)
    for oldnote in list(bpy.data.texts):bpy.data.texts.remove(oldnote,do_unlink=True)
    note=bpy.data.texts.new('00 · Три расстояния');note.use_fake_user=True
    note.write('''ДВОРЕЦ СОВЕТОВ   /   ТРИ РАССТОЯНИЯ

Три статических этюда. В правом верхнем углу Blender выберите сцену A, B или C.
Num 0 возвращает к камере. F12 рассчитывает кадр. Для быстрого осмотра
оставьте режим Solid. Модель, свет, посетители и реквизит трёх постановок
доступны для редактирования. В каждой сцене по одной камере.

A   Обход Малого зала.               Рядом с видом 34.
B   Зал Конституции.                 Рядом с видом 12.
C   Кабинет секретариата.            Рядом с видом 83.

01   Архитектура общая для трёх сцен. Изменение стены отразится во всех.
02   Оптические варианты фонов и плафонов.
03   Включённые светильники данного этюда.
04   Условные фигуры, 11 в A, 13 в B и 5 в C.
05   Камера, солнце, воздух, вспомогательная подсветка и реквизит.

Выбор света и людей не был утверждён авторами проекта. Размещение этажа
и часть интерьеров условны. Границы достоверности: 04-Source/Zones.txt.
Здесь нет городской сцены. Этот файл не изменяет основную модель.
''')
    if len(bpy.data.libraries):raise RuntimeError('Unexpected external library.')
    bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=False,do_recursive=True)
    assert len(bpy.data.scenes)==3 and len(bpy.data.cameras)==3
    assert all(s.cycles.samples==40 and not s.cycles.use_animated_seed for s in snapshots)
    for snap in snapshots:
        bpy.context.window.scene=snap
        snap.frame_set(snap.frame_start)
        bpy.context.view_layer.update()
        assert snap.camera is not None and len(snap.timeline_markers)==0
    bpy.context.window.scene=first
    clean_display()
    bpy.context.preferences.filepaths.save_version=0
    out.parent.mkdir(parents=True,exist_ok=True)
    if out.exists():raise FileExistsError('Output already exists.')
    bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True,copy=True,relative_remap=False)
    assert out.stat().st_size>1_000_000 and sha256(inp)==before
    log('Saved',out.name,out.stat().st_size,'bytes. Input SHA-256 unchanged.')
if __name__=='__main__':main()

