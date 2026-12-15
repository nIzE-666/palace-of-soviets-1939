#!/usr/bin/env python3
# -*- coding:utf-8 -*-
"""Metric graph of sampled centre lines. CPython 3.10+, no dependencies.
Stitches near-coincident segment ends (the circular walks are polygonal).
Never proposes a route on the unrepresented exterior or through a locked door.
This is a visual guide for this digital study. Not an egress calculation.
"""
from pathlib import Path
from math import sqrt,dist,floor,ceil
from collections import defaultdict,Counter
from itertools import combinations,product
from heapq import heappop,heappush
import argparse,json,sys
HERE=Path(__file__).resolve().parent
# Landmarks are anchors on the actual traces, not necessarily at a camera.
# Positive indices count from 0; -1 means the far end.
MARKS={
 'C0':('AK-00',0,'Нижний вход с главной оси'),
 'C9':('AK-09',0,'Главный портик'),
 'W9':('AM-09',0,'Портик со стороны реки'),
 'V9':('AV-09',0,'Портик со стороны Волхонки'),
 'B1':('AK-18',0,'Зал Конституции'),
 'B2':('AM-18',0,'Фойе со стороны реки'),
 'B3':('AV-18',0,'Фойе со стороны Волхонки'),
 'A0':('A-K0',-1,'Середина съёмного партера'),
 'A9':('A-K9',-1,'Перерыв в рядах на +9 м'),
 'A18':('A-K18',0,'Верхний кулуар'),
 'D0':('D-in-14',0,'Вход Малого зала'),
 'D1':('D-stalls-06',-1,'Верхняя кромка партера Малого зала'),
 'D2':('D-gallery-07',-1,'Выход на балкон Малого зала'),
 'E1':('E2--1',-1,'Задняя площадка первой палаты'),
 'E2':('E2-1',-1,'Задняя площадка второй палаты'),
 'E4':('E-spine',-1,'Президиум Малого зала, со стороны перехода'),
 'G1':('E-press--1',-1,'Пресса'),
 'G2':('G-media-04',-1,'Аппаратная'),
 'G3':('G-post-+1',-1,'Связь и обслуживание'),
 'MED':('G-clinic',-1,'Медпункт'),
 'LAB':('H-lab',-1,'Лабораторный стол'),
 'G4':('G-print',-1,'Газетный киоск'),
 'H1':('H-pit-0',-1,'Шахта под ареной, у кромки'),
 'H2':('H1/06',-1,'Среднее служебное кольцо'),
 'H3':('H2/12',-1,'Верхнее служебное кольцо'),
 'K2':('K-terrace',-1,'Внешний уступ'),
 'J1':('J-lift',-1,'Вход в центральный зал на условном ярусе'),
 'J2':('J-conference-0',-1,'Центральный зал заседаний'),
 'J3':('J-office-12',-1,'Книжная группа'),
 'F0':('F-stair-+1',0,'Особый вход со стороны Волхонки'),
 'F1':('F-banquet',0,'Банкетный зал со стороны реки'),
 'F2':('F-recept--1',-1,'Проход в зал приёмов со стороны реки'),
 'F3':('F-recept-+1',-1,'Проход в зал приёмов со стороны Волхонки'),
 'F4':('F-food-+1',-1,'Буфетная галерея'),
}
# Curated tours, rechecked directly in Blender after pathfinding.
ITINS=[
 ('01','От портика в верхний кулуар',['C9','G4','B1','A18']),
 ('02','Нижний вход и арена',['C0','A0','A9','A18']),
 ('03','Три фойе',['B2','B1','B3']),
 ('04','Между двумя залами',['B1','E4','G1','E1','D1']),
 ('05','Веерная лестница',['D0','D2']),
 ('06','Вторая палата',['D0','E2']),
 ('07','От гардероба в трюм',['C0','H1','H2','LAB','H3']),
 ('08','Над сводом',['A18','K2','J2','J3']),
 ('09','Медпункт, связь и перевод',['C0','MED','G3','G2']),
 ('10','Отдельный вход на приёмы',['F0','F3','F4','F1','F2']),
]
def read_files(root):
    entries=[]
    for fn in ('routes','connections'):
        d=json.loads((root/(fn+'.json')).read_text(encoding='utf8'))
        if d['flagged'] or d['step_m']>.05:raise ValueError('Select the verified 5 cm traces')
        entries.extend(d['routes'])
    assert len(entries)==len({r['name'] for r in entries})
    return {r['name']:list(map(tuple,r['polyline'])) for r in entries}
def point(a,b,t):return tuple(k+t*(m-k)for k,m in zip(a,b))
def minus(a,b):return a[0]-b[0],a[1]-b[1],a[2]-b[2]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def flag(x):return min(1.,max(0.,x))
def closest(a,b,c,d):
    v=minus(b,a);w=minus(d,c);u=minus(a,c)
    A=dot(v,v);B=dot(v,w);C=dot(w,w);D=dot(v,u);E=dot(w,u)
    delta=A*C-B*B
    cand=[(0.,flag(E/C)),(1.,flag((B+E)/C)),(flag(-D/A),0.),(flag((B-D)/A),1.)]
    if delta>1.e-11*A*C:
        x=(B*E-C*D)/delta;y=(A*E-B*D)/delta
        if 0<=x<=1 and 0<=y<=1:cand.append((x,y))
    return min((dist(point(a,b,t),point(c,d,u)),t,u)for t,u in cand)
