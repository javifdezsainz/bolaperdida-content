"""Dibuja las páginas animadas según marks.json, escribe timeline.json y monta el reel.
  python3 reels/2026-12-23-la-funda-del-driver/assets/build_comic.py NOMBRE_SALIDA   (desde la raíz del repo)"""
import json,os,sys,subprocess,tempfile
sys.path.insert(0,"tools")
from comic_page import Animator,turn
from PIL import Image
R="reels/2026-12-23-la-funda-del-driver";A=f"{R}/assets";FPS=30
m=json.load(open(f"{A}/marks.json"))
W=json.load(open(f"{A}/voiceover.words.json"));crea=next(w["start"] for w in W if "Crea" in w["word"]);fin=m["total"]
TURN=.35
tapp=m["app"];P=m["pages"];t5=P[-1]["start"];ends=[p["start"] for p in P[1:-1]]+[tapp,fin]
pages=[(p["page"],p["start"],e,p["panels"],p["balloons"]) for p,e in zip(P,ends)]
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
for n,a,b,_,_ in pages[:-1]: prev=page(n,a,b,prev)
im=Image.open(app).convert("RGB");k=1080/im.width;ap=im.resize((1080,1920),Image.LANCZOS,box=(0,230,im.width,230+1920/k))
frames("turnapp",tapp,tapp+TURN,lambda t:turn(prev,ap,max(0,t-tapp)/TURN))
f=lambda t:round(t*FPS)/FPS
shots.append({"src":app,"start":f(tapp+TURN),"end":f(crea-.05),"screen":{"crop_y":[230,230]},"band":True,"spot":{"rect":[32,560,748,1206],"from":f(tapp+TURN),"ramp":.3,"zoom":1.0}})
shots.append({"src":"brand/end-card/end-card.png","start":f(crea-.05),"end":f(t5),"z":[1,1]})
page(5,t5,fin,Image.open("brand/end-card/end-card.png").convert("RGB").resize((1080,1920)))
os.makedirs(f"{R}/output",exist_ok=True)
tl={"out":f"{R}/output/{sys.argv[1]}.mp4","voiceover":f"{A}/voiceover.mp3","words":f"{A}/voiceover.words.json","duration":f(fin),"no_captions":[[0,f(tapp)],[f(crea-.05),f(fin)]],"shots":shots}
json.dump(tl,open(f"{tmp}/timeline.json","w"),indent=1)
subprocess.run([sys.executable,"tools/build_reel.py",f"{tmp}/timeline.json"],check=True)
# build_reel normaliza toda la pista y sube los efectos en los tramos sin voz: se pone la mezcla original (voz ya a -16 LUFS)
o=tl["out"];subprocess.run(["ffmpeg","-v","error","-y","-i",o,"-i",tl["voiceover"],"-map","0:v","-map","1:a","-c:v","copy","-af",f"apad=whole_dur={fin}","-t",str(tl["duration"]),"-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-movflags","+faststart",o+".tmp.mp4"],check=True);os.replace(o+".tmp.mp4",o)
subprocess.run(["rm","-rf",tmp]);print(tl["out"],fin)
