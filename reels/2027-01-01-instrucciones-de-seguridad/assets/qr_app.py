"""Captura del QR: la demo enseña una dirección local; se cambia por la web real, y el QR lleva a bolaperdida.es (con UTM)."""
import os,numpy as np,qrcode
from PIL import Image,ImageDraw,ImageFont
A=os.path.dirname(os.path.abspath(__file__))
im=Image.open(A+'/app/qr.webp').convert('RGB');a=np.asarray(im).astype(int)
g=(a.sum(2)<300);z=g[500:930,150:640];ys,xs=np.where(z);x0,x1,y0,y1=xs.min()+150,xs.max()+151,ys.min()+500,ys.max()+501
d=ImageDraw.Draw(im);d.rectangle((x0-4,y0-4,x1+4,y1+4),fill='white')
q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=0,box_size=10)
q.add_data('https://bolaperdida.es/?utm_source=instagram&utm_medium=reel&utm_campaign=instrucciones-de-seguridad')
im.paste(q.make_image(fill_color=(11,61,46),back_color='white').convert('RGB').resize((x1-x0,y1-y0),Image.NEAREST),(x0,y0))
d.rectangle((78,972,700,1082),fill=im.getpixel((76,1000)))
d.multiline_text((84,990),'https://bolaperdida.es/unirse/01a278b7-\n3bd5-7018-8e04',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',25),fill=(20,40,32),spacing=8)
im.save(A+'/app/qr-web.png');print(x0,y0,x1,y1)
