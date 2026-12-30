"""Imagen 8: cejas más blancas, como en el invierno."""
import os,numpy as np
from PIL import Image,ImageDraw,ImageFilter
A=os.path.dirname(os.path.abspath(__file__))+"/hook/"
im=Image.open(A+"provisionales/08a-mayores-original.png").convert("RGB");a=np.asarray(im,float);l=a.mean(2)
C=[[(212,538),(240,538),(268,540),(270,553),(258,560),(238,553),(212,556)],[(340,572),(362,566),(372,578),(366,588),(340,592)],[(374,566),(388,566),(394,582),(384,584),(374,576)]]
c=np.zeros(l.shape)
for p in C:
    m=Image.new("L",im.size,0);ImageDraw.Draw(m).polygon(p,fill=255);c+=np.asarray(m.filter(ImageFilter.GaussianBlur(.5)),float)/255
c=np.clip(c,0,1)*np.clip((125-l)/40,0,1)*.9
a=a*(1-c[...,None])+(l*.55+128)[...,None]*np.array([1,.96,.9])*c[...,None]
o=Image.fromarray(np.clip(a,0,255).astype("uint8"));o.save(A+"08a-mayores.png")
z=Image.new("RGB",(1200,1000));z.paste(im.crop((130,470,430,670)).resize((1200,800)).resize((750,500)),(0,0));z.paste(o.crop((130,470,430,670)).resize((750,500),Image.LANCZOS),(0,500));z.save("/tmp/r.png")
