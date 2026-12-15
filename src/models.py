"""Original geometry routines from the Palace interior workshop, isolated for this study.
Contents: metre-based modelling kernel, freestanding furniture and hand-coded keycaps.
No plan coordinates, scanned profiles, external dependencies or third-party geometry.
"""
import bpy
from math import pi, sin, cos, sqrt, atan2, acos
from mathutils import Vector, Matrix, Euler
TAU = 2*pi
materials = {}
collections = {}


def group(path):
    if not path:return bpy.context.scene.collection
    if type(path)!=str:return path
    if path in collections:return collections[path]
    root,sep,local=path.rpartition('/')
    ob=bpy.data.collections.new(local)
    group(root).children.link(ob)
    collections[path]=ob
    if root=='':ob.color_tag=['COLOR_04','COLOR_03','COLOR_02','COLOR_05','COLOR_01','COLOR_06','COLOR_07','COLOR_08'][len(collections)%8]
    return ob

def obj(cl,name,data,pos=(0,0,0),ang=0,scale=None,props=None):
    ob=bpy.data.objects.new(name,data)
    group(cl).objects.link(ob)
    ob.location=pos
    if isinstance(ang,(float,int)):ob.rotation_euler[2]=ang
    else:ob.rotation_euler=ang
    if scale is not None:ob.scale=(scale,)*3 if isinstance(scale,(float,int)) else scale
    for k,v in (props or {}).items():ob[k.encode("utf-8")[:63].decode("utf-8","ignore")]=v
    return ob

def radial(a,r,z=0,dx=0):
    return (r*sin(a)+dx*cos(a),-r*cos(a)+dx*sin(a),z)

def spin(p,a):
    x,y,z=p
    return (x*cos(a)-y*sin(a),x*sin(a)+y*cos(a),z)

def side(a,origin,local):
    return tuple(v+w for v,w in zip(origin,spin(local,a)))

def mix(a,b,t):return a+(b-a)*t

def _oct(w,d,b=0):
    u,v=w*.5,d*.5
    if b<.00001:return [(-u,-v),(u,-v),(u,v),(-u,v)]
    b=min(b,.84*u,.84*v)
    return [(-u+b,-v),(u-b,-v),(u,-v+b),(u,v-b),(u-b,v),(-u+b,v),(-u,v-b),(-u,-v+b)]

