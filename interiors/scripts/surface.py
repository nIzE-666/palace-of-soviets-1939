# -*- coding:utf-8 -*-
"""Metric, procedural material studies. All palettes are interpretations.
No changes to the material graph of the separate 1939 exterior scene."""
from atelier import *
def rgb(code):
    if type(code)!=str:return tuple(code)
    xp=lambda k:k/12.92 if k<=.04045 else ((k+.055)/1.055)**2.4
    return tuple(xp(int(code[j:j+2],16)/255) for j in (0,2,4))
def mix3(a,b,v):return tuple(i*(1-v)+j*v for i,j in zip(a,b))
def mat(id,title,c,rough=.44,metal=0,kind='',accent=None,power=0):
    m=bpy.data.materials.new('ИН·'+title)
    materials[id]=m;m['Учебный шифр']=id
    color=rgb(c)
    m.use_nodes=True;m.diffuse_color=(*color,1);m.roughness=rough;m.metallic=metal
    node=m.node_tree.nodes;link=m.node_tree.links
    bs=node.get('Principled BSDF')
    bs.location=(80,90);node.get('Material Output').location=(495,95)
    def new(t,x,y):
        a=node.new('ShaderNode'+t);a.location=(x,y);return a
    def assign(port,val):
        if isinstance(val,bpy.types.NodeSocket):link.new(val,port)
        else:port.default_value=val
    def setp(d,v):
        if d in bs.inputs:assign(bs.inputs[d],v)
    def put(a,**args):
        for k,v in args.items():assign(a.inputs[k.replace('_',' ')],v)
    def ramp(inp,stops,x=-190,y=200):
        n=new('ValToRGB',x,y)
        for i,(value,tone)in enumerate(stops):
            el=n.color_ramp.elements[i]if i<2 else n.color_ramp.elements.new(value)
            el.color=(*tone,1);el.position=value
        n.color_ramp.interpolation='EASE'
        assign(n.inputs[0],inp)
        return n.outputs[0]
    def noise(vec,scale,detail,roughness,distortion,x,y):
        n=new('TexNoise',x,y)
        put(n,Vector=vec,Scale=scale,Detail=detail,Roughness=roughness,Distortion=distortion)
        return n.outputs['Fac']
    setp('Base Color',(*color,1));setp('Metallic',metal);setp('Roughness',rough)
    if power:
        setp('Emission Color',(*color,1));setp('Emission Strength',power)
        if hasattr(m,'cycles'):
            if hasattr(m.cycles,'emission_sampling'):m.cycles.emission_sampling='NONE'
    if kind in ('stone','timber','patina','silk','leather','paper','plaster','mosaic'):
        tone=rgb(accent)
        tex=new('TexCoord',-1130,225)
        vec=tex.outputs['Object']
        def vecmul(size,x=-891,y=243):
            n=new('VectorMath',x,y);n.operation='MULTIPLY'
            assign(n.inputs[0],vec);assign(n.inputs[1],size);return n.outputs[0]
        if kind=='stone':
            coord=vecmul((.42,1.17,1.39))
            s=noise(coord,.388,5.4,.59,.33,-681,353)
            c=ramp(s,[(.16,tone),(.29,mix3(color,tone,.68)),(.361,color),(.439,mix3(color,tone,.22)),
                    (.451,mix3(color,tone,.85)),(.465,mix3(color,tone,.22)),(.593,color),(.72,mix3(color,tone,.47)),(.86,color)],-364,315)
            setp('Base Color',c)
            setp('Roughness',ramp(s,[(.17,(rough+.11,)*3),(.67,(rough,)*3)],-390,30))
        elif kind=='timber':
            src=vecmul((.16,2.1,3.9))
            s=noise(src,3.7,4.1,.58,.46,-691,293)
            setp('Base Color',ramp(s,[(.24,tone),(.38,color),(.52,mix3(color,tone,.44)),(.71,tone)],-417,317))
            setp('Coat Weight',.27);setp('Coat Roughness',.26)
        else:
            scale={'patina':2.65,'silk':.96,'leather':3.8,'paper':18.,'plaster':1.3,'mosaic':2.77}[kind]
            s=noise(vec,scale,3.5,.61,.15,-719,269)
            setp('Base Color',ramp(s,[(.21,tone),(.68,color)],-431,351))
            if kind=='patina':
                setp('Roughness',ramp(s,[(.19,(rough+.19,)*3),(.72,(rough,)*3)],-415,46))
            if kind in ('silk','leather'):
                setp('Sheen Weight',.22 if kind=='silk'else .085);setp('Sheen Roughness',.42)
        depth={'stone':.00038,'timber':.00053,'patina':.00034,'silk':.00033,'leather':.00052,'paper':.00023,'plaster':.0012,'mosaic':.0013}
        if kind=='mosaic':
            n=new('TexVoronoi',-729,-209);n.feature='DISTANCE_TO_EDGE'
            put(n,Vector=vec,Scale=23.0,Randomness=.3);d=n.outputs[0]
            f=ramp(d,[(.005,(.08,)*3),(.037,(.88,)*3)],-500,-189)
        else:
            scale={'stone':36.,'timber':87.,'patina':56.,'silk':136.,'leather':162.,'paper':124.,'plaster':48.}[kind]
            f=noise(vec,scale,2.1,.54,0.,-702,-231)
        n=new('Bump',-178,-271);put(n,Height=f,Distance=depth[kind],Strength=.46 if kind!='mosaic'else .73)
        setp('Normal',n.outputs[0])
    return m
