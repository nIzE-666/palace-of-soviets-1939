#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebuild or inspect the Palace interior edition. Python 3.10+, standard library only.
No network, downloads, add-ons, asset paths or auto-run scripts are required.
"""
from pathlib import Path
import argparse,json,subprocess,shutil,sys,hashlib,os,time
HERE=Path(__file__).resolve().parent
SOURCE=HERE/'assets'/'Palace-Exterior-v1.3.blend'
EXPECTED='dc88bb57f2f900c2bbe6e7bc6e31e1692aac50051911b78281f96a90469354dd'
def sha256(p):
    h=hashlib.sha256()
    with p.open('rb')as s:
        for part in iter(lambda:s.read(1<<20),b''):h.update(part)
    return h.hexdigest()
def check(out,exact,supplement=False,sight=False):
    read=lambda q:json.loads(q.read_text(encoding='utf-8'))
    base=HERE/'reference'
    a=read(base/'geometry.json');b=read(out/'geometry.json')
    errors=[k for k in sorted(set(a)|set(b)) if a.get(k)!=b.get(k)]
    if errors:print('Reference / current: different fields',errors)
    for k in ['seats','routes']+(['connections','journeys'] if supplement else []):
        a=read(base/(k+'.json'));b=read(out/(k+'.json'))
        if k!='seats':
            fields=['tested','flagged','step_m','half_width_m','routes']
            if a['summary']['stations']!=b['summary']['stations']:errors.append('Number of route stations')
        else:fields=['counts','tests','faults','near_lens']
        errors.extend(k+':'+f for f in fields if a[f]!=b[f])
    if supplement:
        if read(base/'tours.json')!=read(out/'tours.json'):errors.append('Different itinerary graph')
        for f in sorted((HERE/'drawings').iterdir()):
            if f.suffix in ('.svg','.json') and sha256(f)!=sha256(out/'drawings'/f.name):errors.append('Different drawing: '+f.name)
    if sight and read(base/'sight.json')!=read(out/'sight.json'):
        errors.append('Camera ray samples')
    if exact:
        a,b=read(base/'model.json'),read(out/'model.json')
        errors.extend('model:'+k for k in sorted((set(a)|set(b))-{'stage'}) if k!='stage'and a.get(k)!=b.get(k))
    (out/'comparison.json').write_text(json.dumps(dict(match=not errors,differences=errors),ensure_ascii=False,indent=2),encoding='utf-8')
    if errors:
        print('Differences:',errors)
        print('Compare the JSON files. Different Blender releases may tessellate or round values differently.')
        return 3
    print('MATCH: scene geometry, placement, material graphs, original scene fingerprints, embedded notes, routes and seat tests.')
    return 0
def run(args):
    b=args.blender
    if not b:b=shutil.which('blender')
    if not b:raise FileNotFoundError('Pass --blender with the path to blender.exe or blender')
    t=max(0,args.threads)
    d=args.output.resolve()
    if d.exists() and any(d.iterdir()):raise FileExistsError('Choose a new, empty output directory: '+str(d))
    d.mkdir(parents=True,exist_ok=True)
    model=d/'Palace-1939-Interiors.blend' if not args.inspect else args.inspect.resolve()
    def blender(file,name,*more):
        cmd=[str(b),'-b',str(file),'--disable-autoexec','-t',str(t),'--python-exit-code','1','-P',str(HERE/'scripts'/(name+'.py')),'--']+list(map(str,more))
        print(name+':',file.name,flush=True)
        subprocess.run(cmd,check=True,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PAL_REF':str(d),'PYTHONUTF8':'1'})
    if not args.inspect:
        if sha256(SOURCE)!=EXPECTED:raise ValueError('Reference file is not the 1939 v1.3 build.')
        blender(SOURCE,'build','--output',model,'--manifest',d/'model.json','--stage','1939-interiors')
        assert model.is_file()
    if args.build_only:return 0
    blender(model,'inquest','--output',d/'geometry.json')
    blender(model,'details','--output',d/'seats.json','--strict')
    blender(model,'routes','--output',d/'routes.json','--step','.05','--strict')
    if args.lines_of_sight:
        blender(model,'gaze','--output',d/'sight.json','--step','.026')
    if args.supplement:
        blender(model,'connections','--output',d/'connections.json','--step','.05','--strict')
        subprocess.run([sys.executable,str(HERE/'scripts'/'walks.py'),'--reference',str(d),'--output',str(d/'tours.json')],check=True)
        blender(model,'journeys','--output',d/'journeys.json','--step','.05','--strict')
        blender(model,'sections','--output',d/'sections.npz')
        blender(model,'linework','--cuts',d/'sections.npz','--out',d/'drawings')
    return check(d,not args.inspect,args.supplement,args.lines_of_sight)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--blender',help='Blender 4.3.2 executable')
    p.add_argument('--output',type=Path,default=Path('rebuilt'))
    p.add_argument('--threads',type=int,default=0,help='0 = Blender default')
    p.add_argument('--inspect',type=Path,help='Inspect an existing copy instead of rebuilding')
    p.add_argument('--lines-of-sight',action='store_true',help='Also sample a grid of primary rays through each camera')
    p.add_argument('--supplement',action='store_true',help='Verify the remaining paths and make 14 layered SVG sections')
    p.add_argument('--build-only',action='store_true',help='Make the model, skip QA')
    opt=p.parse_args()
    if opt.build_only and (opt.inspect or opt.lines_of_sight or opt.supplement):
        p.error('Choose --build-only OR verification flags, not both.')
    sys.exit(run(opt))