class Geo:
    def __init__(self):
        self.v=[];self.f=[];self.mi=[];self.sm=[];self.mats=[]
    def mslot(self,m):
        if m not in self.mats:self.mats.append(m)
        return self.mats.index(m)
    def faces(self,points,faces,m,sm=False):
        s=len(self.v);self.v.extend(points);k=self.mslot(m)
        if isinstance(sm,bool):
            for f in faces:
                self.f.append(tuple(s+i for i in f));self.mi.append(k);self.sm.append(sm)
        else:
            for f,q in zip(faces,sm):
                self.f.append(tuple(s+i for i in f));self.mi.append(k);self.sm.append(bool(q))
    def extend(self,other,pos=(0,0,0),ang=0,scale=1.0):
        """Combine a small mesh, preserving its material slots and face shading."""
        s=len(self.v);x,y,z=pos
        if isinstance(scale,(int,float)):sx=sy=sz=scale
        else:sx,sy,sz=scale
        cs,sn=cos(ang),sin(ang)
        self.v.extend((x+cs*sx*i-sn*sy*j,y+sn*sx*i+cs*sy*j,z+sz*k) for i,j,k in other.v)
        if sx*sy*sz>0:self.f.extend(tuple(s+i for i in f) for f in other.f)
        else:self.f.extend(tuple(s+i for i in reversed(f)) for f in other.f)
        tab=[self.mslot(m) for m in other.mats]
        self.mi.extend(tab[i] for i in other.mi);self.sm.extend(other.sm)
    def loft(self,rr,m,smooth=False,caps=True):
        """Loft horizontal or transverse CCW rings, positive along tangent."""
        n=len(rr[0]); nr=len(rr)
        assert nr>=2 and n>=3 and all(len(q)==n for q in rr)
        s=len(self.v);k=self.mslot(m)
        for row in rr:self.v.extend(row)
        if caps:
            self.f.extend((tuple(s+i for i in reversed(range(n))),tuple(s+(nr-1)*n+i for i in range(n))))
            self.mi.extend((k,k));self.sm.extend((False,False))
        for j in range(nr-1):
            a=s+j*n;b=a+n
            self.f.extend((a+i,a+(i+1)%n,b+(i+1)%n,b+i) for i in range(n))
        self.mi.extend([k]*((nr-1)*n));self.sm.extend([smooth]*((nr-1)*n))
    def box(self,x,y,z,w,d,h,m,ang=0,b=0,edge=0):
        """Box placed by centre. b clips the four long corners. edge chamfers caps."""
        if min(w,d,h)<.0001:raise ValueError((x,y,z,w,d,h,m))
        ca,sa=cos(ang),sin(ang)
        def row(dz,trim=0):
            return [(x+i*ca-j*sa,y+i*sa+j*ca,z+dz) for i,j in _oct(w-2*trim,d-2*trim,max(.0001,b-.45*trim) if b else 0)]
        if edge:
            e=min(edge,h*.28,w*.26,d*.26)
            self.loft([row(-h/2,e),row(-h/2+e),row(h/2-e),row(h/2,e)],m)
        else:self.loft([row(-h/2),row(h/2)],m)
    def slab(self,x,y,z0,z1,w,d,m,**kw):self.box(x,y,(z0+z1)*.5,w,d,z1-z0,m,**kw)
    def prism(self,xy,z0,z1,m):
        area=sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(xy,xy[1:]+xy[:1]))
        if area<0:xy=xy[::-1]
        self.loft([[(x,y,z) for x,y in xy] for z in [z0,z1]],m)
    def xz(self,xz,yf,yb,m):
        """Extrude a facade relief into the negative Y direction."""
        area=sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(xz,xz[1:]+xz[:1]))
        if area<0:xz=xz[::-1]
        self.loft([[(x,y,z) for x,z in xz] for y in [max(yb,yf),min(yb,yf)]],m)
    def lathe(self,x,y,profile,m,n=48,phase=0,smooth=True):
        a=[(cos(i*TAU/n+phase),sin(i*TAU/n+phase)) for i in range(n)]
        self.loft([[(x+r*i,y+r*j,z) for i,j in a] for z,r in profile],m,smooth)
    def cyl(self,x,y,z0,z1,r,m,n=32,r2=None,smooth=True):
        self.lathe(x,y,[(z0,r),(z1,r if r2 is None else r2)],m,n,smooth=smooth)
    def sector(self,x,y,r0,r1,a0,a1,z0,z1,m,n=20,slant=0):
        # A closed arc with radial end walls. Angles measured from -Y.
        if a1<a0:a0,a1=a1,a0
        rr=[]
        for i in range(n+1):
            a=mix(a0,a1,i/n)
            # u=-radial v=Z so u cross v points along the path
            rr.append([(x+r*sin(a),y-r*cos(a),z) for r,z in [(r1,z0),(r0,z0),(r0,z1),(r1,z1+slant)]])
        self.loft(rr,m)
    def rim(self,x,y,profile,m,n=80):
        """Solid annular moulding from a CCW profile in radius / height."""
        rr=[]
        for i in range(n):
            a=i*TAU/n;rr.append([(x+r*cos(a),y+r*sin(a),z) for r,z in profile])
        v=sum(rr,[]);l=len(profile)
        fs=[]
        for i in range(n):
            a=i*l;b=((i+1)%n)*l
            for j in range(l):
                jj=(j+1)%l;fs.append((a+j,b+j,b+jj,a+jj))
        self.faces(v,fs,m,False)
    def ring(self,x,y,z0,z1,r,width,m,n=128):
        self.rim(x,y,[(r-width,z0),(r,z0),(r,z1),(r-width,z1)],m,n)
    def ball(self,c,r,m,n=12,k=7,rot=None,smooth=True):
        if isinstance(r,(int,float)):r=(r,r,r)
        x,y,z=c;rx,ry,rz=r
        pts=[(0,0,-rz)]
        for j in range(1,k):
            a=pi*(j/k-.5);q=cos(a)
            for i in range(n):
                b=i*TAU/n;pts.append((rx*q*cos(b),ry*q*sin(b),rz*sin(a)))
        pts.append((0,0,rz));last=len(pts)-1
        if rot is not None:
            mat=Euler(rot).to_matrix()
            pts=[mat@Vector(p) for p in pts]
        pts=[(x+px,y+py,z+pz) for px,py,pz in pts]
        fs=[]
        for i in range(n):
            j=(i+1)%n;fs.extend([(0,1+j,1+i),(last,last-n+i,last-n+j)])
            for q in range(k-2):
                a=1+n*q;fs.append((a+i,a+j,a+n+j,a+n+i))
        self.faces(pts,fs,m,smooth)
    def pipe(self,pts,radii,m,n=10,sm=True,base=None,groove=0,lobes=4):
        """Parallel-transport tube through arbitrary centres. Radii may be elliptical."""
        p=[Vector(v) for v in pts]
        if isinstance(radii,(float,int)):radii=[radii]*len(p)
        rings=[];u=Vector(base) if base is not None else None
        for i,c in enumerate(p):
            t=p[min(len(p)-1,i+1)]-p[max(0,i-1)]
            if t.length<1e-6:raise ValueError(('zero segment',pts))
            t.normalize()
            if u is None or abs(u.dot(t))>.995:u=t.orthogonal()
            u=(u-t*u.dot(t)).normalized();v=t.cross(u)
            r=radii[i];rx,ry=(r,r) if isinstance(r,(float,int)) else r
            row=[]
            for j in range(n):
                a=j*TAU/n
                b=1+groove*cos(lobes*a+.12*i)
                row.append(tuple(c+u*(cos(a)*rx*b)+v*(sin(a)*ry*b)))
            rings.append(row)
        self.loft(rings,m,sm)
    def rod(self,a,b,r,m,n=8,r2=None):self.pipe([a,b],[r,r if r2 is None else r2],m,n,n>7)
    def rbox(self,a,r,z0,z1,width,depth,m,dx=0,**kw):
        x,y,_=radial(a,r,0,dx);self.slab(x,y,z0,z1,width,depth,m,ang=a,**kw)
    def mesh(self,name):
        if not self.v:return None
        me=bpy.data.meshes.new(name)
        me.from_pydata(self.v,[],self.f)
        for key in self.mats:me.materials.append(materials[key])
        if len(self.mats)>1:me.polygons.foreach_set("material_index",self.mi)
        me.polygons.foreach_set("use_smooth",self.sm)
        me.update()
        return me
    def finish(self,cl,name,pos=(0,0,0),ang=0,scale=None,props=None):
        if not self.v:return None
        me=self.mesh(name)
        return obj(cl,name,me,pos,ang,scale,props)