def palette():
    for id,title,c,accent,r in [
            ('pearl','Кибик • слоновая кость','ece5d9','b39c91',.258),
            ('rose','Розовое облако','e6cebb','ac7468',.298),
            ('white','Молочный с серым','f0efe3','979f9d',.267),
            ('honey','Медовый мрамор','f0ce83','935836',.221),
            ('ochre','Золотистый спил','e1ae65','8f4a20',.246),
            ('teal','Уральский тёмный','244445','0b191c',.228),
            ('night','Лабрадор • антрацит','36383c','14181c',.192),
            ('oldred','Порфир • вино','84382c','451420',.206),
            ('jade','Зелёный светлый','9bb4a5','476960',.282),
            ('river','Речной серый','b4c5ca','638092',.288),
            ('ivfloor','Слоновая кость • пол','e3d2b6','aba099',.172),
            ('coolfloor','Прохладный камень • пол','c6cdcb','87949e',.194),
            ('cream','Жёлтый травертин','cbbda4','938473',.312)]:
        mat(id,title,c,r,0,'stone',accent)
    for id,title,c,accent,r,met in [
        ('brass','Латунь • полировка','efc77c','af7b42',.237,.85),
        ('gold','Золото • накладка','ecc477','cc8d49',.28,.75),
        ('bronze','Бронза тёмная','917047','403128',.376,.8),
        ('cold','Профиль • алюминий','ced2d1','95a5b1',.436,.64),
        ('chrome','Сталь • сатин','d1d4d1','859499',.211,.82),
        ('iron','Воронёная сталь','434a4e','22272a',.39,.69),
        ('verdigris','Зелёная патина','48665d','273d39',.48,.55)]:
        mat(id,title,c,r,met,'patina',accent)
    for id,title,c,ac,r,k in [
        ('oak','Морёный дуб','633c22','25180e',.336,'timber'),
        ('walnut','Орех • полировка','955632','422018',.249,'timber'),
        ('ash','Ясень','cc995a','866039',.384,'timber'),
        ('silk','Шёлк • арсенал','842e29','53111b',.61,'silk'),
        ('red','Занавес • гранат','9a2928','560b16',.708,'silk'),
        ('velvet','Бархат • индиго','294969','102943',.69,'silk'),
        ('hide','Кресло • синяя кожа','3c6384','15344b',.375,'leather'),
        ('oxhide','Кресло • бордовая кожа','8a3834','501e22',.399,'leather'),
        ('pine','Кресло • зелёный сафьян','2b554d','132f30',.374,'leather'),
        ('linen','Жаккард • скатерть','e7ddc1','b7ac94',.80,'paper'),
        ('wall','Тёплая известь','e7d9c2','c2b699',.683,'plaster'),
        ('bluewall','Зелёная известь','a8c2b9','7c918c',.64,'plaster'),
        ('track','Сланцевая крошка','8f8c83','444949',.53,'plaster'),
        ('concrete','Служебный бетон','aeaaa0','797d7d',.74,'plaster'),
        ('dome','Каннелированный сплав','efefea','d9dcdb',.64,'plaster'),
        ('blush','Бледно-терракотовая штукатурка','d0a784','9d7353',.725,'plaster')]:
        mat(id,title,c,r,0,k,ac)
    for id,title,c,r,mt in [
        ('shadow','Отбой','13191d',.6,0),('edge','Эмаль слоновая кость','e9daa9',.28,.22),
        ('carmine','Киноварь','b43825',.36,.1),('bottle','Зелёное стекло','213e2d',.126,.34),
        ('satin','Сатин','ece4d8',.322,0),('plinth','Плоскость кремовая','dbd1bc',.447,0),
        ('china','Фарфор','f9f3e6',.165,.07),('dark','Сукно','212e36',.97,0),
        ('pale','Гипс','e4d9c3',.468,0),('woodline','Ребро стола','4a2a19',.298,.08),
        ('leaf','Фикус','426441',.506,0),('leaf2','Зелень','799957',.524,0),
        ('ink','Чернильница','232625',.25,.2),('ppr','Бумага','e8dcc1',.85,0),
        ('navy','Синий лак','24466b',.37,.16),('signal','Зелёная эмаль','23675a',.337,.32),
        ('wine','Ковровая дорожка','712124',.79,0),('skyline','Ночное стекло','87a1ae',.126,.53),
        ('gem','Фацет • хрусталь','d7e6e4',.12,.68),('redgem','Фацет • стекло','c33321',.111,.3)]:
        mat(id,title,c,r,mt)
    for key,tone,ac in [('chalk','efd9b2','c89d76'),('sky','8caeb3','536c77'),
        ('gilt','eaba59','b37c30'),('ground','905136','692a22'),('coast','487380','294450'),
        ('brick','b44f2b','683731'),('olive','889062','4c5636'),('leaf','365751','172d30'),
        ('rust','c78750','934834'),('black','213031','171827'),('dust','d0b795','907158'),
        ('cloud','ece0c4','c8bba9'),('plum','653c42','341b22')]:
        mat('m_'+key,'Смальта / '+key,tone,.441,.13 if key=='gilt'else .026,'mosaic',ac)
    for k,cross,id,p in [
        ('bulb','ffdfab','Лампа накаливания',8.0),('tube','ffebc9','Скрытая рампа',3.25),
        ('op','fff4dc','Матовое стекло',3.92),('day','d6edff','За стеклом',7.6),
        ('sun','f4f2dc','Верхний свет',3.05),('star','ffe7ab','Розетка',14.85),
        ('star2','ffd688','Розетка • грань',4.1),('lit','f4e8cf','Светлая лента',.65),
        ('panel','dfece5','Отражатель',.82),('lampgreen','89c883','Лампа кабинетная',1.34),
        ('lampblue','b6d6ea','Холодная подсветка',1.28)]:
        mat(k,id,cross,.486,.025,power=p)
    mat('petal','Лепестки • киноварь','d75a50',.54)
    mat('crimson','Лепестки • бордо','962836',.52)
    mat('ivoryrose','Лепестки • слоновая кость','f9e2ce',.54)
    mat('petalpeach','Лепестки • персик','eeb99d',.51)
    glass=mat('waterglass','Тонкостенное стекло','e8f0e8',.073)
    bs=glass.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Transmission Weight'].default_value=.971
    bs.inputs['IOR'].default_value=1.475
    bs.inputs['Alpha'].default_value=.613
    mat('mirror','Амальгама • зеркала','dbe1df',.041,.992)
    materials.update(sculpt=materials['pearl'],raise_=materials['white'],cut=materials['cream'],twig=materials['bronze'])
    materials['raise']=materials['white'];materials['face']=materials['pearl']
    report('SURFACES',len(materials))

