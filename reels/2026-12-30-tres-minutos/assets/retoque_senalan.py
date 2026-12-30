"""Retoque de p1b-senalan: rayas del polo como en la viñeta de arriba y un solo guante para el de la barba."""
import json
from PIL import Image,ImageFilter,ImageDraw
R='reels/2026-12-30-tres-minutos/assets/hook/'
im=Image.open(R+'p1b-senalan.png').convert('L').point(lambda v:255 if v>225 else v)
deep=im.filter(ImageFilter.MaxFilter(7)).point(lambda v:255 if v<110 else 0)
zone=Image.new('L',im.size,0)
ImageDraw.Draw(zone).polygon([(738,634),(738,560),(800,522),(868,522),(884,496),(925,540),(925,575),(890,634)],fill=255)
im.paste(255,mask=Image.composite(deep,zone,zone))
ImageDraw.Draw(im).polygon([(116,482),(146,482),(146,514),(122,518),(112,508)],fill=255)
im.convert('RGB').save(R+'p1b-senalan-limpia.png')
