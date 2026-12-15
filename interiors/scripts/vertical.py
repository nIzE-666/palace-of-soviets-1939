# -*- coding:utf-8 -*-
"""Illustrative stairs, sliding lift doors and their vestibules.
No lift computation, fire engineering or claim of exact stop locations."""
from joinery import *
from signs import plaque,inscription
def cab():
    g=Geo()
    for q in (-1,1):
        g.slab(q*1.443,0,0,3.469,.433,.731,'rose',b=.075)
        g.slab(q*1.277,-.331,.083,3.257,.127,.157,'bronze',b=.017)
        g.slab(q*.604,-.257,0,3.201,1.188,.101,'brass')
        for n in range(6):g.slab(q*(.123+n*.179),-.311,.177,2.982,.043,.031,'bronze')
        g.slab(q*1.414,-.373,1.018,1.636,.177,.077,'bronze',b=.024)
        for z in (1.167,1.437):g.ball((q*1.412,-.437,z),.054,'tube',9,5)
    g.slab(0,0,3.186,3.76,3.366,.767,'bronze')
    g.slab(0,-.417,3.338,3.626,1.595,.063,'dark')
    for x in range(7):g.ball(((x-3)*.183,-.451,3.481),.04,'lit'if x!=3 else 'bulb',8,5)
    return g
def paired(F,count=10,ris=.155,run=.316,extra=True,label='Ступени',light=True):
    """Local centre y=0. Up flight x=-1.38; back on x=+1.38. Exit in -Y at both ends."""
    g=Geo();Ht=20*count*ris;half=run*5
    for k in range(count):
        z=20*k*ris
        for t in (0,1):
            s=2*t-1
            F.use('Марш • %d.%d'%(round(ris*1e4),round(run*1e4)),
                lambda:stair(10,2.561,0.,ris,run,'cream'),label,(s*1.379,s*half,z+ris*10*t),pi*t)
            y=-s*(half+1.251);h=z+(t+1)*ris*10
            g.slab(0,y,h-.248,h,5.694,2.505,'coolfloor')
            if h<Ht-.05:rail(g,(-2.765,-s*(half+2.367),h),(2.765,-s*(half+2.367),h),1.031,.981)
            if k<count-1:
                g.box(0,y,h+2.756,2.052,.569,.099,'op')
                if light and t==0 and k%2==0:F.area((0,y,h+2.597),(0,0,h-1.16),131,2.3,.878,PEACH,'Свет лестницы')
        if k:
            g.box(-2.791,0,z+1.163,.116,1.942,.073,'lit')
            g.box(2.791,0,z+1.163,.116,1.942,.073,'lit')
    for s in (-1,1):
        g.slab(s*2.867,0,0,Ht+1.057,.184,2*half+5.326,'pearl')
        g.slab(0,s*(half+2.695),3.124 if s<0 else 0,Ht-.065 if s<0 else Ht+1.062,5.781,.267,'cream')
    if extra:
        for z in (0,Ht):F.use('Лифтовые двери',cab,'Лифты',(5.02,-3.819,z))
        g.slab(5.021,-1.596,3.755,Ht,4.064,5.114,'river')
        for z in (0,Ht):
            g.slab(5.021,.293,z,z+3.791,4.061,.647,'cream')
            for s in (-1,1):g.slab(5.021+s*1.871,-1.801,z,z+3.755,.351,4.547,'cream')
        g.slab(5.021,-1.616,Ht+3.724,Ht+4.053,4.047,5.131,'pearl')
    F.send(g,'Двухмаршевый подъём • %.2f м'%Ht,label)
    return Ht
def guarded_floor(g,xmin,xmax,ymin,ymax,x,y,z=0,run=.316,material='ivfloor',seat=2.953,rear=1.):
    hw=seat;hd=5*run+2.49
    assert xmin<x-hw and x+hw<xmax and ymin<y-hd and y+hd<ymax
    for u,v in [(xmin,x-hw),(x+hw,xmax)]:g.slab(.5*(u+v),.5*(ymin+ymax),z-.338,z,v-u,ymax-ymin,material)
    for u,v in [(ymin,y-hd),(y+hd,ymax)]:g.slab(x,.5*(u+v),z-.338,z,2*hw,v-u,material)
    rail(g,(-2.836+x,y+rear*hd,z),(2.836+x,y+rear*hd,z),1.024)

