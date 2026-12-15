# -*- coding:utf-8 -*-
"""Run with a clean v1.3 file, never save over that file."""
import os,sys,argparse
from pathlib import Path
SRC=Path(__file__).resolve().parent
sys.path.insert(0,str(SRC))
import bpy
from room import *
import surface
def options():
    p=argparse.ArgumentParser()
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--manifest',type=Path,required=True)
    p.add_argument('--stage',default='edition')
    p.add_argument('--only',default='')
    a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
    inp=Path(bpy.data.filepath)
    if inp.resolve()==a.output.resolve():raise ValueError('Refusing to overwrite the reference model')
    assert digest(inp)==EXTERIOR,'Reference v1.3 not recognised'
    assert ORIGINAL is not None,'No original scene'
    return a
def main():
    a=options(); s=prepare_scene();surface.palette()
    MODULES=[('A','forum'),('B','parade'),('C','approach'),('D','small'),('E','chambers'),('F','receptions'),('G','support'),('H','backstage'),('J','tower'),('K','extras')]
    for k,path in MODULES:
        if a.only and k not in a.only:continue
        mod=__import__(path);mod.build();report('STAGE',path,len(meta))
    mark(s);publish(a.manifest,a.stage)
    bpy.context.preferences.filepaths.save_version=0
    a.output.parent.mkdir(parents=True,exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(a.output.resolve()),compress=True)
    report('SAVED',a.output.name,a.output.stat().st_size)
if __name__=='__main__':main()

