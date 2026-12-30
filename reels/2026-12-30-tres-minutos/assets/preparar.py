"""Limpia el papel (gris a blanco) y añade margen blanco: python3 preparar.py nombre [arriba] [lados]"""
import sys
from PIL import Image
R='reels/2026-12-30-tres-minutos/assets/hook/'
n=sys.argv[1];t,l=(int(v) for v in (sys.argv[2:]+['0','0'])[:2])
im=Image.open(R+n+'.png').convert('L').point(lambda v:255 if v>225 else v)
o=Image.new('RGB',(im.width+2*l,im.height+t),'white');o.paste(im.convert('RGB'),(l,t));o.save(R+n+'-limpia.png')
