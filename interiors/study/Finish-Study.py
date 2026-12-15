# -*- coding: utf-8 -*-
"""Second pass for images generated with Light-Study.py --linear in Blender 4.3.2.
Open the factory scene in a new background process, not the historical model.
The scene in memory is replaced. Existing input and output files are never overwritten.
No third-party Python packages: uses only Blender's CPU denoiser, compositor and NumPy.
The EXR reader below accepts ONLY local scanline files from Light-Study.py.
"""
from pathlib import Path
import sys,os,math,time,argparse,tempfile,hashlib,bpy
"""Read selected FLOAT channels of a ZIP scanline Blender EXR in shader-linear order.
No generic parser; local benchmark files from Blender only. Requires Python + NumPy.
Reference format: https://openexr.com/en/latest/OpenEXRFileLayout.html
"""
from pathlib import Path
from struct import unpack,unpack_from
import numpy as np
import zlib
def txt(f):
    raw=bytearray()
    while len(raw)<2048:
        v=f.read(1);assert v
        if v==b'\0':return raw.decode()
        raw+=v
    raise ValueError('bad key')
def head(f):
    assert f.read(4)==b'\x76\x2f\x31\x01'
    flags=unpack('<I',f.read(4))[0]
    assert flags in (2,1026)
    dic={}
    while True:
        k=txt(f)
        if not k:break
        t=txt(f);n=unpack('<I',f.read(4))[0]
        assert n<500000
        dic[k]=f.read(n)
    x,y,x1,y1=unpack('<iiii',dic['dataWindow'])
    assert x==y==0 and dic['lineOrder']==b'\0'and dic['compression']==b'\x03',dic['compression']
    assert 0<x1<9999 and 0<y1<9999
    channels=dic['channels'];i=0;names=[]
    while channels[i]!=0:
        j=channels.index(b'\0',i)
        names.append(channels[i:j].decode())
        t,mode,a,b=unpack_from('<iB3xii',channels,j+1)
        assert (t,a,b)==(2,1,1)
        i=j+17
    d={'samples':int(dic['cycles.ViewLayer.samples']),'w':x1+1,'h':y1+1,'names':names}
    return d