def back(g,w,lo,hi,y,depth,key):
    rr=[]
    for t,wd,dep in [(0,.93,.63),(.05,1,.94),(.79,1.,1.),(.948,.962,.99),(1.,.82,.44)]:
        rr.append([(x,y-.074*t+v,lo+t*(hi-lo))for x,v in octagon(w*wd,depth*dep,.019)])
    g.loft(rr,key)

def octagon(w,d,b):
    b=min(b,w*.38,d*.38)
    return [(-w/2+b,-d/2),(w/2-b,-d/2),(w/2,-d/2+b),(w/2,d/2-b),
            (w/2-b,d/2),(-w/2+b,d/2),(-w/2,d/2-b),(-w/2,-d/2+b)]

def chair(style='main'):
    """+Y is the seated view. The blue seats use a pale enamel shell,
    a leather pad and a vent, a deliberate choice between two 1939 material studies."""
    g=Geo()
    color={'main':'hide','pre':'pine','small':'oxhide','ch1':'pine','ch2':'oxhide',
           'guest':'pine','desk':'pine','hall':'hide','blue':'velvet'}[style]
    modern=style=='main';guest=style=='guest';wide=style=='pre'
    w=.464 if modern else .509 if not guest else .470
    frm='edge'if modern else 'oak'if style not in ('small','ch2')else 'walnut'
    if guest:
        for s in (-1,1):
            for t in (-1,1):
                g.box(s*.18,t*.159,.215,.034,.039,.43,frm)
        g.box(0,.0,.398,.446,.411,.058,frm,b=.024)
        g.box(0,.0,.448,.455,.435,.078,color,b=.033,edge=.017)
        back(g,.431,.41,.934,-.161,.063,frm)
        back(g,.352,.508,.882,-.134,.055,color)
        g.box(0,-.239,.813,.245,.02,.016,'brass')
        return g
    g.box(0,.002,.029,w*.813,.409,.05,'iron',b=.023)
    g.box(0,-.022,.214,w*.36,.209,.352,frm,b=.021)
    g.box(0,.079,.204,w*.282,.022,.223,'bronze')
    g.box(0,.029,.368,w*.95,.434,.085,frm,b=.027)
    g.box(0,.044,.444,w-.052,.425,.098,color,b=.031,edge=.020)
    back(g,w*.958,.359,1.045 if wide else .96,-.165,.067,frm)
    back(g,w*.813,.449,.991 if wide else .915,-.117,.095,color)
    for s in (-1,1):
        g.box(s*(w/2-.02),.012,.505,.03,.274,.303,frm,b=.006)
        g.box(s*(w/2-.022),.01,.67,.043,.411,.047,'oak' if modern else frm,b=.012,edge=.007)
        g.box(s*(w/2-.022),.21,.666,.046,.034,.041,'bronze',b=.005)
    if modern:
        g.box(0,-.228,.586,.267,.028,.129,'brass',b=.012)
        for i in range(4):
            g.box(0,-.246-i*.003,.552+i*.021,.222,.024,.010,'shadow')
        g.box(0,-.259,.819,.104,.023,.032,'bronze',b=.006)
    else:
        g.box(0,-.255,.864,.172,.031,.02,'brass')
        g.box(0,-.258,.811,.022,.028,.075,'bronze')
    return g

