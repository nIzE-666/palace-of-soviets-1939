# -*- coding:utf-8 -*-
"""Shared architectural elements. Facade style components look to local -Y."""
from furnish import *

def cuts(lo,hi,voids):
    prev=lo
    for mid,w in sorted(voids):
        start,end=mid-w/2,mid+w/2
        if end<=lo or start>=hi:continue
        if start>prev+.001:yield prev,min(hi,start)
        prev=max(prev,end)
    if hi>prev+.001:yield prev,hi

def paved(w,d,field='ivfloor',rim='teal',line='gold',outline=1,scale=1,position=(0,0)):
    """Separate slabs on a setback base. Thin inlays are independent, and can be hidden."""
    g=Geo();ox,oy=position
    nx=max(2,round(w/(2.34*scale)));ny=max(2,round(d/(2.34*scale)))
    g.slab(ox,oy,-.379,-.026,w,d,'river')
    for i in range(nx):
        for j in range(ny):
            x=ox+.5*(w/nx-w)+i*w/nx;y=oy+.5*(d/ny-d)+j*d/ny
            g.slab(x,y,-.039,0,w/nx-.008,d/ny-.008,field)
    if outline:
        for h,(off,t,m) in enumerate([(.71,.256,rim),(1.087,.092,line),(1.331,.081,rim)]):
            off*=scale;t*=scale
            if min(w,d)<2*off+.45:continue
            for sign in (-1,1):
                g.slab(ox,oy+sign*(d*.5-off),-.016,.0035+h*.0006,w-2*off+t,t,m)
                g.slab(ox+sign*(w*.5-off),oy,-.021,.0049+h*.0006,t,d-2*off+t,m)
    return g
def frame(g,x,y,z,w,d,t,h,m):
    if min(w,d)<=2*t+.001:raise ValueError((w,d,t,h,m))
    for s in (-1,1):
        g.box(x,y+s*(d-t)/2,z,w,t,h,m)
        g.box(x+s*(w-t)/2,y,z,t,d-2*t,h,m)
def rosette(g,x,y,z,r,petals=12,col='gold',c2='pale',th=.025):
    g.cyl(x,y,z-th,z,r+.019,c2,48)
    g.ring(x,y,z-2*th,z-.886*th,.937*r,.042*r,col,48)
    for j in range(petals):
        a=j*TAU/petals;h=.94*pi/petals
        def pt(rad,bias=0):
            i,k=polar(a+bias,r*rad);return (x+i,y+k)
        g.prism([pt(.038),pt(.56,-h),pt(.865),pt(.56,h)],z-2.31*th,z-.87*th,'pale' if j%2 else col)
    g.ball((x,y,z-2*th),(.16*r,.16*r,.067*r),col,10,5)

def gate(g,x,y,w,h,base=0,trim='brass',cap='pearl',depth=.18,fancy=1):
    """Open portal: measured clear width w; y = front face of wall."""
    for j,(off,b,t,m) in enumerate([(0.,.032,.265,'bronze'),(.057,.04,.208,trim),(.136,.115,.165,cap),(.283,.026,.104,trim)]):
        if fancy==0 and j>1:continue
        k=min(1.,w*.467);b*=k;off*=k
        for s in (-1,1):
            g.slab(x+s*(w*.5+off+b*.5),y-.4*t,base,base+h+off+b,b,t,m,b=b*.14)
        g.box(x,y-.4*t,base+h+off+.5*b,w+off*2,b+.047,b,m)
    if fancy and h>3.06:
        g.box(x,y-.054,base+h+.352,w+.88,.479,.133,cap,b=.039,edge=.021)
        g.box(x,y-.069,base+h+.423,w+.967,.499,.057,trim,b=.043)
        for s in (-1,1):
            g.slab(x+s*(w*.5+.212),y-.127,base,base+.776,.338,.355,cap,b=.042)
            g.slab(x+s*(w*.5+.212),y-.132,base+.764,base+.812,.365,.384,trim,b=.045)
