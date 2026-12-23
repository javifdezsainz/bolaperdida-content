"""v2: solo habla el narrador (app y tarjeta final); el resto es lectura. Define los tiempos y escribe
voiceover.mp3, voiceover.words.json y marks.json."""
import json,subprocess,re,os
import numpy as np
A=os.path.dirname(os.path.abspath(__file__));SR=44100;V=1.07
# Por página: inicio, entrada de cada viñeta y de cada bocadillo (segundos)
P=[dict(page=1,start=0,panels=[-1,2.9],balloons=[[.15,1.4],[3.6,4.8]]),
 dict(page=2,start=6.7,panels=[-1,8.5],balloons=[[7.2],[9.1]]),
 dict(page=3,start=11.0,panels=[-1,14.1],balloons=[[11.5,12.7],[14.6,15.8]]),
 dict(page=4,start=17.6,panels=[-1],balloons=[[18.4,20.2]])]
APP=22.4;NARR=22.75
def pcm(f,af): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af",af,"-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True,check=True).stdout,np.int16).astype(float)
def gain(f,target):
    e=subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af","apad=whole_dur=3,ebur128","-f","null","-"],capture_output=True,text=True).stderr
    return target-float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1])
f=f"{A}/vo-takes/14-narrador.mp3";x=pcm(f,f"atempo={V},volume={gain(f,-16)}dB,alimiter=limit=0.89:level=false")
w=SR//100;on=[i for i in range(len(x)//w) if np.abs(x[i*w:(i+1)*w]).max()>500];a=max(0,on[0]-4)*w;x=x[a:(on[-1]+9)*w].copy();x[:441]*=np.linspace(0,1,441);x[-441:]*=np.linspace(1,0,441)
end=NARR+len(x)/SR;t5=end+.25
P.append(dict(page=5,start=t5,panels=[-1,t5+1.5],balloons=[[],[t5+2.2]]));total=t5+4.8
y=np.zeros(int(total*SR));i=int(NARR*SR);y[i:i+len(x)]+=x
g=f"{A}/sfx/hoja.mp3";h=pcm(g,f"volume={gain(g,-30)}dB")
for t in [p["start"] for p in P[1:]]+[APP]:
    i=int((t-.05)*SR);n=min(len(h),len(y)-i);y[i:i+n]+=h[:n]
words=[{"word":q["word"],"start":round(NARR+q["start"]/V-a/SR,3),"end":round(NARR+q["end"]/V-a/SR,3)} for q in json.load(open(f[:-4]+".words.json"))]
subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(SR),"-ac","1","-i","-","-b:a","192k",f"{A}/voiceover.mp3"],input=np.clip(y,-32767,32767).astype(np.int16).tobytes(),check=True)
json.dump(words,open(f"{A}/voiceover.words.json","w"),ensure_ascii=False,indent=1)
json.dump(dict(pages=P,app=APP,total=round(total,3)),open(f"{A}/marks.json","w"),indent=1);print("narrador",NARR,round(end,2),"total",round(total,2))