def lamp(hood='lampgreen'):
    g=Geo()
    g.lathe(0,0,[(0,.128),(.021,.128),(.038,.092),(.048,.058),(.053,.026),(.291,.013),(.303,.021)],'brass',18)
    for s in (-1,1):
        g.rod((0,0,.193),(.172*s,0,.352),.009,'bronze',8)
        g.rod((.169*s,0,.35),(.169*s,0,.405),.009,'bronze',8)
    g.box(0,0,.398,.329,.194,.117,hood,b=.058,edge=.048)
    g.box(0,.003,.337,.296,.159,.02,'bulb',edge=.008)
    g.box(0,0,.462,.236,.095,.023,'brass',b=.024)
    return g

def table(size=(2.8,1.12),kind=0):
    g=Geo();w,d=size
    for s in (-1,1):
        x=s*(w/2-.326)
        g.box(x,0,.353,.457,d-.163,.706,'oak',b=.043,edge=.023)
        g.box(x,0,.071,.486,d-.092,.074,'brass',b=.036)
        for j in range(3):
            g.box(x,d/2-.081,.228+j*.16,.388,.043,.147,'walnut',b=.012,edge=.009)
            g.box(x,d/2-.048,.251+j*.16,.152,.031,.021,'brass',b=.006)
    if kind:g.box(0,-d*.322,.45,w-.183,.083,.491,'oak',b=.016)
    g.box(0,0,.706,w-.063,d-.067,.108,'walnut',b=.068)
    g.box(0,0,.762,w-.018,d-.02,.018,'brass',b=.059)
    g.box(0,0,.805,w,d,.071,'walnut',b=.054,edge=.012)
    g.box(0,0,.844,w-.233,d-.154,.013,'pine',b=.037)
    return g

def writing(g,x,y,z,variant=0):
    for j in range(3):g.box(x+.007*j,y+j*.008,z+.005+.006*j,.225,.312,.005,'ppr',ang=j*.078)
    g.box(x-.21,y-.009,z+.026,.102,.139,.049,'ink',b=.015)
    for j in (-1,1):
        g.cyl(x-.21,y+.035*j,z+.041,z+.093,.026,'brass',10)
        g.rod((x-.21,y+.035*j,z+.096),(x-.246,y+.076*j,z+.213),.004,'woodline',6)
    if variant:g.box(x+.24,y,z+.043,.181,.267,.087,'oldred',ang=-.04,edge=.011)