def wall(w,h,gaps=(),mat='wall',base='teal',t=.36,profile=1,trim='brass',head='pearl',wainscot=.89):
    """Wall centred on the axis; opening tuples are (x,clear width,clear height)."""
    g=Geo()
    for x0,x1 in cuts(-w/2,w/2,[(x,d)for x,d,height,*_ in gaps]):
        wd=x1-x0;x=(x0+x1)*.5
        g.slab(x,0,0,h,wd,t,mat)
        if profile>0:
            for top,d,m in [(0,.117,base),(wainscot-.077,.062,trim),(wainscot+.022,.071,head)]:
                g.slab(x,-.5*t-.037,top,top+(wainscot if top==0 else .066),wd,d,m)
            if profile>1:
                k=max(1,round(wd/1.86))
                for i in range(k):g.slab(x0+wd*(i+.5)/k,-.5*t-.036,wainscot+.137,h-.421,wd/k-.011,.081,mat)
    for x,d,ht,*flag in gaps:
        g.slab(x,0,-.113,.002,d+.012,t+.068,'ivfloor')
        if ht<h-.001:g.slab(x,0,ht,h,d,t,mat)
        if profile and (not flag or flag[0]):
            gate(g,x,-t/2,d,ht,trim=trim,cap=head,fancy=profile>1)
    if profile and h>1.466:
        g.box(0,-.5*t-.071,h-.273,w,.262,.244,head)
        g.box(0,-.5*t-.053,h-.42,w,.216,.073,trim)
        g.box(0,-.5*t-.113,h-.087,w,.34,.158,head)
    return g
def windows(w,h,n,mat='rose',t=.48,glass='day',frame_m='bronze',pedestal=1.18,top=1.12):
    g=Geo();dw=w/n;clear=dw*.72;hf=h-top
    g.slab(0,0,0,pedestal,w,t,mat)
    g.slab(0,0,hf,h,w,t,mat)
    for j in range(n):
        x=(j-(n-1)*.5)*dw
        g.slab(x,.5*t,pedestal-.025,hf+.025,clear+.042,.075,glass)
        for s in (-1,1):
            g.slab(x+s*(dw+clear)/4,0,pedestal,hf,(dw-clear)*.51,t,mat)
            g.slab(x+s*clear/2,-.07,pedestal,hf,.181,t+.263,frame_m,b=.029)
            g.slab(x+s*(clear/2+.18),-.14,pedestal*.93,hf+.201,.129,t+.193,'pearl',b=.024)
        g.box(x,-.114,pedestal,clear+.82,t+.688,.186,mat,b=.061,edge=.024)
        g.box(x,-.137,pedestal-.12,clear+.66,t+.455,.075,'brass')
        nx=max(2,round(clear/1.19));nz=max(2,round((hf-pedestal)/2.01))
        for i in range(1,nx):
            k=x+clear*(i/nx-.5)
            g.slab(k,.136,pedestal,hf,.051,.134,frame_m)
            if i%2==0:g.slab(k,.041,pedestal,hf,.079,.128,'brass')
        for i in range(1,nz):
            g.box(x,.14,mix(pedestal,hf,i/nz),clear,.119,.054 if i%3 else .115,frame_m)
        g.box(x,-.231,hf+.069,clear+.536,.538,.185,'gold')
    return g
def drum(h,r=.49,body='rose',base='teal',gold='brass',grooves=14):
    g=Geo()
    g.lathe(0,0,[(0,1.37*r),(.069,1.37*r),(.114,1.25*r),(.32,1.22*r),(.37,1.16*r),(.473,1.12*r)],base,32)
    g.ring(0,0,.382,.503,1.19*r,.141*r,gold,32)
    g.cyl(0,0,.462,h-.402,r,body,36,r*.89)
    if grooves:
        for j in range(grooves):
            a=TAU*j/grooves
            g.rod(radial(a,r,.459),radial(a,.893*r,h-.366),r*.059,body,7)
    for i in range(4):
        g.cyl(0,0,h-.505+i*.126,h-.373+i*.126,r*(.979+i*.137),body if i!=1 else gold,28)
    g.slab(0,0,h-.065,h,r*2.766,r*2.766,'pearl',b=.119)
    return g
def strip(g,x,y,h,w,d,key='op',trim='bronze'):
    g.box(x,y,h-.098,w,d,.153,'plinth',b=.081)
    g.box(x,y,h-.178,w-.137,d-.137,.096,trim,b=.071)
    g.box(x,y,h-.241,w-.254,d-.254,.098,key,b=.078)
