# -*- coding: utf-8 -*-
"""Read the actual .blend, compare H/J sectors to the path records, and
generate a searchable directory and a printable schematic. No scene edits.
Usage after extraction:
  blender -b Palace-1939-Interiors.blend --disable-autoexec --python-exit-code 1 \
    -P scripts/directory.py -- an-empty-folder
"""
from pathlib import Path
from math import sin,cos,hypot,pi,atan2,dist
from collections import Counter,defaultdict
from html import escape as E
import sys,json,xml.etree.ElementTree as ET
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from programme import HOUSE
# Sector layout (for finding artwork, not an architectural dimension).
TURNS=2*pi
AZ=11*pi/16
HUES={
    'ГРИМЁРНАЯ':('#c5ded8','Гримёрная'),
    'КОСТЮМЫ':('#dbb996','Костюмерная'),
    'РЕПЕТИЦИИ':('#9dbbb1','Репетиционная'),
    'ВЕНТИЛЯЦИЯ':('#adbed4','Вентиляция'),
    'ПРИБОРНАЯ':('#d8c9dc','Приборная'),
    'ЛАБОРАТОРИЯ':('#eeab8f','Лаборатория'),
    'ХОД':('#fffcf3','Проход')}
COAL='#172f32';SEA='#195852';BROWN='#894834';PAPER='#f8f6ed';GRAY='#536b67';LINE='#c9c7ba'
def p(a,r,h=0.):return r*sin(a),-r*cos(a),h
def load_data():
    import bpy
    from mathutils import Vector
    scene=bpy.data.scenes[HOUSE]
    routes=json.loads((HERE.parent/'reference/routes.json').read_text(encoding='utf-8'))
    db={r['name']:r for r in routes['routes']}
    cams=defaultdict(list);records={}
    for o in scene.objects:
        if o.type!='CAMERA':continue
        x,y,z=o.matrix_world.translation
        r=hypot(x,y);a=atan2(x,-y)
        if -12.6<z<0 and 78.7<r<87.6:
            key=(int((z+12.6)//4.2),round(a*48/TURNS)%48)
        elif 108<z<114.35 and 29.88<r<60.18:
            key=(3,round((a-AZ)*16/TURNS)%16)
        else:continue
        cams[key].append(o['Код вида'])
    for o in scene.objects:
        if o.type!='MESH':continue
        zone=o.get('Зона','')
        if zone in ('H2','H3','H4') and o.data.name.startswith('ИН· Пролёт • '):
            x,y,z=o.matrix_world.translation
            n=round((z+12.6)/4.2);j=round(atan2(x,-y)*48/TURNS)%48
            assert 0<=n<3
            h=round(-12.60+4.20*n,3)
            a=j*TURNS/48
            anchor=p(a,83.25,h)
            assert dist(anchor,(x,y,z))<.0001,o.name
            title=o.data.name.partition(' • ')[2].upper()
            assert title in HUES and title in o.name,(title,o.name)
            route=f'H{n}/{j:02d}'
            assert db[route]['hits']==[],route
            for pt,r in zip(db[route]['polyline'],(89.44,76.823)):
                assert dist(pt,p(a,r,h))<.001
            code=route
        elif zone in ('J2','J3') and o.get('Группа')=='Отделка':
            if dist(o.matrix_world.translation,(0.,0.,108.))>.0001:continue
            n=3
            x,y,_=o.matrix_world.to_3x3() @ Vector((0.,-1.,0.))
            j=round((atan2(x,-y)-AZ)*16/TURNS)%16
            a=AZ+j*TURNS/16
            assert dist((x,y,0.),p(a,1.))<.0001
            title=o.name.partition('  ')[2].split('.')[0].upper()
            assert title, o.name
            route=f'J-office-{j:02d}'
            assert db[route]['hits']==[],route
            anchor=p(a,33.6 if j==12 else 36.007,108.)
            assert dist(anchor,db[route]['polyline'][1])<.001
            code=f'J · {j+1:02d}'
        else:continue
        key=(n,j)
        assert key not in records,(o.name,key,records.get(key))
        records[key]=dict(zone=zone,route=route,title=title,name=o.name,xyz=anchor,code=code,
                          views=sorted(cams.get(key,[])))
    assert len(records)==160 and len(cams)==15,(len(records),len(cams),cams)
    assert all((n,j)in records for n in range(4)for j in range(16 if n==3 else 48))
    assert sum(r['title']=='ХОД'for r in records.values())==12
    for n in range(3):assert sum(records[n,j]['title']=='ХОД' for j in range(48))==4
    assert [records[3,j]['title']for j in range(16)]==[
      'ВЕСТИБЮЛЬ','ГАРДЕРОБ','ОТДЕЛ','ЗАМЕСТИТЕЛЬ','КАБИНЕТ','ЗАМЕСТИТЕЛЬ','СЕКРЕТАРИАТ','КАФЕТЕРИЙ',
      'СОБРАНИЯ','СТОЛОВАЯ','ОТДЕЛ','КНИГОХРАНЕНИЕ','ЧИТАЛЬНЫЙ ЗАЛ','АРХИВ','ПРИЁМНАЯ','ВЕСТИБЮЛЬ']
    print('Directory: verified 144 service bays and 16 conditional tower sectors.',flush=True)
    return records
def table(db):
    count=Counter(r['title']for key,r in db.items()if key[0]!=3)
    text=['ДВОРЕЦ СОВЕТОВ  /  ПОИСК ПОВТОРЯЮЩИХСЯ ПОМЕЩЕНИЙ',
       'Служебные кольца H и условный ярус J   •   схема Rooms.svg','',
       'Это указатель к двум участкам модели, а не опись Дворца. Номера наши.',
       'Ищите объект из последнего столбца в Outliner сцены «01 · Дворец изнутри | 1939».',
       'Чтобы попасть к нему, выделите строку, наведите курсор на здание и нажмите',
       'точку на цифровом блоке (View → Frame Selected / «Показать выделенное»).',
       'Удобно посмотреть путь насквозь в режиме Alt+Z. Если указаны виды, откройте',
       'соответствующий кадр этой сцены и нажмите 0 на цифровом блоке.',
       'Вид отмечает положение камеры, а не все попавшие в неё помещения.','',
       'Ось +Y ведёт к Малому залу; +X к Волхонке. Единицы координат — метры.',
       'На схеме +Y сверху, +X справа. Для H показан центр модуля, для J точка',
       'проверенного входа, а не начало координат объекта. Z отсчитана от местного нуля.',
       'Трассы проверены по оси в модели; это не результаты строительной экспертизы.',
       'Коды трасс соответствуют полю name в reference/routes.json.','',
       'На каждом уровне H — 44 помещения и 4 прохода. Все три вместе:']
    for k,(col,label)in HUES.items():text.append(f'    {count[k]:>3}  {label}')
    text+=['','H0, H1, H2 в первом столбце — префиксы трасс, не коды коллекций.',
       'J — один условный ярус. Его секторы 01–16 совпадают с номерами на с. 29 атласа.',
       'В столбце «Зона» приведена коллекция модуля. Группа лестницы может отличаться.',
       'Источники и границы достоверности: Zones.txt и Research.txt.']
    for n,t in enumerate(('H0   −12,60 м','H1   −8,40 м','H2   −4,20 м','J    +108,00 м')):
        text.extend(['','',t,'','Код     Зона  Назначение             X        Y        Z     Виды       Трасса          Объект Blender'])
        for j in range(16 if n==3 else 48):
            r=db[n,j]
            code=r['code'];zone=r['zone'];name=r['name'];route=r['route'];title=r['title'].capitalize()
            view=','.join(f'{k:02d}'for k in r['views']) or '·'
            pos=' '.join(('%+8.3f'%(v if abs(v)>.0001 else 0.)).replace('.',',')for v in r['xyz'])
            text.append(f'{code:7s} {zone:5s} {title:15s} {pos}    {view:10s} {route:15s} {name}')
    return '\n'.join(text)+'\n'
def chart(db):
    a=['<?xml version="1.0" encoding="UTF-8"?>',
      '<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 1680 1188">',
      '<title>Дворец Советов • 160 секторов модели</title>',
      '<desc>Условное деление трёх служебных колец и одного яруса башни. Не архивный чертёж.</desc>',
      '<rect width="1680" height="1188" fill="'+PAPER+'"/>']
    def t(x,y,s,b=18,c=COAL,weight=400,anchor='start',serif=False):
        f="Georgia, 'DejaVu Serif', serif"if serif else "Arial, 'DejaVu Sans', sans-serif"
        a.append(f'<text x="{x:.3f}" y="{y:.3f}" font-family="{f}" font-size="{b}" font-weight="{weight}" text-anchor="{anchor}" fill="{c}">{E(str(s))}</text>')
    def line(y,x1=54,x2=1626):a.append(f'<path d="M{x1},{y} H{x2}" fill="none" stroke="{LINE}" stroke-width="1.4"/>')
    def circle(x,y,r,col,stroke='none',w=1.25):a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{stroke}" stroke-width="{w}"/>')
    def xy(x,y,r,u):return x+r*sin(u),y+r*cos(u)
    def ring(x,y,n,ro,ri):
        m=16 if n==3 else 48
        for j in range(m):
            rec=db[n,j];u=(AZ if n==3 else 0)+j*TURNS/m
            u0,u1=u-pi/m,u+pi/m
            title=rec['title']
            col=HUES[title][0]if n!=3 else {'J2':'#dbb996','J3':'#c5ded8'}[rec['zone']]
            p0,p1,p2,p3=xy(x,y,ro,u0),xy(x,y,ro,u1),xy(x,y,ri,u1),xy(x,y,ri,u0)
            name=E(rec['code']+' • '+rec['title'].capitalize()+' • '+rec['name'])
            a.append(f'<g id="bay_{n}_{j:02d}"><title>{name}</title>')
            a.append(('<path d="M%.2f %.2f A%d %d 0 0 0 %.2f %.2f L%.2f %.2f A%d %d 0 0 1 %.2f %.2f Z" stroke="'+PAPER+'" stroke-width="1.8" fill="'+col+'"/>')%(*p0,ro,ro,*p1,*p2,ri,ri,*p3))
            X,Y=xy(x,y,(ri+ro)/2,u)
            t(X,Y+5,'%02d'%(j+int(n==3)),15,COAL,700,'middle')
            if rec['views']:
                X,Y=xy(x,y,ro+12,u);circle(X,Y,4.6,BROWN)
            a.append('</g>')
        circle(x,y,ri,'none',SEA,1.1);circle(x,y,ro,'none',SEA,1.4)
    t(54,52,'ДВОРЕЦ СОВЕТОВ     /     МОСКВА, 1939     /     НАВИГАЦИЯ',16,BROWN,700)
    t(1626,52,'И     /     РАЗБИВКА МОДЕЛИ',16,SEA,700,'end')
    line(76)
    t(54,134,'Служебные кольца и башня',45,COAL,700,'start',True)
    t(1626,126,'К Малому залу ↑     ·     К Волхонке →',18,GRAY,400,'end')
    for n,label in enumerate(('−12,60 м','−8,40 м','−4,20 м')):
        x=(301,840,1379)[n];y=409
        ring(x,y,n,221,155)
        t(x,y-53,'H'+str(n)+'    /    00–47',16,BROWN,700,'middle')
        t(x,y+1,label,35,COAL,700,'middle',True)
        t(x,y+44,'44 помещения',19,SEA,400,'middle')
        t(x,y+72,'4 прохода',19,SEA,400,'middle')
    for x,(k,(col,w))in zip((55,270,514,781,1018,1235,1472),HUES.items()):
        a.append(f'<rect x="{x}" y="676" width="22" height="22" rx="3" fill="{col}" stroke="{LINE}"/>');t(x+34,693,w,17,COAL,700)
    line(722)
    t(54,773,'Как найти помещение',30,COAL,700,'start',True)
    circle(61,810,4.6,BROWN);t(80,816,'Точка снаружи кольца отмечает камеру в этом секторе.',17)
    for u,w in enumerate([
        'Соберите код из номера кольца и сектора. Пример: H1/06.',
        'В Rooms.txt найдите код и скопируйте имя объекта',
        'из последнего столбца в поиск Outliner в Blender.',
        'Для быстрого просмотра откройте кадр 93 или 94.',
        '',
        'Не путайте H1/06 с коллекцией H1. Это трасса в лаборатории',
        'на отметке −8,40 м. Лаборатория относится к коллекции H4.']):
        t(54,853+u*29,w,17,GRAY)
    ring(888,921,3,152,85)
    t(888,914,'Башня',20,COAL,700,'middle',True);t(888,944,'+108 м',17,SEA,700,'middle')
    t(1090,772,'Один условный ярус',28,COAL,700,'start',True)
    for u,(k,w)in enumerate([
        ('01, 02','Вестибюль и гардероб'),('03, 07, 11','Отделы и секретариат'),
        ('04–06','Кабинеты руководителей'),('08, 10','Кафетерий и столовая'),('09','Зал собраний'),
        ('12–14','Хранилища и читальный зал'),('15, 16','Приёмная и вестибюль')]):
        t(1090,817+u*36,k,17,BROWN,700);t(1222,817+u*36,w,17)
    t(1090,1079,'Охра: J2. Зелёный: J3. В центре зал заседаний.',16,GRAY)
    line(1108)
    t(54,1150,'Условная схема без масштаба. Координаты и имена объектов: Rooms.txt. Размеры и деление секторов не архивные.',16,GRAY)
    t(1626,1150,'H   /   J',16,SEA,700,'end')
    a.append('</svg>');xml='\n'.join(a)
    root=ET.fromstring(xml)
    assert len(root.findall('{http://www.w3.org/2000/svg}g'))==160
    return xml
if __name__=='__main__':
    out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
    out.mkdir(exist_ok=True,parents=True)
    assert not any((out/f).exists()for f in ('Rooms.svg','Rooms.txt')),'Choose a different directory.'
    db=load_data()
    (out/'Rooms.svg').write_text(chart(db),encoding='utf-8')
    (out/'Rooms.txt').write_text(table(db),encoding='utf-8-sig',newline='\r\n')
    print('Verified directory written.',flush=True)

