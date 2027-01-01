"""Monta el reel: python3 montar.py salida.mp4 (tras retocar.py, qr_app.py y stitch_vo.py)."""
import json,os,subprocess,sys
A=os.path.relpath(os.path.dirname(os.path.abspath(__file__)));P=os.path.dirname(A);h=A+'/hook/montaje/';ap=A+'/app/'
w=json.load(open(A+'/voiceover.words.json'))
for q in w:
    q['word']=q['word'].replace('erdída','erdida').replace('erdída','erdida')
json.dump(w,open(A+'/voiceover.words.json','w'),ensure_ascii=False,indent=1)
def t(s,n=0): return [q for q in w if q['word'].lower().strip('¿¡…,.:!?')==s][n]
ini=lambda p,d=.3:t(p)['start']-d
def tras(p,x): return next(q['start'] for q in w if q['start']>x and q['word'].lower().strip('¿¡…,.:!?')==p)
i2=ini('si');p1=ini('aplicación',.25);e1=t('elija')['start']-.08;f1=tras('día',e1)-.08;o1=tras('otros',e1)-.15
i3=tras('si',i2+1)-.3;c3=tras('consultar',i3)-.1;s3=tras('para',c3)-.05
i4=ini('indique');d4=tras('suele',i4)-.1;k4=tras('campos',i4)-.35;v4=tras('si',i4)-.12;r4=tras('recibirá',i4)-.1
i5=ini('hay');izq=t('stableford')['start'];der=t('match')['start'];a5=tras('y',der)-.05;b5=tras('siete',a5)+1.95
i6=tras('en',b5)-.3;q6=ini('localice',.05);p6=tras('para',q6)-.05
i7=tras('su',p6+2.2)-.3;a7=t('función')['start']-.1;b7=tras('hándicap',a7)+.75
card=tras('bola',a7)-.15;i9=ini('perdone');i10=tras('como',i9)-.3;a10=tras('siga',i10)-.1;e10=tras('envían',i10)-.3
fin=w[-1]['end']+.55;end=fin+1.5
def app(f,s,e,rect,crop=0,z=1.0): return dict(src=ap+f,screen={'crop_y':[crop,crop]},band=True,cap_y=1450,start=s,end=e,spot={'rect':rect,'from':s+.15,'ramp':.25,'zoom':z})
T=lambda n,name:dict(tag={'num':n,'name':name,'plate':True},tag_y=400)
lab=lambda s,x,a,e:dict(text=s,x=x,at=a,until=e)
I=lambda f,a,b,**k:dict(dict(src=h+f,start=a,end=b,z=[1.0,1.0]),**k)
S=[I('01-atencion.png',0,p1,z=[1.3,1.0],focus=[.37,.5],title={'lines':['ASÍ FUNCIONA','*BOLA* *PERDIDA*'],'y':265,'size':130}),
 {k:v for k,v in app('partidas.webp',p1,i2,[0,0,1,1]).items() if k!='spot'},
 I('02-publicar.png',i2,e1,pan=[[.54,.5],[.54,.5]],**T(1,'PUBLICA TU PARTIDA')),
 app('proponer.webp',e1,f1,[28,270,752,415]),dict(app('proponer.webp',f1,o1,[28,990,752,1310],301),cap_y=1500),
 app('apuntados.webp',o1,i3,[28,455,752,988]),
 I('03-handicap.png',i3,c3,z=[1.0,1.05],focus=[.6,.5],**T(2,'ÚNETE A OTRA')),
 app('marcadores.webp',c3,s3,[32,215,748,990]),app('propuesta.webp',s3,i4,[28,908,752,1250],301),
 I('04-disponibilidad.png',i4,d4,**T(3,'TU DISPONIBILIDAD')),
 app('disponibilidad.webp',d4,k4,[28,418,752,910]),app('disponibilidad.webp',k4,v4,[28,940,752,1138],301),
 I('04-disponibilidad.png',v4,r4,z=[1.25,1.32],focus=[.5,.35]),
 app('notificacion.png',r4,i5,[28,640,752,905]),
 I('05-modos.png',i5,a5,**T(4,'MODOS DE JUEGO')),
 app('modalidades.webp',a5,b5,[24,625,760,855]),app('modalidad.webp',b5,i6,[28,570,752,968]),
 I('06-qr.png',i6,q6,**T(5,'PARTIDA ESPONTÁNEA')),
 app('qr-web.png',q6,p6,[180,508,600,930]),app('empezar.webp',p6,i7,[28,655,752,1190],301),
 I('07-cuentas.png',i7,a7,z=[1.0,1.05],focus=[.55,.45],**T(6,'TU TARJETA')),
 app('tarjeta.webp',a7,b7,[30,605,750,950]),app('completa.webp',b7,card,[28,686,752,1182],301),
 dict(src='brand/end-card/end-card.png',start=card,end=i9,z=[1.0,1.0]),
 I('08-pregunta.png',i9,i10,z=[1.3,1.36],pan=[[.33,.6],[.33,.6]]),
 I('08-pregunta.png',i10,a10,z=[1.5,1.53],pan=[[.72,.57],[.72,.57]]),
 app('tarjeta-sin-conexion.webp',a10,e10,[30,278,750,448]),app('tarjeta-todo-enviado.webp',e10,fin,[30,278,750,362]),
 I('08-pregunta.png',fin,end,title={'lines':['¿ALGUNA','*PREGUNTA?*'],'y':290,'size':150})]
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
assert all(abs(x['end']-y['start'])<1e-6 and x['end']-x['start']>.5 for x,y in zip(S,S[1:])),'cortes'
if '--plan' not in sys.argv: subprocess.run([sys.executable,'tools/build_reel.py',P+'/timeline.json'],check=True)