def rail(g,p0,p1,h=.997,pitch=.946,style='bronze',top='brass',r=.028):
    x0,y0,z0=p0;x1,y1,z1=p1
    n=max(1,round(math.hypot(x1-x0,y1-y0)/pitch))
    for i in range(n+1):
        x,y,z=[mix(a,b,i/n)for a,b in zip(p0,p1)]
        g.cyl(x,y,z,z+h,r*1.54,style,8)
        g.cyl(x,y,z+.013,z+.094,r*2.224,top,10)
    for z,t,m in [(.133,.84,style),(.573,.72,style),(1.,1.7,top)]:
        g.rod((x0,y0,z0+z*h),(x1,y1,z1+z*h),r*t,m,9)
def stair(n,w=2.2,start=0.,rise=.15,run=.293,mat='pearl',sideposts=(-1,1),belt=False):
    """Walking axis +Y. z_top = start + n*rise. Leading edge is y=0."""
    g=Geo()
    for i in range(n):
        z=start+(i+1)*rise
        g.slab(0,(i+.5)*run,z-.438,z,w,run+.005,mat)
        g.slab(0,i*run+.038,z-.028,z+.001,w-.086,.055,'brass'if not belt else 'edge')
        if belt:
            for j in range(10):g.box((j-4.5)*(w-.028)/10,(i+.5)*run,z+.002,.009,run-.092,.006,'shadow')
    for sign in sideposts:
        x=sign*(w*.5+.027)
        if belt:
            p=[(0.,start-.38),(n*run,start+n*rise-.38),(n*run,start+n*rise+.83),(0.,start+.83)]
            m=Geo();m.xz(p,-.094,.094,'chrome');g.extend(m,(x,0,0),pi/2)
            for q in (0.,n*run):
                fz=start+(n*rise if q else 0)
                g.cyl(x,q,fz-.122,fz+.842,.109,'bronze',12)
            g.rod((x,0,start+.815),(x,n*run,start+n*rise+.815),.064,'woodline',10)
            g.rod((x,0,start+.416),(x,n*run,start+n*rise+.416),.023,'gold',8)
        else:
            rail(g,(x,.036,start+rise),(x,n*run-.03,start+n*rise),pitch=1.08)
    return g
def ceiling_grid(F,w,d,h,nx,ny,light='op',lum=130,col=NEUTRAL,lined=True,name='Плафоны'):
    g=Geo();g.slab(0,0,h,h+.301,w,d,'wall')
    for i in range(nx):
        x=w*((i+.5)/nx-.5)
        for j in range(ny):
            y=d*((j+.5)/ny-.5)
            strip(g,x,y,h,w/nx*.754,d/ny*.71,light)
            if lum>0 and (not lined or (i+j)%2==0):
                F.area((x,y,h-.344),(x,y,.05),lum,w/nx*.714,d/ny*.69,col,name)
    F.send(g,name,'Световые поля')
def boxroom(F,w,d,h,front=(),rear=(),left=(),right=(),walls='wall',base='teal',floor='ivfloor',rim='teal',trim='brass',
            profile=1,ceil=True,omit=(),t=.32,glass=()):
    """Set inner clear dimensions; gaps use actual coordinates in room, not in wall axes."""
    g=paved(w+.031,d+.031,floor,rim,trim,1,min(1.,min(w,d)/7.))
    for j,(mapping,width,angle,p)in enumerate([
        (front,w+2*t,pi,(0,-d/2-t/2,0)),(rear,w+2*t,0,(0,d/2+t/2,0)),
        (left,d,pi/2,(-w/2-t/2,0,0)),(right,d,-pi/2,(w/2+t/2,0,0))]):
        if j in omit:continue
        args=[(x*(-1 if j in (0,3)else 1),wd,ht,*q)for x,wd,ht,*q in mapping]
        panel=windows(width,h,max(2,round(width/4.81)),walls,t=t,pedestal=.877) if j in glass else wall(width,h,args,walls,base,t,profile,trim)
        g.extend(panel,p,angle)
    if ceil:g.slab(0,0,h,h+.327,w+.29,d+.29,'wall')
    F.send(g,'Стены и настил','Отделка')

