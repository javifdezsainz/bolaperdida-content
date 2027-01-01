"""Retoques y paso a 9:16: hook/*.png (1051×1497) → hook/montaje/*.png. Alarga con cielo, hojas, césped o mantel."""
import os,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
A=os.path.dirname(os.path.abspath(__file__));H=A+'/hook/';O=H+'montaje/';os.makedirs(O,exist_ok=True)
F=A+'/../../../brand/fonts/barlow-condensed-800.ttf'
def a(n): return np.asarray(Image.open(H+n+'.png').convert('RGB')).astype(np.float32)
def alarga(x,arriba=0,abajo=0,modo='reflect'):
    """'cielo': continúa el degradado por arriba; 'reflect': espejo (hojas, césped, mantel)."""
    if arriba:
        if modo=='cielo':
            f=x[:6].mean(0);f=np.stack([np.convolve(np.pad(f[:,c],60,'edge'),np.ones(121)/121,'valid') for c in range(3)],1)
            pend=(x[:10].mean((0,1))-x[110:120].mean((0,1)))/110
            k=np.arange(arriba,0,-1)[:,None,None]
            top=f[None]+pend*k*.6+np.random.default_rng(1).normal(0,.8,(arriba,x.shape[1],1))
            m=np.linspace(0,1,24)[:,None,None];x=x.copy();x[:24]=f[None]*(1-m)+x[:24]*m
        else: top=x[1:arriba+1][::-1]
        x=np.concatenate([top,x])
    if abajo and modo=='liso': x=np.concatenate([x,np.repeat(x[-30:].mean((0,1),keepdims=True),abajo,0).repeat(x.shape[1],1)+np.random.default_rng(2).normal(0,1,(abajo,x.shape[1],1))])
    elif abajo: x=np.concatenate([x,x[-abajo-1:-1][::-1]])
    return x
def recolor(x,caja,cond,fn,pol=None):
    x0,y0,x1,y1=caja;r=x[y0:y1,x0:x1].copy();m=cond(r).astype(np.uint8)*255
    if pol: q=Image.new('L',(x1-x0,y1-y0));ImageDraw.Draw(q).polygon([(u-x0,v-y0) for u,v in pol],fill=255);m=np.minimum(m,np.asarray(q))
    m=np.asarray(Image.fromarray(m).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.7)))[...,None]/255
    y=x.copy();y[y0:y1,x0:x1]=r*(1-m)+fn(r)*m;return y
def guarda(n,x): Image.fromarray(np.clip(x,0,255).astype(np.uint8)).save(O+n+'.png')
if __name__=='__main__':
    # 1: guante de Hugo, de negro a blanco (los trazos negros se quedan)
    x=a('01-atencion')
    def gris(r): l=r.mean(2);return (l>38)&(l<95)&(r.max(2)-r.min(2)<22)
    x=recolor(x,(56,738,118,778),gris,lambda r:np.clip(r.mean(2,keepdims=True)*1.2+160,0,238)*np.array([1,.99,.97]),pol=[(56,773),(62,758),(76,742),(94,741),(99,752),(107,757),(101,772),(78,776)])
    guarda('01-atencion',alarga(x,371,modo='cielo'))
    # 2: Vera sin guante en la derecha
    x=a('02-publicar')
    def blanco(r): l=r.mean(2);return (l>150)&(r.max(2)-r.min(2)<40)
    x=recolor(x,(872,462,912,510),blanco,lambda r:r.mean(2,keepdims=True)/240*np.array([250,180,132]))
    guarda('02-publicar',alarga(x,90))
    # 3: hándicaps en las tarjetas
    x=alarga(a('03-handicap'),180,191);im=Image.fromarray(np.clip(x,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
    ft=ImageFont.truetype(F,112)
    for cx,n in ((146,'8'),(393,'19'),(646,'26')): d.text((cx,180+704),n,font=ft,fill=(20,48,38),anchor='mm')
    im.save(O+'03-handicap.png')
    guarda('04-disponibilidad',alarga(a('04-disponibilidad'),0,371,'liso'))
    guarda('05-modos',alarga(a('05-modos'),371,modo='cielo'))
    guarda('06-qr',alarga(a('06-qr'),90))
    guarda('07-cuentas',alarga(a('07-cuentas'),371,modo='cielo'))
    guarda('08-pregunta',alarga(a('08-pregunta'),371,modo='cielo'))
