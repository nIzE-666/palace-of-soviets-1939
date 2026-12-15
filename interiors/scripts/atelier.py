# -*- coding: utf-8 -*-
"""Small modelling toolkit, native Blender + Python. Units are metres.
Default facade faces -Y. Spin positive about Z to point a bay outward.
Solids are individually closed unless a sheet is explicitly chosen."""
import bpy, math, random, time, os
from math import pi, sin, cos, sqrt, radians, atan2, acos, exp, floor, ceil, tan, log
from mathutils import Vector, Matrix, Euler
from pathlib import Path
TAU=2*pi
ROOT=Path(__file__).resolve().parent.parent
START=time.monotonic()
DRAFT=os.environ.get('DS_BLOCKOUT','')=='1'
LIGHT=os.environ.get('DS_LIGHT','')=='1'
materials={}
collections={}
meshes={}

def report(*s):
    print('ATELIER %7.2fs'% (time.monotonic()-START),*s,flush=True)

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

