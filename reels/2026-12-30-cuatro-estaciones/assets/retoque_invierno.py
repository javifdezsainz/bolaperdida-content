"""Imagen 5: mano de Tomás sin guante y pelo y cejas más blancos."""
import os,numpy as np
from PIL import Image,ImageDraw,ImageFilter
A=os.path.dirname(os.path.abspath(__file__))+"/hook/"
im=Image.open(A+"provisionales/05-invierno-v2.png").convert("RGB");a=np.asarray(im,float)
def mask(P,ox,oy,z,b=.8):
    m=Image.new("L",im.size,0);ImageDraw.Draw(m).polygon([(ox+x/z,oy+y/z) for x,y in P],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(b)),float)/255
def mix(a,b,m): return a*(1-m[...,None])+b*m[...,None]
R,G,B=a[...,0],a[...,1],a[...,2];l=a.mean(2)
# guante → piel (se borra la costura de la muñeca)
P=[(178,195),(210,178),(260,180),(300,200),(302,235),(330,350),(325,395),(290,455),(225,485),(175,480),(170,440),(185,365),(165,385),(115,420),(120,320),(170,230)]
g=mask(P,700,850,4)*np.clip((R-95)/40,0,1)*np.clip((G/R-.60)/.1,0,1)
s=mask([(170,205),(305,210),(305,250),(170,232)],700,850,4,.6)
piel=a*np.array([.965,.80,.63])
a=mix(a,piel,g);a=mix(a,np.broadcast_to(np.array([222.,152.,97.]),a.shape),s*np.clip((R-60)/30,0,1)*np.clip((G/R-.45)/.1,0,1))
# pelo
J=[(45,215),(60,165),(110,90),(170,60),(300,60),(345,95),(402,170),(398,212),(350,195),(325,155),(300,190),(270,190),(240,260),(225,290),(195,285),(195,250),(175,235),(150,260),(155,320),(120,330),(75,290),(45,250)]
T=[(940,300),(955,255),(1000,232),(1050,238),(1120,258),(1165,285),(1197,340),(1200,400),(1185,480),(1150,510),(1115,500),(1147,450),(1140,420),(1110,410),(1078,442),(1065,400),(1075,330),(1060,312),(990,285),(950,312)]
h=np.maximum(mask(J,210,390,2.5),mask(T,210,390,2.5))*np.clip((92-(R-B))/25,0,1)*np.clip((R-B+2)/12,0,1)*np.clip((l-50)/55,0,1)
b=(255*(l/255)**.52)[...,None]*np.array([1.0,.972,.93]);a=mix(a,np.clip(b,0,248),h*.92)
# cejas
C=[[(268,232),(350,232),(378,262),(372,280),(340,264),(272,260)],[(903,330),(940,312),(947,335),(910,362)],[(963,316),(1030,336),(1040,370),(968,344)]]
c=sum(mask(p,210,390,2.5,.5) for p in C)*np.clip((125-l)/40,0,1)
a=mix(a,(l*.55+128)[...,None]*np.array([1,.96,.9]),np.clip(c,0,1)*.9)
out=Image.fromarray(np.clip(a,0,255).astype("uint8"));out.save(A+"05-invierno.png")
o=Image.new("RGB",(1200,1000));o.paste(out.crop((210,390,690,610)).resize((1200,550),Image.LANCZOS),(0,0));o.paste(out.crop((700,870,820,980)).resize((480,440),Image.LANCZOS),(0,555));o.paste(out.crop((100,400,820,1100)).resize((452,440),Image.LANCZOS),(500,555));o.save("/tmp/r.png")
