"""Primer plano de Mulligan a partir de la V3, con los ojos convertidos en botones -> hook/v3b-ojos-boton.jpg"""
import os,math,numpy as np
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__))+"/hook/";X,Y,W,HH,K=770,330,720,452,3
im=Image.open(H+"v3-rough.jpg").convert("RGB").crop((X,Y,X+W,Y+HH)).resize((W*K,HH*K),Image.LANCZOS)
dx,dy=(890-X)*K,(440-Y)*K;orig=im.copy();Q=2;R=98
ink=(24,22,22)
def button(rot):
    n=260*Q;c=n/2;b=Image.new("RGBA",(n,n),(0,0,0,0));d=ImageDraw.Draw(b)
    e=lambda r,f:d.ellipse((c-r*Q,c-r*Q,c+r*Q,c+r*Q),fill=f)
    e(R,ink);e(R-10,(176,112,62));e(R-27,(122,72,38));e(R-32,(192,128,74))
    d.arc((c-(R-18)*Q,c-(R-18)*Q,c+(R-18)*Q,c+(R-18)*Q),195,260,fill=(232,186,136),width=8*Q)
    h=[(c+24*Q*sx,c+24*Q*sy) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
    for x,y in h: d.ellipse((x-12*Q,y-12*Q,x+12*Q,y+12*Q),fill=ink)
    for a,z in((0,2),(1,3)): d.line((h[a],h[z]),fill=ink,width=15*Q);d.line((h[a],h[z]),fill=(246,238,220),width=8*Q)
    return b.rotate(rot,Image.BICUBIC).resize((260,260),Image.LANCZOS)
g=np.random.default_rng(3).normal(0,1,(HH*K,W*K));g=np.asarray(Image.fromarray(np.uint8(np.clip(g*40+128,0,255))).filter(ImageFilter.GaussianBlur(3)),float);g=(g-g.mean())/g.std()*5
lay=im.copy()
for (x,y),r in(((443,452),8),((786,474),-12)): b=button(r);lay.paste(b,(dx+x-130,dy+y-130),b)
m=np.any(np.asarray(lay)!=np.asarray(im),2);a=np.asarray(lay,float);a[m]+=g[m][:,None];im=Image.fromarray(np.uint8(np.clip(a,0,255)))
mk=Image.new("L",im.size,0);d=ImageDraw.Draw(mk)
for p in([(285,275),(575,290),(568,386),(285,376)],[(668,300),(945,325),(945,416),(672,398)]): d.polygon([(dx+x,dy+y) for x,y in p],fill=255)
im.paste(orig,(0,0),mk.filter(ImageFilter.GaussianBlur(2)));im.save(H+"v3b-ojos-boton.jpg",quality=93)
