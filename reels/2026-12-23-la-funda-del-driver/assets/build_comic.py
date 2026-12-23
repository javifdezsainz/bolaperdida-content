"""Dibuja las páginas animadas según marks.json, escribe timeline.json y monta el reel.
  python3 reels/2026-12-23-la-funda-del-driver/assets/build_comic.py NOMBRE_SALIDA   (desde la raíz del repo)"""
import json,os,sys,subprocess,tempfile
sys.path.insert(0,"tools")
from comic_page import Animator,turn
from PIL import Image
R="reels/2026-12-23-la-funda-del-driver";A=f"{R}/assets";FPS=30
m=json.load(open(f"{A}/marks.json"));s=lambda n:next(v for k,v in m.items() if k.startswith(n+"-"))[0]-.06;e=lambda n:next(v for k,v in m.items() if k.startswith(n+"-"))[1]
W=json.load(open(f"{A}/voiceover.words.json"));crea=next(w["start"] for w in W if "Crea" in w["word"]);fin=m["total"]
TURN=.35
t2,t3,tapp,t4=e("04")+.45,e("08")+.4,e("13")+.35,e("14")+.2
pages=[(1,0,t2,[-1,e("02")+.2],[[s("01"),s("02")],[s("03"),s("04")]]),
 (2,t2,t3,[-1,e("06")+.25],[[s("05"),s("06")],[s("07"),s("08")]]),
 (3,t3,tapp,[-1,e("10")+.25],[[s("09"),s("10")],[s("11"),s("12"),s("13")]]),
 (4,t4,fin,[-1,t4+1.4],[[],[s("15")]])]
tmp=tempfile.mkdtemp();shots=[];prev=None
app=f"{A}/app/partidas-abiertas.png"
def frames(name,a,b,fn):
    d=f"{tmp}/{name}";os.makedirs(d);i0,i1=round(a*FPS),round(b*FPS)
    for i in range(i0,i1): fn(i/FPS).save(f"{d}/{i-i0:04d}.bmp")
    shots.append({"frames":d+"/%04d.bmp","start":i0/FPS,"end":i1/FPS})
an={p[0]:Animator(json.load(open(f"{A}/page{p[0]}.json")),p[3],p[4]) for p in pages}
def page(n,a,b,prev):
    frames(f"p{n}",a,b,lambda t:turn(prev,an[n].frame(t),(t-a)/TURN) if prev is not None and t-a<TURN else an[n].frame(t))
    return an[n].frame(b)
for n,a,b,_,_ in pages[:3]: prev=page(n,a,b,prev)
im=Image.open(app).convert("RGB");k=1080/im.width;ap=im.resize((1080,1920),Image.LANCZOS,box=(0,230,im.width,230+1920/k))
frames("turnapp",tapp,tapp+TURN,lambda t:turn(prev,ap,max(0,t-tapp)/TURN))
f=lambda t:round(t*FPS)/FPS
shots.append({"src":app,"start":f(tapp+TURN),"end":f(crea-.05),"screen":{"crop_y":[230,230]},"band":True,"spot":{"rect":[32,560,748,1206],"from":f(tapp+TURN),"ramp":.3,"zoom":1.0}})
shots.append({"src":"brand/end-card/end-card.png","start":f(crea-.05),"end":f(t4),"z":[1,1]})
page(4,t4,fin,Image.open("brand/end-card/end-card.png").convert("RGB").resize((1080,1920)))
os.makedirs(f"{R}/output",exist_ok=True)
tl={"out":f"{R}/output/{sys.argv[1]}.mp4","voiceover":f"{A}/voiceover.mp3","words":f"{A}/voiceover.words.json","duration":f(fin),"no_captions":[[0,f(tapp)],[f(crea-.05),f(fin)]],"shots":shots}
json.dump(tl,open(f"{tmp}/timeline.json","w"),indent=1)
subprocess.run([sys.executable,"tools/build_reel.py",f"{tmp}/timeline.json"],check=True)
subprocess.run(["rm","-rf",tmp]);print({"p2":t2,"p3":t3,"app":tapp,"end":crea,"p4":t4,"fin":fin})
