"""Fotogramas con efectos para el montaje (se guardan en /tmp/luz15): python3 efectos.py
retoque de la silueta (2), briznas de hierba (3), apagón de los móviles (6) y título."""
import math, os, random, shutil, sys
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
    for k in range(46):
        t0=r.uniform(-.1,1.5) if k>9 else r.uniform(-.1,.25)
        bl.append(dict(t=t0,x=r.gauss(268,26),y=r.uniform(272,300),v=r.uniform(330,520),l=r.uniform(32,58),w=r.uniform(5,8.5),a=r.uniform(0,math.pi),s=r.uniform(-4,4),d=r.uniform(5,16),f=r.uniform(2,4),c=r.choice([(150,196,60),(118,168,44),(182,206,82),(96,140,40)])))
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
    f=carpeta('titulo'); src=Image.open(H_+'02-amenaza-montaje.png').convert('RGB')
    F='brand/fonts/barlow-condensed-800.ttf'
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); ys=[]
    for txt,size,y in (("LUZ HASTA",236,690),('EL 15',470,1015)):
        ft=ImageFont.truetype(F,size); w=d.textlength(txt,font=ft); d.text(((W-w)/2,y),txt,font=ft,fill=255,anchor='ls' if 0 else 'lm')
    bb=m.getbbox(); g=np.zeros((H,W,3),np.float32); st=[(0,(255,246,190)),(.42,(255,196,60)),(.52,(214,70,40)),(.56,(255,150,60)),(1,(236,52,128))]
    # degradado por línea, como un horizonte cromado
    for a,b in ((560,800),(800,1230)):
        sub=np.asarray(m)[a:b]; rows=np.where(sub.max(1)>0)[0]; y0,y1=a+rows[0],a+rows[-1]
        for y in range(y0,y1+1):
            u=(y-y0)/(y1-y0)
            for (p,c),(q,e) in zip(st,st[1:]):
                if p<=u<=q: g[y]=np.array(c)+(np.array(e)-np.array(c))*(u-p)/(q-p); break
    grad=Image.fromarray(g.astype(np.uint8)); borde=m.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(1.2)); glow=m.filter(ImageFilter.GaussianBlur(38))
    base=src.crop((95,60,95+750,60+1333)).resize((W,H),Image.LANCZOS)
    b=np.asarray(base).astype(np.float32); vy=np.linspace(0,1,H)[:,None,None]; b=b*(.62-.5*np.clip((vy-.42)/.3,0,1)); base=Image.fromarray(b.clip(0,255).astype(np.uint8))
    for i in range(n):
        t=i/FPS; fr=base.resize((W,H),Image.BICUBIC,box=(8*t,14*t,W-8*t,H-14*t))
        fr=ImageChops.add(fr,Image.composite(Image.new('RGB',(W,H),(200,60,50)),Image.new('RGB',(W,H)),glow.point(lambda v:int(v*.75))))
        cap=Image.new('RGBA',(W,H)); cap.paste((24,6,34,255),mask=borde); cap.paste(grad,mask=m)
        x=-500+2100*max(0,(t-.45)/.9); br=Image.new('L',(W,H),0); ImageDraw.Draw(br).polygon([(x,500),(x+130,500),(x-120,1300),(x-250,1300)],fill=210)
        cap.paste((255,255,255,255),mask=ImageChops.multiply(br.filter(ImageFilter.GaussianBlur(14)),m))
        e=1-(1-min(1,t/.28))**3; z=1+1.1*(1-e)+.02*t; c=cap.resize((int(W*z),int(H*z)),Image.BICUBIC); ox,oy=(c.width-W)//2,int((c.height-H)*.47); c=c.crop((ox,oy,ox+W,oy+H))
        c.putalpha(c.getchannel('A').point(lambda v:int(v*min(1,t/.15)))); fr=fr.convert('RGBA'); fr.alpha_composite(c); fr=fr.convert('RGB')
        if .24<t<.5: fr=Image.blend(fr,Image.new('RGB',(W,H),(255,236,200)),.55*(1-(t-.24)/.26))
        fr.save(f%i,compress_level=1)
if __name__=='__main__':
    silueta(); hierba(int(sys.argv[1])); apagon(int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])); titulo(int(sys.argv[5]))
