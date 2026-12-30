"""Retoque de p4b-minuto (después de preparar.py): la falda vuelve a ser un pantalón corto."""
from PIL import Image,ImageDraw
f='reels/2026-12-30-tres-minutos/assets/hook/p4b-minuto-limpia.png'
im=Image.open(f);S=4;b=(520,690,620,735)
c=im.crop(b).resize((400,180),Image.LANCZOS);d=ImageDraw.Draw(c)
P=lambda *p:[((x-b[0])*S,(y-b[1])*S) for x,y in p]
d.polygon(P((569,709),(557,727),(581,727)),fill='white')
for l in(P((569,708),(563,716),(556,721)),P((569,708),(574,716),(582,721))):d.line(l,fill=(8,8,8),width=5*S,joint='curve')
for l in(P((559,721),(561,729)),P((573,719),(571,729))):d.line(l,fill=(8,8,8),width=5*S)
im.paste(c.resize((100,45),Image.LANCZOS),b[:2]);im.save(f)
