"""Monta el reel: python3 montar.py salida.mp4 (tras stitch_vo.py y retocar.py). Los tiempos salen de las palabras de la voz."""
import json,os,subprocess,sys
A=os.path.relpath(os.path.dirname(os.path.abspath(__file__)));P=os.path.dirname(A);h=A+'/hook/';m=h+'montaje/'
w=json.load(open(A+'/voiceover.words.json'))
c=lambda q:q['word'].lower().strip('«»¿!¡…,.:?')
def t(s,n=0): return [q for q in w if c(q)==s][n]
ini=t('estaba')['start'];i2=t('no')['start']-.15;i3=t('pero')['start']-.12;luc=t('ya')['start']-.25;ocho=t('ocho')['end']
i4=ocho+.35;i4b=i4+3.0;and2=t('me')['start']-.2;neg=t('siguiente')['end']+.2;ton=t('era')['start']-.25;i6=t('repetido')['end']+.25
app=t('nadie',1)['start']-.15;enc=t('encuentras')['start'];card=t('crea')['start']-.12;i7=t('llevo')['start']-.3;i8=t('uno')['end']+.5;end=i8+3.6
APP=A+'/app/partidas-20-feb.png';scr=dict(src=APP,screen={'crop_y':[40,40]},band=True,cap_y=1450)
nom=lambda n,d,a,b:[dict(x=560,y=1180,bar=True,**{'from':a,'until':b},fade_out=True,lines=[[n,46,700],[d,36,400]])]
S=[dict(src=h+'01-andres.png',start=0,end=i2,z=[1.0,1.08],focus=[.3,.35],doc=nom('Andrés','Hándicap 22',.5,i2-.3)),
 dict(src=h+'01-andres.png',start=i2,end=i3,z=[1.3,1.34],pan=[[.38,.4],[.38,.4]]),
 dict(src=m+'02.png',start=i3,end=luc,z=[1.2,1.25],pan=[[.417,.583],[.43,.59]],sub_y=1480,doc=[dict(x=80,y=290,bar=True,**{'from':i3+.3},lines=[['Hoyo 7. 10:42 h',50,600],['Recreación de los hechos',36,400]])]),
 dict(src=h+'03-lucia.png',start=luc,end=i4,z=[1.0,1.07],focus=[.35,.36],doc=nom('Lucía','Testigo',luc+.3,i4-.3)),
 dict(src=m+'04.png',start=i4,end=i4b,z=[1.0,1.0],doc=[dict(x=80,y=280,**{'from':i4+.25},lines=[['Shank',80,700],['Golpe con el cuello del palo.',44,400],['La bola sale disparada a la derecha.',44,400]]),
  dict(x=80,y=540,**{'from':i4+1.5},lines=[['Puede pasarle a cualquiera.',44,600]])]),
 dict(src=m+'04b.png',start=i4b,end=and2,z=[1.0,1.0]),
 dict(src=h+'01-andres.png',start=and2,end=neg,z=[1.45,1.5],pan=[[.36,.36],[.36,.36]]),
 dict(src=m+'negro.png',start=neg,end=ton,z=[1.0,1.0],doc=[dict(y=880,align='center',**{'from':neg+.2},lines=[['El siguiente también',58,500],['fue un shank.',58,500]])]),
 dict(src=h+'05-toni.png',start=ton,end=i6,z=[1.0,1.07],focus=[.35,.36],doc=nom('Toni','Testigo',ton+.3,i6-.3)),
 dict(src=h+'06-repetimos.png',start=i6,end=app,z=[1.0,1.1],focus=[.5,.62],sub_y=1480),
 dict(scr,start=app,end=enc-.1,spot={'rect':[306,253,636,341],'from':app+.5,'ramp':.25,'zoom':1.0}),
 dict(scr,start=enc-.1,end=card,spot={'rect':[32,749,748,963],'from':enc-.1,'ramp':.25,'zoom':1.0}),
 dict(src='brand/end-card/end-card.png',start=card,end=i7,z=[1.0,1.0]),
 dict(src=m+'07.png',start=i7,end=i8,z=[1.0,1.04],focus=[.35,.35],doc=[dict(x=470,y=290,bar=True,**{'from':i7+.15},lines=[['Tres semanas',50,600],['después',50,600]])]),
 dict(src=m+'08.png',start=i8,end=end,z=[1.0,1.05],focus=[.5,.5],doc=[dict(x=80,y=300,**{'from':i8+1.1},lines=[['Andrés recayó',62,600],['ese mismo día.',62,600]])])]
def sub(a,b,txt): return [a['start']-.05,b['end']+.25,txt]
subs=[sub(t('estaba'),t('metros'),'Estaba a sesenta metros.'),sub(t('con'),t('justa'),'Con el lob wedge, la distancia justa.'),
 sub(t('no'),t('fácil'),'No hay golpe fácil.'),sub(t('pero'),t('range'),'Pero ese lo había clavado cientos de veces en el driving range.'),
 sub(t('ya'),t('bola'),'Ya estábamos diciendo «buena bola».'),sub(t('y'),t('ocho'),'Y salió hacia el tee del ocho.'),
 sub(t('me'),t('siguiente'),'Me dije: céntrate en el siguiente.'),sub(t('era'),t('él'),'Era la primera vez que jugábamos con él.'),
 sub(t('claro'),t('repetido'),'Claro que hemos repetido.'),sub(t('eso'),t('bandera'),'Eso sí: cuando coge el wedge, nadie mira a bandera.'),
 sub(t('llevo'),t('uno'),'Llevo tres semanas sin uno.')]
for a,b in zip(subs,subs[1:]): a[1]=min(a[1],b[0])
tl=dict(out=sys.argv[1],voiceover=A+'/voiceover.mp3',words=A+'/voiceover.words.json',duration=end,subs=subs,subs_style='doc',sub_y=1410,subs_off=[[app,i7]],no_captions=[[card,i7]],shots=S)
json.dump(tl,open(P+'/timeline.json','w'),ensure_ascii=False,indent=1)
print({k:round(v,2) for k,v in dict(i2=i2,i3=i3,luc=luc,i4=i4,i4b=i4b,and2=and2,neg=neg,ton=ton,i6=i6,app=app,card=card,i7=i7,i8=i8,end=end).items()})
subprocess.run([sys.executable,'tools/build_reel.py',P+'/timeline.json'],check=True)
