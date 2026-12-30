"""Última viñeta: limpia la mancha gris del original y dibuja la versión con los ojos cerrados (parpadeo)."""
from PIL import Image,ImageDraw
R='reels/2026-12-30-tres-minutos/assets/hook/';T=170;S=4
im=Image.open(R+'p5-bola-escondida.png').convert('L').point(lambda v:255 if v>225 else v)
z=(1484,868,1536,902);im.paste(im.crop(z).point(lambda v:255 if v>90 else v),z[:2])
o=Image.new('RGB',(im.width,im.height+T),'white');o.paste(im.convert('RGB'),(0,T));o.save(R+'p5-bola-escondida-limpia.png')
d=ImageDraw.Draw(o);E=((1151,733+T,36),(1217,742+T,38))
for x,y,r in E: d.ellipse((x-r,y-r,x+r,y+r),fill='white')
b=(1100,680+T,1270,800+T);c=o.crop(b).resize((170*S,120*S),Image.LANCZOS);d=ImageDraw.Draw(c)
for x,y,r in E:
    x,y,r=(x-b[0])*S,(y-b[1])*S,(r-7)*S;d.arc((x-r,y-.6*r,x+r,y+.6*r),10,170,fill=(8,8,8),width=6*S)
o.paste(c.resize((170,120),Image.LANCZOS),b[:2]);o.save(R+'p5-parpadeo-limpia.png')
