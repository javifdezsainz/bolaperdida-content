"""Une las tomas y los efectos -> voiceover.mp3, voiceover.words.json y marks.json (inicio/fin de cada toma).
Si faltan tomas, usa duraciones estimadas y silencio (animática): python3 stitch_vo.py --estimate"""
import json,subprocess,re,os,sys
import numpy as np
A=os.path.dirname(os.path.abspath(__file__));SR=44100
# (toma, pausa después, duración estimada). Las pausas incluyen entradas de viñeta y pasos de hoja (build_comic.py)
T=[("01-el",.2,1.0),("02-mulligan-b",.75,1.3),("03-ella",.2,.9),("04-pareja",.9,1.4),("05-el",.25,.6),("06-mulligan",.75,1.9),
("07-el",.3,1.1),("08-mulligan",.85,1.3),("09-el",.25,1.1),("10-mulligan",.75,1.2),("11-mulligan",.25,1.4),("12-el",.25,.6),
("13-mulligan",.8,2.0),("14-narrador",2.0,6.4),("15-mulligan",1.3,1.8)]
SFX_DB=-26
def pcm(f,af="anull"):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af",af,"-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True,check=True).stdout,np.int16).astype(float)
def cortes(x,mx=.28):
    """Tramos (ini,fin) que se quitan del centro de cada silencio interno más largo que mx."""
    w=SR//100;q=[np.abs(x[i:i+w]).max()<350 for i in range(0,len(x),w)]+[False];r=[];i=None
    for k,v in enumerate(q):
        if v and i is None: i=k
        if not v and i is not None:
            if (k-i)/100>mx+.03: h=int(mx*SR/2);r.append((i*w+h,k*w-h))
            i=None
    return r
def gain(f,target):
    e=subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af","apad=whole_dur=3,ebur128","-f","null","-"],capture_output=True,text=True).stderr
    return target-float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1])
est="--estimate" in sys.argv
out=[np.zeros(int(.35*SR))];marks={};words=[]
for n,gap,d in T:
    t=sum(map(len,out))/SR;f=f"{A}/vo-takes/{n}.mp3"
    if est: x=np.zeros(int(d*SR))
    else:
        v=1.07 if "narrador" in n else 1
        x=pcm(f,f"atempo={v},volume={gain(f,-16)}dB,alimiter=limit=0.89:level=false")
        w=SR//100;on=[i for i in range(len(x)//w) if np.abs(x[i*w:(i+1)*w]).max()>500];a=max(0,on[0]-4)*w;b=min(len(x),(on[-1]+9)*w)
        x=x[a:b].copy();x[:441]*=np.linspace(0,1,441);x[-441:]*=np.linspace(1,0,441)
        cs=cortes(x);x=np.concatenate([x[i:j] for i,j in zip([0]+[c[1] for c in cs],[c[0] for c in cs]+[len(x)])]);L=len(x)/SR
        def at(sec):
            z=sec/v*SR-a;return (z-sum(min(max(z-c,0),d_-c) for c,d_ in cs))/SR
        for q in json.load(open(f"{A}/vo-takes/{n}.words.json")):
            words.append({"word":q["word"],"start":round(t+max(0,at(q["start"])),3),"end":round(t+min(L,at(q["end"])),3)})
    marks[n]=[round(t,3),round(t+len(x)/SR,3)];out+=[x,np.zeros(int(gap*SR))]
    print(n,marks[n])
if est:
    s,e=marks["14-narrador"];ws="En Bola Perdida encuentras partidas con gente de tu nivel. ¡Crea tu cuenta gratis en bolaperdida punto es!".split()
    words=[{"word":w,"start":round(s+(e-s)*i/len(ws),3),"end":round(s+(e-s)*(i+1)/len(ws),3)} for i,w in enumerate(ws)]
y=np.concatenate(out)
def fx(name,t,db=SFX_DB):
    f=f"{A}/sfx/{name}.mp3"
    if est or not os.path.exists(f): return
    x=pcm(f,f"volume={gain(f,db)}dB");i=int(t*SR);n=min(len(x),len(y)-i);x=x[:n].copy();k=min(n,SR//4);x[-k:]*=np.linspace(1,0,k);y[i:i+n]+=x
for n in ("04-pareja","08-mulligan","13-mulligan"): fx("hoja",marks[n][1]+.35)
fx("risas",marks["14-narrador"][1]+.35,-20)
marks["total"]=round(len(y)/SR,3)
subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(SR),"-ac","1","-i","-","-b:a","192k",f"{A}/voiceover.mp3"],input=np.clip(y,-32767,32767).astype(np.int16).tobytes(),check=True)
json.dump(words,open(f"{A}/voiceover.words.json","w"),ensure_ascii=False,indent=1);json.dump(marks,open(f"{A}/marks.json","w"),indent=1);print("total",marks["total"])
