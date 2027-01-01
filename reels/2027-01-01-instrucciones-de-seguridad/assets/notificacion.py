"""Pantalla de bloqueo con el aviso real de la app (es un correo): asunto y texto de email-templates.ts."""
import os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
A=os.path.dirname(os.path.abspath(__file__));R=A+'/../../../'
if not os.path.exists('/tmp/inter.ttf'):
    f=TTFont(R+'brand/fonts/inter-latin-wght.woff2');f.flavor=None;f.save('/tmp/inter.ttf')
def F(s,w=400):
    f=ImageFont.truetype('/tmp/inter.ttf',s);f.set_variation_by_axes([w]);return f
W,H=780,1688
b=Image.open(A+'/hook/montaje/04-disponibilidad.png').convert('RGB');b=b.crop((0,0,863,1868)).resize((W,H)).filter(ImageFilter.GaussianBlur(26))
im=Image.blend(b,Image.new('RGB',(W,H),(7,32,24)),.55);d=ImageDraw.Draw(im)
d.text((W/2,230),'sábado, 20 de febrero',font=F(38,600),fill='white',anchor='mm')
d.text((W/2,350),'14:05',font=F(176,700),fill='white',anchor='mm')
x0,y0,x1,y1=28,640,752,905
d.rounded_rectangle((x0,y0,x1,y1),44,fill=(240,245,242))
d.rounded_rectangle((54,670,138,754),20,fill=(40,120,230));d.rectangle((70,692,122,732),outline='white',width=5);d.line((70,692,96,716,122,692),fill='white',width=5)
d.text((162,672),'Bola Perdida',font=F(32,700),fill=(15,30,24));d.text((722,675),'ahora',font=F(26),fill=(110,120,115),anchor='ra')
def wrap(t,f,w):
    r=[];c=''
    for q in t.split():
        if d.textlength((c+' '+q).strip(),font=f)>w: r.append(c);c=q
        else: c=(c+' '+q).strip()
    return r+[c]
y=716
for t,f,c in (('Nueva partida que encaja contigo: Los Pinos, sábado 27 de febrero, 10:00',F(29,600),(15,30,24)),('¡Apúntate antes de que se llene!',F(28),(70,85,78))):
    for l in wrap(t,f,560): d.text((162,y),l,font=f,fill=c);y+=39
    y+=4
im.save(A+'/app/notificacion.png');print(y)
