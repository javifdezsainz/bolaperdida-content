"""Fotogramas con efectos para el montaje (se guardan en /tmp/luz15): python3 efectos.py
retoque de la silueta (2), briznas de hierba (3), apagón de los móviles (6) y título."""
import math, os, random, shutil, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
H_=os.path.dirname(os.path.abspath(__file__))+'/hook/'; OUT='/tmp/luz15/'; W,H,FPS=1080,1920,30
def cover(n,q=1):
    im=Image.open(H_+n).convert('RGB'); s=max(W*q/im.width,H*q/im.height)
    im=im.resize((math.ceil(im.width*s),math.ceil(im.height*s)),Image.LANCZOS); return im
def zoom(im,z,fx,fy):
    w,h=W/z*im.width/W,0; w=im.width/z; h=w*H/W
    if h>im.height/z: h=im.height/z; w=h*W/H
    x=(im.width-w)*fx; y=(im.height-h)*fy
    return im.resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h)),(x,y,W/w)
def carpeta(n):
    d=OUT+n; shutil.rmtree(d,ignore_errors=True); os.makedirs(d); return d+'/%04d.png'
def silueta():
    """Borra el ala del sombrero: en la 3 lleva gorra plana."""
    im=Image.open(H_+'02-amenaza.png').convert('RGB')
    for box,src in (((469,551,475,559),-7),((484,551,491,559),8)):
        a,b,c,d=box; p=im.crop((a+src,b,c+src,d)); im.paste(p,(a,b))
    im.save(H_+'02-amenaza-montaje.png')
def hierba(n):
    f=carpeta('hierba'); im=cover('03-viento.png',2); r=random.Random(7); s=im.width/941
    bl=[]
    for t0,x,v,l,w,a,g,c in ((.12,262,250,74,13,.5,1.5,(150,196,60)),(.30,292,285,60,11,2.2,-1.8,(176,204,78)),(.52,244,240,68,12,1.2,1.3,(128,178,48)),(.95,276,265,64,12,2.8,-1.4,(160,200,66))):
        bl.append(dict(t=t0,x=x,y=286,v=v,l=l,w=w,a=a,s=g,d=9,f=2.4,c=c))
    for i in range(n):
        t=i/FPS; fr=im.copy(); d=ImageDraw.Draw(fr)
        for b in bl:
            q=t-b['t']
            if q<0: continue
            y=b['y']+b['v']*q+120*min(q,.5)**2; x=b['x']+b['d']*math.sin(b['f']*q)
            if y>1660: continue
            a=b['a']+b['s']*q; L=b['l']*(.55+.45*abs(math.cos(a*.7))); dx,dy=math.cos(a),math.sin(a); c=L*.16*math.sin(a*2)
            up=[];dn=[]
            for m in range(9):
                u=m/8; px=x+dx*(u-.5)*L-dy*c*math.sin(math.pi*u); py=y+dy*(u-.5)*L+dx*c*math.sin(math.pi*u); g=b['w']/2*math.sin(math.pi*min(1,u*.9+.1))
                up.append(((px-dy*g)*s,(py+dx*g)*s)); dn.append(((px+dy*g)*s,(py-dx*g)*s))
            sh=[(u+3,v+4) for u,v in up+dn[::-1]]
            d.polygon(sh,fill=(60,30,14)); d.polygon(up+dn[::-1],fill=b['c']); d.line(up,fill=tuple(min(255,v+50) for v in b['c']),width=2)
        # la mano por delante de las briznas recién soltadas
        z=1.0+.05*i/n; zoom(fr,z,.2,.12)[0].save(f%i,compress_level=1)
def apagon(n,ini,fin):
    """n fotogramas; entre ini y fin parpadean los móviles y se va la luz."""
    f=carpeta('apagon'); im=cover('06-putt.png',2)
    lv=lambda t: 1 if t<ini else 0 if t>=fin else [1,.25,.9,.15,.6,.08,.35,.03][int((t-ini)/(fin-ini)*8)]
    k0=.0
    for i in range(n):
        t=i/FPS; u=min(1,t/ini); u=u*u*(3-2*u)
        fr,_=zoom(im,1+.13*u,.42,.5+.4*u); fr=np.asarray(fr).astype(np.float32); l=lv(t)
        if l<1:
            noche=fr*np.array([.10,.13,.22]) if t<fin else fr*0
            fr=fr*l+noche*(1-l)
        Image.fromarray(fr.clip(0,255).astype(np.uint8)).save(f%i,compress_level=1)
def titulo(n):
    """La vitrina de cartel.py: entra con un fundido rápido desde el negro, las bombillas corren y se acerca despacio."""
    subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/cartel.py'],check=True)
    f=carpeta('titulo'); ab=[Image.open(OUT+f'cartel-{k}.png').convert('RGB') for k in 'ab']
    for i in range(n):
        t=i/FPS; z=1+.05*i/n; fr,_=zoom(ab[int(t/.2)%2],z,.5,.42)
        k=1 if t>.42 else [.0,.55,.1,.8,.35,1][min(5,int(t/.07))]  # se enciende parpadeando
        if k<1: fr=fr.point(lambda v:int(v*k))
        fr.save(f%i,compress_level=1)
if __name__=='__main__':
    from multiprocessing import Process
    os.makedirs(OUT,exist_ok=True); silueta()
    ps=[Process(target=hierba,args=(int(sys.argv[1]),)),Process(target=apagon,args=(int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]))),Process(target=titulo,args=(int(sys.argv[5]),))]
    for q in ps: q.start()
    for q in ps: q.join()
    sys.exit(max(q.exitcode for q in ps))
