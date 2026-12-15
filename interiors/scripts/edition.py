# -*- coding:utf-8 -*-
"""Full still edition, Python 3.10+ outside Blender. Resumes complete JPEGs.
No compositing outside Blender. Durations depend strongly on the host.
"""
from pathlib import Path
from collections import deque
from datetime import datetime,timezone
import sys,subprocess,time,argparse,os,hashlib,struct
ROOT=Path(__file__).resolve().parent
# Numbered scenes are static camera cues in the interior.
# All interior geometric groups remain. Only remote artificial lights can be omitted.
RUNS=[
 ('dome',2048,24,[1,99,100,2,3,8,10]),
 ('foyers',2048,24,[12,16,23,28,30,37,39]),
 ('state',2048,24,[45,47,50,53,65,69]),
 ('offices',2048,24,[78,84,97]),
]
HERO={i for _,_,_,ids in RUNS for i in ids}
for key,a,b in [('public',1,19),('levels',20,36),('chambers',37,55),('service',56,74),('tower',75,89),('technical',90,100)]:
    RUNS.append((key,1440,16,[i for i in range(a,b+1) if i not in HERO]))
RUNS += [('arena',2048,24,[99]),('terrace',2560,24,['T1','T2'])]
def suffix(key,i):
    return (i if isinstance(i,str) else '%02d'%i)+('-Arena'if key=='arena'else'')+'.jpg'
def dimensions(p):
    # SOI/EOI and frame header only. For delivery use a full decode as well.
    with p.open('rb')as f:
        b=f.read()
    if not (b.startswith(b'\xff\xd8') and b.endswith(b'\xff\xd9')):return (0,0)
    i=2
    while i<len(b)-8:
        if b[i]!=255:return (0,0)
        mark=b[i+1];n=int.from_bytes(b[i+2:i+4],'big')
        if mark in [192,193,194,195]:return (int.from_bytes(b[i+7:i+9],'big'),int.from_bytes(b[i+5:i+7],'big'))
        if n<2 or mark==218:break
        i+=n+2
    return (0,0)
def log(*a):print(datetime.now(timezone.utc).isoformat(timespec='seconds'),*a,flush=True)
def produce(opt):
    out=opt.output.resolve();out.mkdir(exist_ok=True,parents=True)
    src=opt.model.resolve();assert src.is_file()
    allowed={k for k,w,n,ids in RUNS}
    ask=allowed if opt.parts=='all'else set(opt.parts.split(','))
    if not ask.issubset(allowed):raise ValueError('Available parts: '+', '.join(sorted(allowed)))
    for k,w,n,ids in RUNS:
        if k not in ask:continue
        listing=[]
        for i in ids:
            dest=out/suffix(k,i)
            if not dest.exists():listing.append(i);continue
            if dimensions(dest)!=(w,w*5//8):raise RuntimeError('Incomplete file; move aside and retry: '+dest.name)
        if not listing:log('HAVE',k);continue
        log('BEGIN',k,len(listing),w,n)
        script='horizon.py' if k=='terrace' else 'proofs.py'
        cmd=[opt.blender,'-b',str(src),'--disable-autoexec','-t',str(opt.threads),'--python-exit-code','1','-P',str(ROOT/script),'--','--output',str(out),'--width',str(w),'--samples',str(n),'--skip']
        if k!='terrace':
            cmd+=['--views',','.join(map(str,listing)),'--quality','97']
            if k=='arena':cmd.append('--open')
            cmd.append('--local-lights')
        start=time.monotonic()
        with subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding='utf-8',errors='replace')as proc:
            tail=deque(maxlen=20)
            for x in proc.stdout:
                line=x.strip();tail.append(line)
                if 'LIGHTS 'in line or 'VIEW_' in line or 'Error:'in line or 'Traceback'in line or '| Sample 'in line:log(line)
            code=proc.wait()
        if code:
            log(*tail);raise RuntimeError(str(code)+' while rendering '+k)
        for i in ids:
            dest=out/suffix(k,i)
            if dimensions(dest)!=(w,w*5//8):raise RuntimeError('Check '+dest.name)
        log('END',k,round(time.monotonic()-start,2))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--model',required=True,type=Path)
    p.add_argument('--blender',default='blender')
    p.add_argument('--threads',type=int,default=0)
    p.add_argument('--output',required=True,type=Path)
    p.add_argument('--parts',default='all')
    produce(p.parse_args())

