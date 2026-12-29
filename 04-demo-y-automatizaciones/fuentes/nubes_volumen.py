"""Nubes propias de VISTO: volumen 3D de ruido iluminado desde arriba a la derecha. Sin fotos ni IA generativa.
Uso: python3 nubes_volumen.py  -> nube1..4.webp (transparentes)"""
import numpy as np
from scipy.ndimage import zoom, gaussian_filter
from PIL import Image
def fbm(shape,base,rng,octs=6,gain=.53):
    out=np.zeros(shape,np.float32); a=1; tot=0; f=base
    for _ in range(octs):
        lat=[max(2,int(np.ceil(s/shape[0]*f))+2) for s in shape]
        l=rng.random(lat).astype(np.float32)
        z=zoom(l,[(s+1)/n for s,n in zip(shape,lat)],order=1 if f>40 else 3,mode='nearest',grid_mode=False)
        z=z[:shape[0],:shape[1],:shape[2]]
        if z.shape!=shape: z=np.pad(z,[(0,s-t) for s,t in zip(shape,z.shape)],mode='edge')
        # crestas redondeadas: aspecto de coliflor
        out+=a*(1-np.abs(2*z-1)*1.15); tot+=a; a*=gain; f*=2
    return out/tot
def nube(seed,W,H,D,puffs,flat=.70,wisp=.0):
    rng=np.random.default_rng(seed); sh=(H,W,D)
    y,x,z=np.meshgrid(np.arange(H,dtype=np.float32),np.arange(W,dtype=np.float32),np.arange(D,dtype=np.float32),indexing='ij')
    fld=np.full(sh,-9,np.float32)
    for _ in range(puffs):
        t=np.clip(rng.normal(0,.45),-1,1); env=1-abs(t)**1.5
        r=H*(.075+.135*env)*rng.uniform(.75,1.15)
        cx=W/2+t*W*.36; cy=H*flat-r*.45-env*H*.27*rng.random()**.8; cz=D/2+rng.normal(0,.13)*D
        d=1-np.sqrt(((x-cx)/1.25)**2+(y-cy)**2+((z-cz))**2)/r
        fld=np.maximum(fld,d)+np.exp(-6*np.abs(fld-d))*.05
    n=fbm(sh,3.2,rng)
    dens=fld*1.15+(n-.50)*(1.65+wisp)-.02
    dens-=np.clip((y-H*flat)/(H*.10),0,3)*.55            # base plana
    e=np.minimum.reduce([x,W-1-x,y,H-1-y])/(H*.06); dens-=np.clip(1-e,0,1)*2
    dens=np.clip(dens*3.2,0,1)
    k=26./H
    tau=np.zeros(sh,np.float32)                           # luz: arriba, algo a la derecha y al frente
    acc=np.zeros((W,D),np.float32)
    for j in range(H):
        acc=np.roll(acc,-1 if j%2 else 0,0); acc=np.roll(acc,1 if j%3==0 else 0,1)
        tau[j]=acc; acc=acc+dens[j]
    ao=np.clip(1.45-gaussian_filter(dens,(H*.022,H*.022,H*.022))*.95,0.35,1.12)
    L=(.50*np.exp(-tau*k*.42)+.50*np.exp(-tau*k*.07))*ao*1.12
    amb=.55+.45*(1-y/H)
    a=1-np.exp(-dens*k*2.0); T=np.ones((H,W),np.float32); C=np.zeros((H,W,3),np.float32)
    sun=np.array([1.0,.985,.955]);sha=np.array([.60,.71,.85])
    for i in range(D):
        l=(L[...,i]*(.78+.22*amb[...,i]))[...,None]; col=sha*(1-l)+sun*l*1.10+ .06
        w=(T*a[...,i])[...,None]; C+=w*col; T*=1-a[...,i]
    A=1-T; rgb=np.clip(C/np.maximum(A[...,None],1e-3),0,1)
    im=Image.fromarray((np.dstack([rgb,A])*255).astype(np.uint8),'RGBA')
    return im
if __name__=='__main__':
    import sys
    for nm,(s,W,H,D,p,fl,ws) in {'nube1':(4,880,420,200,44,.82,0),'nube2':(11,680,350,180,26,.82,.1),'nube3':(29,780,270,140,30,.80,.25),'nube4':(42,500,270,140,17,.82,.15)}.items():
        if len(sys.argv)>1 and nm not in sys.argv[1:]: continue
        im=nube(s,W,H,D,p,fl,ws); im=im.crop(im.getbbox()); im.save(nm+'.webp',quality=78,alpha_quality=85,method=6); print(nm,im.size)