def rgba(file,layer='Combined',fields='RGBA',spp=None):
    with Path(file).open('rb') as f:
        hd=head(f)
        if spp:assert hd['samples']==spp
        m=hd['names'];w,h=hd['w'],hd['h']
        idx=[m.index('ViewLayer.'+layer+'.'+x)for x in fields]
        p=np.empty((h,w,len(idx)),'f')
        offsets=unpack('<'+'Q'*((h+15)//16),f.read(8*((h+15)//16)))
        for row,off in enumerate(offsets):
            f.seek(off)
            y,size=unpack('<ii',f.read(8))
            assert y==row*16
            n=min(16,h-y);full=n*w*4*len(m)
            assert 0<size<=full
            raw=f.read(size)
            if size<full:
                serial=np.frombuffer(zlib.decompress(raw),np.uint8).copy()
                assert len(serial)==full
                serial[1:]-=128
                np.cumsum(serial,dtype=np.uint8,out=serial)
                out=np.empty_like(serial)
                out[0::2]=serial[:full//2]
                out[1::2]=serial[full//2:]
                vals=out.view('<f4')
            else:vals=np.frombuffer(raw,'<f4')
            p[y:y+n]=vals.reshape(n,len(m),w)[:,idx,:].transpose(0,2,1)
        assert np.isfinite(p).all()
        return p

series={'A':('A-Gallery',-2.778),'B':('B-Marble',-2.323),'C':('C-Office',-1.818)}
def fingerprint(f):
    sha=hashlib.sha256()
    with f.open('rb')as src:
        for part in iter(lambda:src.read(1024*1024),b''):sha.update(part)
    return sha.hexdigest()
def fresh(w,h):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    r=scene.render;r.engine='CYCLES';r.resolution_x=w;r.resolution_y=h;r.resolution_percentage=100
    r.use_persistent_data=False;r.film_transparent=False;r.use_stamp_filename=False
    r.use_motion_blur=False;r.use_compositing=False
    c=scene.cycles;c.device='CPU'
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='ACCURATE'
    if hasattr(c,'denoising_quality'):c.denoising_quality='HIGH'
    c.denoising_input_passes='RGB_ALBEDO_NORMAL'
    c.use_animated_seed=False;c.seed=1939
    scene.view_settings.view_transform='AgX'
    scene.view_settings.look='AgX - Medium High Contrast'
    return scene
def filter_pass(src,dst,d):
    if dst.exists():raise FileExistsError(str(dst))
    scene=fresh(d['w'],d['h'])
    scene.cycles.samples=d['samples']
    scene.view_layers[0].cycles.denoising_store_passes=True
    scene.view_layers[0].use_pass_vector=True
    scene.view_layers[0].use_pass_z=True
    im=scene.render.image_settings;im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';im.exr_codec='ZIP'
    print('OIDN',src.name,'32 float',d['w'],d['h'],d['samples'],'spp ceiling',flush=True)
    bpy.ops.cycles.denoise_animation(input_filepath=str(src),output_filepath=str(dst))
    with dst.open('rb')as raw:wrote=head(raw)
    assert (wrote['w'],wrote['h'],wrote['samples'])==(d['w'],d['h'],d['samples'])
    print('FILTERED',dst.name,dst.stat().st_size,fingerprint(dst),flush=True)
def plate(k,src,dest,d):
    if dest.exists():raise FileExistsError(str(dest))
    scene=fresh(d['w'],d['h']);scene.name='Световой этюд · '+k
    r=scene.render;r.use_compositing=True
    r.image_settings.file_format='JPEG';r.image_settings.quality=98;r.image_settings.color_mode='RGB'
    scene.view_settings.exposure=series[k][1]
    # This camera is not used for the photograph. The only input to the
    # compositor is the original, filtered linear radiance of the main pass.
    camera=bpy.data.cameras.new('Печать')
    c=bpy.data.objects.new('Печать',camera);scene.collection.objects.link(c);scene.camera=c
    scene.cycles.use_denoising=False;scene.cycles.samples=1
    pixels=rgba(src,spp=d['samples'])
    assert pixels.shape==(d['h'],d['w'],4)
    assert float(np.mean(np.ptp(pixels[:,:,:3],axis=(0,1))))>.1
    image=bpy.data.images.new('Свет · линейное изображение',width=d['w'],height=d['h'],alpha=True,float_buffer=True)
    image.alpha_mode='PREMUL'
    image.colorspace_settings.name='Linear Rec.709'
    image.pixels.foreach_set(pixels[::-1].flatten())
    image.update()
    del pixels
    # Very mild optical halation from the actual light sources.
    scene.use_nodes=True;nt=scene.node_tree;nt.nodes.clear()
    base=nt.nodes.new('CompositorNodeImage');base.image=image;glow=nt.nodes.new('CompositorNodeGlare')
    glow.glare_type='FOG_GLOW';glow.quality='HIGH';glow.size=8 if d['w']>=1800 else 7
    glow.threshold=2.43;glow.mix=-.842
    out=nt.nodes.new('CompositorNodeComposite')
    nt.links.new(base.outputs['Image'],glow.inputs['Image'])
    # Cool the shadow side without colouring the warm highlights.
    scale=nt.nodes.new('CompositorNodeMath');scale.operation='DIVIDE'
    scale.inputs[1].default_value=3.665
    nt.links.new(base.outputs['Image'],scale.inputs[0])
    tint=nt.nodes.new('CompositorNodeValToRGB')
    tint.color_ramp.interpolation='EASE'
    tint.color_ramp.elements[0].color=(.708,.944,1.202,1.)
    tint.color_ramp.elements[1].color=(1.,.966,.93,1.)
    tint.color_ramp.elements.new(.389).color=(.837,.945,1.091,1.)
    nt.links.new(scale.outputs[0],tint.inputs[0])
    grade=nt.nodes.new('CompositorNodeMixRGB');grade.blend_type='MULTIPLY'
    grade.inputs[0].default_value=1.
    nt.links.new(glow.outputs['Image'],grade.inputs[1])
    nt.links.new(tint.outputs[0],grade.inputs[2]);nt.links.new(grade.outputs[0],out.inputs['Image'])

    r.filepath=str(dest)
    bpy.ops.render.render(write_still=True,scene=scene.name)
    assert dest.is_file() and dest.stat().st_size>1500
    print('COMPLETE',k,dest.name,dest.stat().st_size,'main',d['samples'],'samples',flush=True)
def main():
    if not bpy.app.background or bpy.data.filepath:
        raise RuntimeError('Use a new, empty Blender background process. See Readme.txt.')
    p=argparse.ArgumentParser()
    p.add_argument('--source',required=True,type=Path)
    p.add_argument('--to',required=True,type=Path)
    p.add_argument('--only',default='A,B,C')
    p.add_argument('--phase',choices=('filter','print','both'),default='both')
    args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
    shots=args.only.upper().replace(' ','').split(',')
    if not set(shots)<=set(series)or len(set(shots))!=len(shots):p.error('Choose A, B and/or C, once each.')
    source=args.source.resolve(strict=True);out=args.to.resolve()
    if source==out:p.error('Set up a separate output folder.')
    out.mkdir(exist_ok=True,parents=True)
    for k in shots:
        name=series[k][0]
        file=source/(name+'.exr')
        if file.is_symlink() or not file.is_file():raise FileNotFoundError(name)
        with file.open('rb')as handle:d=head(handle)
        assert all('ViewLayer.'+tag in d['names']for tag in ('Combined.R','Denoising Normal.X','Denoising Albedo.R'))
        assert d['samples']>0 and 0<d['w']<=4096 and 0<d['h']<=2304
        src=fingerprint(file);print('INPUT',file.name,src,flush=True)
        if args.phase=='print':plate(k,file,out/(name+'.jpg'),d)
        elif args.phase=='filter':filter_pass(file,out/(name+'.exr'),d)
        else:
            with tempfile.TemporaryDirectory(prefix='Studio-')as folder:
                scratch=Path(folder)/(name+'.exr')
                filter_pass(file,scratch,d)
                plate(k,scratch,out/(name+'.jpg'),d)
        assert fingerprint(file)==src
if __name__=='__main__':main()