def spans(a,b,pad=.04,g=5):
    n=max(1,ceil(dist(a,b)/g))
    for j in range(n):
        p=point(a,b,j/n);q=point(a,b,(j+1)/n)
        yield from product(*(range(floor((min(x,y)-pad)/g),floor((max(x,y)+pad)/g)+1)for x,y in zip(p,q)))
def ident(v):return tuple(round(x,6)for x in v)
class Graph:
    def __init__(self,routes,eps=.024):
        self.nodes=defaultdict(dict)
        self.routes=routes;self.marks={key:routes[n][j] for key,(n,j,title)in MARKS.items()}
        pieces=[];bins=defaultdict(set);spans_at=[]
        for key,pts in routes.items():
            for a,b in zip(pts,pts[1:]):
                if dist(a,b)<1e-8:continue
                for grid in spans(a,b):bins[grid].add(len(pieces))
                pieces.append((a,b,key));spans_at.append({0.,1.})
        links=[];skip=set()
        for bucket in bins.values():
            for i,j in combinations(sorted(bucket),2):
                if (i,j)in skip:continue
                a,b,k=pieces[i];c,d,l=pieces[j]
                if k==l:continue
                skip.add((i,j))
                length,t,u=closest(a,b,c,d)
                if length>eps:continue
                spans_at[i].add(t);spans_at[j].add(u)
                links.append((point(a,b,t),point(c,d,u)))
        for (a,b,k),s in zip(pieces,spans_at):
            order=sorted(s)
            for t,u in zip(order,order[1:]):self.add(point(a,b,t),point(a,b,u),k)
        for a,b in links:self.add(a,b,'~')
        remaining=set(self.nodes);self.clusters=[]
        while remaining:
            u=min(remaining);pending=[u];remaining.remove(u);seen=set()
            while pending:
                p=pending.pop();seen.add(p)
                for q in self.nodes[p]:
                    if q in remaining:remaining.remove(q);pending.append(q)
            self.clusters.append(seen)
        self.index={v:j for j,c in enumerate(self.clusters)for v in c}
    def add(self,a,b,key):
        a=ident(a);b=ident(b)
        if a!=b:
            for p,q in ((a,b),(b,a)):
                if self.nodes[p].get(q,'~')=='~':self.nodes[p][q]=key
    def paths(self):
        return [sorted(k for k,v in self.routes.items()if v[0]in c)for c in self.clusters]
    def tour(self,stops):
        poly=[];names=[];joined=0
        for i,j in zip(stops,stops[1:]):
            a,b=self.marks[i],self.marks[j]
            if self.index[a]!=self.index[b]:raise ValueError('Фойе приёмов имеет отдельный вход F0. Площадь не входит в расчёт.')
            heap=[(0.,a)];cost={a:0.};prev={}
            while heap:
                w,u=heappop(heap)
                if w>cost[u]:continue
                if u==b:break
                for v,k in self.nodes[u].items():
                    z=w+dist(u,v)
                    if z>=cost.get(v,float('inf')):continue
                    cost[v]=z;prev[v]=(u,k)
                    heappush(heap,(z,v))
            parts=[];n=b
            while n!=a:
                prev_n,k=prev[n]
                parts.append((n,k));n=prev_n
            if not poly:poly.append(a)
            for n,k in reversed(parts):
                if k=='~':joined=max(joined,dist(n,poly[-1]))
                elif not names or names[-1]!=k:names.append(k)
                poly.append(n)
        return dict(stops=stops,metres=round(sum(map(dist,poly,poly[1:])),3),max_join_m=round(joined,6),via=names,polyline=poly)
    def dossier(self):
        return dict(anchors={k:dict(point=self.marks[k],title=b[2])for k,b in MARKS.items()},network=self.paths(),
            tours=[dict(code=i,title=t,**self.tour(path)) for i,t,path in ITINS])
def main():
    p=argparse.ArgumentParser()
    p.add_argument('stops',nargs='*',help='B1 E4 D1, etc., or empty to catalogue the preset walks')
    p.add_argument('--reference',type=Path,default=HERE.parent/'reference')
    p.add_argument('--output',type=Path,help='Optional new JSON file')
    p.add_argument('--list',action='store_true')
    o=p.parse_args()
    if o.list:
        for k,(label,j,t)in MARKS.items():print(k,' ',t)
        return
    g=Graph(read_files(o.reference))
    print('Routes in each group:',list(map(len,g.paths())))
    if o.stops:
        if len(o.stops)<2 or any(k not in MARKS for k in o.stops):raise ValueError('Supply two or more points. Use --list.')
        doc=g.tour(o.stops)
        print(doc['metres'],'m /',*doc['via'])
    else:
        doc=g.dossier()
        for t in doc['tours']:print(t['code'],t['title'],':',t['metres'],'m /',round(1000*t['max_join_m'],1),'mm')
    if o.output:
        with o.output.open('x',encoding='utf8')as f:json.dump(doc,f,ensure_ascii=False,indent=1)
if __name__=='__main__':main()
