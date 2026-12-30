"""Monta el reel: python3 montar.py salida.mp4 (tras stitch_vo.py). Calcula los tiempos con las palabras de la voz."""
import json,os,subprocess,sys
A=os.path.relpath(os.path.dirname(os.path.abspath(__file__))); P=os.path.dirname(A); h=A+'/hook/'
from PIL import Image,ImageDraw,ImageFont
# captura de la app: sábado 23 de enero (misma pantalla de demo, solo cambia el día)
APP=A+'/app/partidas-abiertas-23-ene.png'
if not os.path.exists(APP):
    from fontTools.ttLib import TTFont
    import glob
    im=Image.open('reels/2026-12-30-tres-minutos/assets/app/partidas-abiertas-16-ene.png').convert('RGB')
    f=TTFont(sorted(glob.glob('brand/fonts/inter*700*.woff2')+glob.glob('brand/fonts/inter*.woff2'))[0]); f.flavor=None; f.save('/tmp/inter.ttf'); ft=ImageFont.truetype('/tmp/inter.ttf',47)
    try: ft.set_variation_by_axes([700])
    except OSError: pass
    d=ImageDraw.Draw(im)
    for y in (0,239): d.rectangle((72,822+y,152,866+y),fill=im.getpixel((72,820+y))); d.text((112,845+y),'23',font=ft,fill='white',anchor='mm')
    im.save(APP)
w=json.load(open(A+'/voiceover.words.json'))
for q in w:
    if 'erdída' in q['word']: q['word']=q['word'].replace('erdída','erdida')
# «bola perdida punto es» → «bolaperdida.es» en el subtítulo no hace falta: sale en la pantalla final
json.dump(w,open(A+'/voiceover.words.json','w'),ensure_ascii=False,indent=1)
def t(s,n=0): return [q for q in w if q['word'].lower().strip('¿¡…,.:!?')==s][n]
i2=t('solo')['start']-.2; i4=t('lleva')['start']-.15; mar=t('y',1)['start']-.1; i3=t('ahora',1)['start']-.1
nico=t('seguid')['start']-.25; bea=t('que')['start']-.08; i6=t('hoyo')['start']-.35; off=t('batería')['end']+.05; neg=off+.5
tit=t('luz',1)['start']-.25; app=t('solo',1)['start']-.15; enc=t('encuentras')['start']; card=t('crea')['start']-.12; fin=t('muy')['start']-.2; end=t('ve',1)['end']+.95
n=lambda a,b:round((b-a)*30)+2
subprocess.run([sys.executable,A+'/efectos.py',str(n(i3,nico)),str(n(i6,tit)),f'{off-i6:.3f}',f'{neg-i6:.3f}',str(n(tit,app))],check=True)
F='/tmp/luz15/'; I7=h+('07-final.png' if os.path.exists(h+'07-final.png') else 'provisionales/07-final-v1.png')
scr=dict(src=APP,screen={'crop_y':[40,40]},band=True,cap_y=1450)
S=[dict(src=h+'01-tee.png',start=0,end=i2,z=[1.0,1.09],focus=[.5,.38]),
 dict(src=h+'02-amenaza-montaje.png',start=i2,end=i4,z=[1.0,1.7],focus=[.51,.36]),
 dict(src=h+'04-espera.png',start=i4,end=mar,z=[1.22,1.28],pan=[[.41,.55],[.41,.55]]),
 dict(src=h+'04-espera.png',start=mar,end=i3,z=[1.0,1.0]),
 dict(frames=F+'hierba/%04d.png',start=i3,end=nico),
 dict(src=h+'05-carrera.png',start=nico,end=bea,z=[1.3,1.36],pan=[[.38,.45],[.38,.45]]),
 dict(src=h+'05-carrera.png',start=bea,end=bea+1.62,z=[1.75,1.85],pan=[[.75,.27],[.76,.265]],cap_y=1440),
 dict(src=h+'05-carrera.png',start=bea+1.62,end=i6,z=[1.0,1.0]),
 dict(frames=F+'apagon/%04d.png',start=i6,end=tit,cap_y=1130),
 dict(frames=F+'titulo/%04d.png',start=tit,end=app),
 dict(scr,start=app,end=enc-.1,spot={'rect':[306,253,636,341],'from':app+.5,'ramp':.25,'zoom':1.0}),
 dict(scr,start=enc-.1,end=card,spot={'rect':[32,749,748,963],'from':enc-.1,'ramp':.25,'zoom':1.0}),
 dict(src='brand/end-card/end-card.png',start=card,end=fin,z=[1.0,1.0]),
 dict(src=I7,start=fin,end=t('pero')['start']-.1,z=[1.9,2.05],pan=[[.49,.8],[.49,.8]],cap_y=960),
 dict(src=I7,start=t('pero')['start']-.1,end=end,z=[1.0,1.0],title={'lines':['¿HASTA QUÉ HOYO','LLEGAS *TÚ?*'],'y':270,'size':118,'from':t('a',1)['start']-.1,'until':end})]
tl=dict(out=sys.argv[1],voiceover=A+'/voiceover.mp3',words=A+'/voiceover.words.json',duration=end,no_captions=[[tit,app],[card,fin]],shots=S)
json.dump(tl,open(P+'/timeline.json','w'),ensure_ascii=False,indent=1)
print({k:round(v,2) for k,v in dict(i2=i2,i4=i4,i3=i3,nico=nico,bea=bea,i6=i6,off=off,tit=tit,app=app,card=card,fin=fin,end=end).items()})
subprocess.run([sys.executable,'tools/build_reel.py',P+'/timeline.json'],check=True)
