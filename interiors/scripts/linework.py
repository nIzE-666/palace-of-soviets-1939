# -*- coding:utf-8 -*-
"""Native, layered vector intersections. Input: sections.py .NPZ.
Can be run by CPython 3.10+ with NumPy or by Blender 4.3.2's own Python.
No external links, fonts or resources in the geometry. Source units = mm.
"""
from pathlib import Path
import os,sys,json,argparse,math
import numpy as np
from xml.sax.saxutils import escape,quoteattr
sys.path.insert(0,str(Path(__file__).resolve().parent))
from programme import ZONES
ORDER=['LONG','CROSS','WING','SPINE','G0','G9','G18','B3','B2','B1','R40','T69','T74','T108']
SCALES=dict(zip(ORDER,[1250,1000,1250,1000,1250,1250,1250,1000,1000,1000,1000,750,1000,750]))
NAMES=[
'Продольное сечение','Поперечное сечение','Лестница у главного фойе','Два подъёма к высотной части',
'Входы под стилобатом','Уровень парадных дверей','Кольцо и переход между залами',
'Трюм и нижнее служебное кольцо','Среднее кольцо и лаборатория','Верхнее служебное кольцо',
'Группа приёмов','Пересадка над сводом','Кромка открытой террасы','Условный ярус кабинетов']
TITLE=dict(zip(ORDER,NAMES))
FLOORS=dict(zip(ORDER[4:],[0.,9.,18.,-12.6,-8.4,-4.2,40.,69.,74.641,108.]))
def window(coors,z0,z1):
    # Interval clip in Z. Used only in the annotated book.
    for p,q in zip(coors,coors[1:]):
        a=q[2]-p[2]
        if abs(a)<1.e-8:
            if z0<=p[2]<=z1:yield p,q
        else:
            u,v=sorted(((z0-p[2])/a,(z1-p[2])/a))
            u=max(0.,u);v=min(1.,v)
            if u<v:
                yield tuple(r+(s-r)*u for r,s in zip(p,q)),tuple(r+(s-r)*v for r,s in zip(p,q))
def plan(k):return k in FLOORS
def oriented(k,xy):
    # In plan the river (-X) is up; Small Hall (+Y) is to the right.
    # Vertical coordinates use the basis declared by sections.py.
    return (xy[1],-xy[0]) if plan(k) else (xy[0],xy[1])
def bounds(k,meta):
    p,q=meta['planes'][k]['bounds_m'];p,q=oriented(k,p),oriented(k,q)
    return min(p[0],q[0]),min(p[1],q[1]),max(p[0],q[0]),max(p[1],q[1])
def ink(zone,kind):
    if zone[0]=='K':return '#838982',.125
    return ('#1C393B',.145) if kind=='B'else('#905D33',.113)
def rows(arr,k):
    for label in sorted((s for s in arr.files if s.startswith(k+'_')),key=lambda t:(t.split('_')[1][0]!='K',t)):
        _,zone,kind=label.split('_')
        a=arr[label]
        if plan(k):
            a=a[:,[1,0,3,2]]
            a[:,[1,3]]*=-1
        yield zone,kind,a
def draw_svg(k,arr,meta,path):
    factor=SCALES[k];pad=6*factor
    x0,y0,x1,y1=[round(v*1000)for v in bounds(k,meta)]
    width=x1-x0+2*pad;height=y1-y0+2*pad
    with path.open('x',encoding='utf-8',newline='\n')as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        f.write('<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="%.3fmm" height="%.3fmm" viewBox="%d %d %d %d">\n'%(width/factor,height/factor,x0-pad,-y1-pad,width,height))
        f.write('<title>'+escape(TITLE[k])+' · Дворец Советов · 1939</title>\n')
        desc='Сечение цифровой модели, не подлинный лист. 1 единица = 1 мм модели. Масштаб 1:'+str(factor)+'. '
        desc+=('Вверх: −X (река). Вправо: +Y (Малый зал).' if plan(k) else 'Вверх: +Z. Горизонтальная ось: см. Planes.json.')
        f.write('<desc>'+escape(desc)+'</desc>\n<g transform="scale(1,-1)" fill="none" stroke-linecap="round">\n')
        strokes=0
        for zone,kind,a in rows(arr,k):
            tone,stroke=ink(zone,kind)
            name=zone+' · '+ZONES[zone]['title']+(' · расстановка'if kind=='I'else'')
            f.write('<g id="%s-%s" inkscape:groupmode="layer" inkscape:label=%s stroke="%s" stroke-width="%.2f">\n'%(zone,kind,quoteattr(name),tone,stroke*factor))
            for off in range(0,len(a),1200):
                sub=a[off:off+1200]
                f.write('<path d="'+''.join('M%d %dL%d %d'%tuple(pts)for pts in sub)+'"/>\n')
            f.write('</g>\n')
            strokes+=len(a)
        f.write('</g></svg>\n')
    assert strokes==meta['planes'][k]['segments']
    return strokes
def make(arr,dst):
    meta=json.loads(arr['_planes'].tobytes().decode())
    if dst.exists()and any(dst.iterdir()):raise FileExistsError('Choose an empty folder.')
    dst.mkdir(parents=True,exist_ok=True);n=0
    for i,k in enumerate(ORDER):
        target=dst/('%02d-%s.svg'%(i+1,k))
        n+=draw_svg(k,arr,meta,target)
        meta['planes'][k].update(scale=SCALES[k],svg=target.name,name=TITLE[k])
        print(target.name,meta['planes'][k]['segments'],flush=True)
    meta['notes']=['Equations of planes: dot(point_m,normal) = dist (m).',
     'NPZ array endpoints: integer millimetres with axes u, v. Bounds in metres.',
     'SVG: source units in mm before scale(1,-1). Plans are reoriented (+Y right, -X upward); section basis unchanged.',
     'These are cross-sections of the model, not 1939 blueprints.']
    (dst/'Planes.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf8')
    print('strokes',n,flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--cuts',type=Path,required=True);parser.add_argument('--out',type=Path,required=True)
    argv=sys.argv[sys.argv.index('--')+1:] if '--'in sys.argv else sys.argv[1:]
    args=parser.parse_args(argv)
    with np.load(args.cuts,allow_pickle=False)as arr:make(arr,args.out)