def apparatus(style):
    g=Geo()
    if style=='type':
        g.box(0,0,.05,.437,.357,.093,'ink',b=.034,edge=.023)
        g.box(0,-.12,.109,.408,.144,.157,'iron',b=.041,edge=.021)
        g.rod((-.247,-.119,.229),(.247,-.119,.229),.045,'ink',16)
        g.box(0,-.144,.307,.221,.018,.182,'ppr')
        for j in range(4):
            for i in range(10):
                x=(i-4.5)*.033+(j%2)*.012;y=.014+j*.044;z=.158-j*.016
                g.cyl(x,y,.083,z,.006,'bronze',5)
                g.cyl(x,y,z,z+.007,.013,'edge',8)
        g.box(0,.184,.094,.255,.015,.022,'chrome')
    if style=='phone':
        # Bakelite base, rotary finger plate and stop. The cable is a form detail.
        g.box(0.,0.,.023,.249,.276,.042,'ink',b=.046,edge=.008)
        g.box(0.,-.018,.061,.236,.225,.073,'ink',b=.044,edge=.014)
        g.box(0.,.056,.088,.186,.115,.053,'ink',b=.033,edge=.012)
        g.cyl(0.,.048,.093,.115,.085,'ink',36)
        g.cyl(.0,.048,.113,.119,.079,'brass',36)
        g.cyl(.0,.048,.119,.122,.068,'edge',36)
        g.cyl(0.,.048,.12,.125,.029,'bronze',28)
        g.cyl(0.,.048,.124,.127,.022,'ppr',24)
        for i in range(10):
            a=i*TAU*.081-.416
            x=.054*cos(a);y=.048+.054*sin(a)
            g.cyl(x,y,.121,.127,.01,'ink',12)
            g.ring(x,y,.124,.1271,.013,.003,'brass',12)
        g.box(.045,.006,.131,.043,.019,.008,'chrome',-.386,b=.004)
        for s in [-1,1]:
            g.box(.062*s,-.081,.144,.039,.043,.122,'ink',b=.013,edge=.011)
            for y in (-.108,-.059):g.cyl(.066*s,y,.182,.215,.011,'ink',8)
            g.lathe(.109*s,-.081,[(.127,.051),(.136,.056),(.15,.056),(.167,.046),(.203,.04),
                (.226,.033),(.234,.025)],'ink',20)
            g.ring(.109*s,-.081,.148,.151,.055,.004,'bronze',22)
        g.pipe([(-.121,-.081,.208),(-.082,-.081,.224),(-.044,-.081,.229),(.044,-.081,.229),
            (.086,-.081,.223),(.12,-.081,.209)],.021,'ink',12)
        g.pipe([(-.143,-.082,.188),(-.167,-.076,.181),(-.187,-.073,.132),(-.188,-.067,.063),
            (-.206,-.058,.022),(-.229,.013,.008),(-.216,.063,.007),(-.19,.085,.006),
            (-.146,.076,.009),(-.099,.047,.027)],.0045,'ink',8)
    if style=='mic':
        g.lathe(0,0,[(0,.102),(.018,.099),(.038,.043),(.048,.014),(.285,.012)],'bronze',12)
        g.rod((0,0,.273),(0,-.071,.411),.013,'brass',10)
        g.box(0,-.074,.438,.103,.082,.181,'chrome',b=.021,edge=.016)
        for j in range(7):g.box(0,-.116,.381+j*.018,.066,.01,.011,'iron')
    return g

MARKS={'А': '003A60 1454', 'Б': '6A0A00005061645505', 'В': '000A5A69665505646150 0050', 'Г': '000A6A', 'Д': '0102 022A5A52 026260', 'Е': '6A0A0060 0555', 'Ё': '6A0A0060 0555 1B2B 4B5B', 'Ж': '0002340A 303A 6062356A', 'З': '091A5A696655156461501001', 'И': '0A006A60', 'Й': '0A006A60 193857', 'К': '000A 6A0460', 'Л': '002A6A60', 'М': '000A346A60', 'Н': '000A 606A 0565', 'О': '1001091A5A69615010', 'П': '000A6A60', 'Р': '000A5A69665505', 'С': '685A1A0901105062', 'Т': '0A6A 3A30', 'У': '0A356A2000', 'Ф': '303A 16071858676453041316', 'Х': '006A 0A60', 'Ц': '0A0101515A 516160', 'Ч': '0A061555 606A', 'Ш': '0A00606A 303A', 'Щ': '0A01515A 313A 516160', 'Ъ': '0A2A205061645525', 'Ы': '0A003044352505 606A', 'Ь': '0A005061645505', 'Э': '081A5A6961501001 1565', 'Ю': '000A 0525 3021293A5A69615030', 'Я': '0045 606A1A09061555', '0': '1001091A5A69615010', '1': '083A30 0050', '2': '081A5A6967040060', '3': '091A5A696655156461501001', '4': '0A0565 5A50', '5': '6A0A05556461501001', '6': '695A1A0901105061645505', '7': '0A6A10', '8': '100104156555696A1A0906155564615010', '9': '015061695A1A09061565', '-': '0555', '·': '2535', '+': '0565 3238'}

def fittings(cl, location):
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
    for k in keys:mesh.materials.append(materials[k])
    mesh.polygons.foreach_set('material_index',ids)
    mesh.update()
    assert not mesh.validate() and len(mesh.polygons)==len(ids)
    return obj(cl, 'Typewriter / caps, paper bail and ribbon', mesh, location)
