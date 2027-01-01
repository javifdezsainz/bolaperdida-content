"""Monta el reel: python3 montar.py salida.mp4 (tras retocar.py, qr_app.py y stitch_vo.py)."""
import json,os,subprocess,sys
A=os.path.relpath(os.path.dirname(os.path.abspath(__file__)));P=os.path.dirname(A);h=A+'/hook/montaje/';ap=A+'/app/'
w=json.load(open(A+'/voiceover.words.json'))
for q in w:
    q['word']=q['word'].replace('erdída','erdida').replace('erdída','erdida')
json.dump(w,open(A+'/voiceover.words.json','w'),ensure_ascii=False,indent=1)
def t(s,n=0): return [q for q in w if q['word'].lower().strip('¿¡…,.:!?')==s][n]
i2=t('si')['start']-.3;a2=t('para')['start']-.1;i3=t('puede')['start']-.3;a3=t('acompañantes')['end']+.05
i4=t('indique')['start']-.3;a4=t('recibirá')['start']-.1;i5=t('hay')['start']-.3;a5=t('play')['end']+.3
i6=t('en',0)['start']-.3;a6=t('qr')['start']-.05;i7=t('su',3)['start']-.3
a7=t('función')['start']-.1;card=t('bola')['start']-.15;i9=t('perdone')['start']-.3
i10=t('si',2)['start']-.3;a10=t('la',-1)['start']-.1;fin=t('cobertura')['end']+.25;end=fin+1.5
izq=t('stableford')['start'];der=t('match')['start']
def app(f,s,e,rect,crop=0,z=1.0): return dict(src=ap+f,screen={'crop_y':[crop,crop]},band=True,cap_y=1450,start=s,end=e,spot={'rect':rect,'from':s+.15,'ramp':.25,'zoom':z})
T=lambda n,name:dict(tag={'num':n,'name':name,'plate':True},tag_y=400)
lab=lambda s,x,a,e:dict(text=s,x=x,at=a,until=e)
S=[dict(src=h+'01-atencion.png',start=0,end=i2,z=[1.75,1.0],focus=[.37,.5]),
 dict(src=h+'02-publicar.png',start=i2,end=a2,z=[1.0,1.0],**T(1,'PUBLICA')),
 app('propuesta.webp',a2,i3,[28,908,752,1250],301),
 dict(src=h+'03-handicap.png',start=i3,end=a3,z=[1.0,1.06],focus=[.6,.5],**T(2,'APÚNTATE')),
 app('marcadores.webp',a3,i4,[32,215,748,990]),
 dict(src=h+'04-disponibilidad.png',start=i4,end=a4,z=[1.0,1.08],focus=[.5,.3],**T(3,'TU DISPONIBILIDAD')),
 app('avisos.webp',a4,i5,[36,1060,752,1210],301),
 dict(src=h+'05-modos.png',start=i5,end=a5,z=[1.0,1.0],**T(4,'MODOS DE JUEGO')),
 app('modalidades.webp',a5,i6,[24,625,760,855]),
 dict(src=h+'06-qr.png',start=i6,end=a6,z=[1.0,1.06],focus=[.5,.4],**T(5,'EL QR')),
 app('qr-web.png',a6,i7,[180,508,600,930],0),
 dict(src=h+'07-cuentas.png',start=i7,end=a7,z=[1.0,1.05],focus=[.55,.45],**T(6,'TU TARJETA')),
 app('tarjeta.webp',a7,card,[30,605,750,950]),
 dict(src='brand/end-card/end-card.png',start=card,end=i9,z=[1.0,1.0]),
 dict(src=h+'08-pregunta.png',start=i9,end=i10,z=[1.3,1.36],pan=[[.33,.6],[.33,.6]]),
 dict(src=h+'08-pregunta.png',start=i10,end=a10,z=[1.5,1.53],pan=[[.72,.57],[.72,.57]]),
 app('tarjeta-sin-conexion.webp',a10,fin,[30,278,750,448]),
 dict(src=h+'08-pregunta.png',start=fin,end=end,z=[1.0,1.0],title={'lines':['¿ALGUNA','*PREGUNTA?*'],'y':290,'size':150})]
# rótulos a cada lado de la azafata: una imagen por estado
from PIL import Image,ImageDraw,ImageFont
b=next(i for i,s in enumerate(S) if '05-modos' in s['src']);im=Image.open(h+'05-modos.png').convert('RGB');ft=ImageFont.truetype('brand/fonts/barlow-condensed-800.ttf',76)
def rot(im,s,cx):
    im=im.copy();d=ImageDraw.Draw(im);W=d.textlength(s,font=ft);d.rounded_rectangle((cx-W/2-20,905,cx+W/2+20,1000),18,fill=(11,61,46));d.text((cx,952),s,font=ft,fill=(200,242,90),anchor='mm');return im
m1=rot(im,'STABLEFORD',208);m1.save(h+'05b.png');rot(m1,'MATCH PLAY',845).save(h+'05c.png')
s=S.pop(b);S[b:b]=[dict(s,end=izq),dict(s,src=h+'05b.png',start=izq,end=der),dict(s,src=h+'05c.png',start=der)]
tl=dict(out=sys.argv[1],voiceover=A+'/voiceover.mp3',words=A+'/voiceover.words.json',duration=end,no_captions=[[card,i9]],shots=S)
json.dump(tl,open(P+'/timeline.json','w'),ensure_ascii=False,indent=1)
for s in S: print(f"{s['start']:.2f}-{s['end']:.2f} {os.path.basename(s['src'])}")
subprocess.run([sys.executable,'tools/build_reel.py',P+'/timeline.json'],check=True)
