"""Monta el reel entero (sin música): tiempos, audio, páginas animadas, app y tarjeta final.
  python3 reels/2026-12-30-tres-minutos/assets/build.py tres-minutos-v1   (desde la raíz del repo)"""
import json,os,re,subprocess,sys,tempfile
import numpy as np
sys.path.insert(0,"tools")
from comic_page import Animator,turn
from PIL import Image
R="reels/2026-12-30-tres-minutos";A=f"{R}/assets";FPS=30;SR=44100;V=1.07;TURN=.35
# Por página: inicio, entrada de cada viñeta y de cada bocadillo (segundos)
P=[(1,0,[-1,2.0],[[.35],[2.5]]),
   (2,4.6,[-1,7.3],[[5.0,6.1],[]]),
   (3,9.0,[-1,13.0],[[9.4,10.9],[]]),
   (4,15.6,[-1,19.0],[[16.0,17.5],[19.6]])]
APP=22.0;NARR=22.3;TAKE="narrador-b"
def run(*c): return subprocess.run(c,capture_output=True,check=True)
def pcm(f,af): return np.frombuffer(run("ffmpeg","-v","error","-i",f,"-af",af,"-ac","1","-ar",str(SR),"-f","s16le","-").stdout,np.int16).astype(float)
def gain(f,target): return target-float(re.findall(r"I:\s+(-?[\d.]+) LUFS",run("ffmpeg","-hide_banner","-i",f,"-af","apad=whole_dur=3,ebur128","-f","null","-").stderr.decode())[-1])
f=f"{A}/vo-takes/{TAKE}.mp3";x=pcm(f,f"atempo={V},volume={gain(f,-16)}dB,alimiter=limit=0.89:level=false")
w=SR//100;on=[i for i in range(len(x)//w) if np.abs(x[i*w:(i+1)*w]).max()>500];a0=max(0,on[0]-4)*w;x=x[a0:(on[-1]+9)*w].copy();x[:441]*=np.linspace(0,1,441);x[-441:]*=np.linspace(1,0,441)
W=[{"word":q["word"],"start":round(NARR+q["start"]/V-a0/SR,3),"end":round(NARR+q["end"]/V-a0/SR,3)} for q in json.load(open(f[:-4]+".words.json"))]
t5=NARR+len(x)/SR+.25;P.append((5,t5,[-1],[[t5+1.0]]));total=round((t5+4.2)*FPS)/FPS
y=np.zeros(int(total*SR));i=int(NARR*SR);y[i:i+len(x)]+=x
def add(name,t,lufs):
    g=f"{A}/sfx/{name}.mp3";h=pcm(g,f"volume={gain(g,lufs)}dB,alimiter=limit=0.6:level=false");i=max(0,int(t*SR));n=min(len(h),len(y)-i);y[i:i+n]+=h[:n]
for p in P[1:]: add("hoja",p[1]-.05,-30)
add("hoja",APP-.05,-30);add("golpe",0,-27);add("grillos",13.2,-32)
vo=f"{A}/voiceover.mp3";subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(SR),"-ac","1","-i","-","-b:a","192k",vo],input=np.clip(y,-32767,32767).astype(np.int16).tobytes(),check=True)
json.dump(W,open(f"{A}/voiceover.words.json","w"),ensure_ascii=False,indent=1)
crea=next(q["start"] for q in W if "Crea" in q["word"])
tmp=tempfile.mkdtemp();shots=[];prev=None;fr=lambda t:round(t*FPS)/FPS
def frames(name,a,b,fn):
    d=f"{tmp}/{name}";os.makedirs(d);i0,i1=round(a*FPS),round(b*FPS)
    for i in range(i0,i1): fn(i/FPS).save(f"{d}/{i-i0:04d}.bmp")
    shots.append({"frames":d+"/%04d.bmp","start":i0/FPS,"end":i1/FPS})
pg=lambda n:json.load(open(f"{A}/page{n}.json"))
def page(k,end,prev):
    n,a,pa,ba=P[k];an=Animator(pg(n),pa,ba);get=an.frame
    if n==5:
        q=pg(5);q["panels"][0]["src"]=f"{A}/hook/p5-parpadeo-limpia.png";cl=Animator(q,pa,ba)
        get=lambda t:(cl if any(0<=t-a-s<.13 for s in(.65,2.3,2.6)) else an).frame(t)
    frames(f"p{n}",a,end,lambda t:turn(prev,get(t),(t-a)/TURN) if prev is not None and t-a<TURN else get(t))
    return get(end)
for k in range(4): prev=page(k,P[k+1][1] if k<3 else APP,prev)
app=f"{A}/app/partidas-abiertas-16-ene.png"
im=Image.open(app).convert("RGB");k=1080/im.width;ap=im.resize((1080,1920),Image.LANCZOS,box=(0,230,im.width,230+1920/k))
frames("turnapp",APP,APP+TURN,lambda t:turn(prev,ap,max(0,t-APP)/TURN))
shots.append({"src":app,"start":fr(APP+TURN),"end":fr(crea-.05),"screen":{"crop_y":[230,230]},"band":True,"spot":{"rect":[32,560,748,1206],"from":fr(APP+TURN),"ramp":.3,"zoom":1.0}})
card="brand/end-card/end-card.png";shots.append({"src":card,"start":fr(crea-.05),"end":fr(t5),"z":[1,1]})
page(4,total,Image.open(card).convert("RGB").resize((1080,1920)))
os.makedirs(f"{R}/output",exist_ok=True);o=f"{R}/output/{sys.argv[1]}.mp4"
json.dump({"out":o,"voiceover":vo,"words":f"{A}/voiceover.words.json","duration":total,"no_captions":[[0,fr(APP)],[fr(crea-.05),total]],"shots":shots},open(f"{tmp}/t.json","w"))
subprocess.run([sys.executable,"tools/build_reel.py",f"{tmp}/t.json"],check=True)
# build_reel normaliza toda la pista: se repone la mezcla original (voz ya a -16 LUFS)
run("ffmpeg","-v","error","-y","-i",o,"-i",vo,"-map","0:v","-map","1:a","-c:v","copy","-af",f"apad=whole_dur={total}","-t",str(total),"-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-movflags","+faststart",o+".tmp.mp4");os.replace(o+".tmp.mp4",o)
subprocess.run(["rm","-rf",tmp]);print(o,"app",APP,"crea",crea,"p5",round(t5,2),"total",total)
