"""Cartel de cine en su vitrina con bombillas (estados A y B de las luces): /tmp/luz15/cartel-a.png y -b.png, a 2160x3840."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
A=os.path.dirname(os.path.abspath(__file__)); Q=2; W,H=1080*Q,1920*Q
RS=A+'/fuentes/RacingSansOne-Regular.ttf'; SC=A+'/fuentes/SixCaps.ttf'; BC='brand/fonts/barlow-condensed-800.ttf'
def F(p,s): return ImageFont.truetype(p,int(s*Q))
def degradado(size,st):
    h=size[1]; g=np.zeros((h,1,3),np.float32)
    for y in range(h):
        u=y/max(1,h-1)
        for (p,c),(q,e) in zip(st,st[1:]):
            if p<=u<=q: g[y,0]=np.array(c)+(np.array(e)-np.array(c))*(u-p)/(q-p); break
    return Image.fromarray(np.repeat(g,size[0],1).astype(np.uint8))
def rotulo(txt,size,st):
    """Letra con degradado, filo claro y relieve oscuro hacia abajo."""
    f=F(RS,size); l,t,r,b=f.getbbox(txt); m=60*Q; w,h=r-l+2*m,b-t+2*m
    k=Image.new('L',(w,h)); ImageDraw.Draw(k).text((m-l,m-t),txt,font=f,fill=255)
    filo=k.filter(ImageFilter.MaxFilter(4*Q+1)); neg=k.filter(ImageFilter.MaxFilter(8*Q+1))
    o=Image.new('RGBA',(w,h)); som=Image.new('L',(w,h))
    for i in range(int(size*.075)*Q,0,-1): som=ImageChops.lighter(som,ImageChops.offset(neg,-i//2,i))
    o.paste((52,6,30,255),mask=som); o.paste((52,6,30,255),mask=neg); o.paste((255,240,190,255),mask=filo)
    g=Image.new('RGB',(w,h)); g.paste(degradado((w,h-2*m),st),(0,m)); o.paste(g,mask=k); return o
def centrado(d,y,txt,f,fill,cx):
    d.text((cx,y),txt,font=f,fill=fill,anchor='mt',stroke_width=3*Q,stroke_fill=(70,14,30))
def cartel(w,h):
    src=Image.open(A+'/hook/01-tee.png').convert('RGB'); s=w/900
    im=src.crop((46,215,946,1586)).resize((w,int(1371*s)),Image.LANCZOS)
    p=Image.new('RGB',(w,h),(14,6,22)); p.paste(im,(0,0))
    a=np.asarray(p).astype(np.float32); y=np.linspace(0,1,h)[:,None,None]
    k=np.clip((y-.48)/.22,0,1); a=a*(1-k)+np.array([16,6,26])*k; a*=1-.35*np.clip((.13-y)/.13,0,1)
    p=Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(p); cx=w//2
    centrado(d,int(h*.028),'DIECIOCHO HOYOS. UN SOLO SOL.',F(BC,54),(255,236,190),cx)
    st=[(0,(255,250,190)),(.45,(255,196,40)),(1,(240,60,40))]
    t1=rotulo('LUZ HASTA',146,st); t2=rotulo('EL 15',262,st)
    for t,yy in ((t1,.475),(t2,.565)):
        t=t.rotate(4,expand=True,resample=Image.BICUBIC); lim=w-6*Q
        p.alpha_composite(t,(cx-t.width//2 if t.width<=w else 0,int(h*yy)-60*Q)) if t.width<=w else p.alpha_composite(t.crop(((t.width-w)//2,0,(t.width+w)//2,t.height)),(0,int(h*yy)-60*Q))
    d=ImageDraw.Draw(p); c=(236,222,205)
    for yy,txt,z in ((.862,'UNA PRODUCCIÓN DE CUATRO AMIGOS QUE SALIERON TARDE',50),(.918,'CON  NICO  BEA  SARA  MARCOS   Y  «EL SEÑOR DEL VIENTO»',50),(.974,'ILUMINACIÓN  TRES MÓVILES     VIENTO  NINGUNO     SECUELA  SI NOS DA TIEMPO',50)):
        f=F(SC,z); b=f.getbbox(txt); d.text((cx,int(h*yy)),txt,font=f,fill=c,anchor='ms')
    return p.convert('RGB')
def vitrina(fase):
    f=Image.new('RGB',(W,H),(20,9,24)); yy,xx=np.mgrid[0:H:8,0:W:8]
    r=np.exp(-(((xx-W/2)/(W*.55))**2+((yy-H*.45)/(H*.42))**2)); a=np.array([20,9,24])+r[...,None]*np.array([66,16,34]); f=Image.fromarray(a.astype(np.uint8)).resize((W,H),Image.BICUBIC)
    d=ImageDraw.Draw(f); x0,y0,x1,y1=(v*Q for v in (105,405,975,1578)); m=34*Q
    # letrero superior
    sx0,sy0,sx1,sy1=(v*Q for v in (105,232,975,384)); d.rounded_rectangle((sx0,sy0,sx1,sy1),18*Q,fill=(150,20,30),outline=(226,170,80),width=5*Q); d.rounded_rectangle((sx0+m,sy0+m*.95,sx1-m,sy1-m*.95),8*Q,fill=(255,240,205))
    ft=F(BC,69); d.text(((sx0+sx1)/2,(sy0+sy1)/2+1*Q),'PRÓXIMAMENTE EN TU MÓVIL',font=ft,fill=(120,12,26),anchor='mm')
    d.rounded_rectangle((x0,y0,x1,y1),18*Q,fill=(150,20,30),outline=(226,170,80),width=5*Q)
    c=cartel(x1-x0-2*m,y1-y0-2*m); f.paste(c,(x0+m,y0+m)); d.rectangle((x0+m,y0+m,x1-m,y1-m),outline=(60,6,14),width=3*Q)
    luz=Image.new('RGB',(W,H)); L=ImageDraw.Draw(luz); n=0
    def bomb(x,y):
        nonlocal n; on=(n+fase)%2==0; n+=1; r=8*Q
        L.ellipse((x-r*2,y-r*2,x+r*2,y+r*2),fill=(255,170,60) if on else (90,40,14)); d.ellipse((x-r,y-r,x+r,y+r),fill=(255,246,205) if on else (214,140,70))
    for a0,b0,a1,b1 in ((sx0,sy0,sx1,sy1),(x0,y0,x1,y1)):
        e=17*Q; a0+=e;b0+=e;a1-=e;b1-=e; k=round((a1-a0)/(44*Q)); j=round((b1-b0)/(44*Q))
        for i in range(k): bomb(a0+(a1-a0)*i/k,b0)
        for i in range(j): bomb(a1,b0+(b1-b0)*i/j)
        for i in range(k): bomb(a1-(a1-a0)*i/k,b1)
        for i in range(j): bomb(a0,b1-(b1-b0)*i/j)
    return ImageChops.add(f,luz.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(6*Q)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.55)))
if __name__=='__main__':
    os.makedirs('/tmp/luz15',exist_ok=True)
    for k,n in enumerate('ab'): vitrina(k).save(f'/tmp/luz15/cartel-{n}.png',compress_level=1)
