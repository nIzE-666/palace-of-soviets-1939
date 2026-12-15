# -*- coding:utf-8 -*-
"""Modular brass capitals, drawn for this model. No external fonts."""
from room import *
# Each stroke connects positions on a 6 x 10 matrix. Lower left is 00. 'A' = 10.
alpha={
 'А':'003A60 1454','Б':'6A0A00005061645505','В':'000A5A69665505646150 0050',
 'Г':'000A6A','Д':'0102 022A5A52 026260','Е':'6A0A0060 0555','Ё':'6A0A0060 0555 1B2B 4B5B',
 'Ж':'0002340A 303A 6062356A','З':'091A5A696655156461501001',
 'И':'0A006A60','Й':'0A006A60 193857','К':'000A 6A0460','Л':'002A6A60',
 'М':'000A346A60','Н':'000A 606A 0565','О':'1001091A5A69615010',
 'П':'000A6A60','Р':'000A5A69665505','С':'685A1A0901105062','Т':'0A6A 3A30',
 'У':'0A356A2000','Ф':'303A 16071858676453041316','Х':'006A 0A60',
 'Ц':'0A0101515A 516160','Ч':'0A061555 606A','Ш':'0A00606A 303A',
 'Щ':'0A01515A 313A 516160','Ъ':'0A2A205061645525','Ы':'0A003044352505 606A',
 'Ь':'0A005061645505','Э':'081A5A6961501001 1565','Ю':'000A 0525 3021293A5A69615030',
 'Я':'0045 606A1A09061555','0':'1001091A5A69615010','1':'083A30 0050','2':'081A5A6967040060',
 '3':'091A5A696655156461501001','4':'0A0565 5A50','5':'6A0A05556461501001',
 '6':'695A1A0901105061645505','7':'0A6A10','8':'100104156555696A1A0906155564615010',
 '9':'015061695A1A09061565','-':'0555','·':'2535','+':'0565 3238'}
def inscription(g,s,p,h=.239,c='brass',stroke=.083,spacing=.895):
    x,y,z=p;s=s.upper()
    for k,ch in enumerate(s):
        if ch==' ':continue
        a=x+h*((k-(len(s)-1)*.5)*spacing-.3)
        for tr in alpha[ch].split(' '):
            assert len(tr)%2==0,tr
            points=[(a+.1*h*int(tr[t],16),z+.1*h*int(tr[t+1],16)) for t in range(0,len(tr),2)]
            for A,B in zip(points,points[1:]):
                x0,z0=A;x1,z1=B;dx=x1-x0;dz=z1-z0
                ll=math.hypot(dx,dz)
                if ll<h*.01:continue
                u=dx/ll*stroke*h*.5;v=dz/ll*stroke*h*.5
                g.xz([(x0-v-u*.43,z0+u-v*.43),(x0+v-u*.43,z0-u-v*.43),
                  (x1+v+u*.43,z1-u+v*.43),(x1-v+u*.43,z1+u+v*.43)],y-h*.057,y+h*.022,c)
def plaque(s,h=.177,mat='teal',ink='gold'):
    g=Geo();w=len(s)*h*.892+.379
    g.box(0,0,0,w,.061,h+.268,'brass',b=.024)
    g.box(0,-.033,0,w-.071,.023,h+.193,mat)
    inscription(g,s,(0,-.046,-h*.5),h,ink)
    for v in (-1,1):g.ball((v*(w*.5-.105),-.054,0),.0167,'gold',8,5)
    return g

