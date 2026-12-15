# -*- coding:utf-8 -*-
"""Resample the ten curated walks in the actual Blender scene."""
from pathlib import Path
import sys,os,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import routes,walks
here=Path(__file__).resolve().parent
def series():
    graph=walks.Graph(walks.read_files(Path(os.getenv('PAL_REF',str(here.parent/'reference')))))
    for code,title,stops in walks.ITINS:yield code+' · '+title,graph.tour(stops)['polyline']
if __name__=='__main__':
    routes.plans=series
    routes.main()
