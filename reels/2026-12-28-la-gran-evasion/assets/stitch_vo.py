"""Une las tomas: cada una a -16 LUFS, silencios de cola recortados y pausas exactas (sample a sample)."""
import json,subprocess,re,os,array
A=os.path.dirname(os.path.abspath(__file__));SR=44100
# (toma, pausa después, silencio interno máximo)
TAKES=[("01-narrador-a",.3,.5),("02-raul-a",.5,.3),("03-ines-a",.3,.3),("04-raul-a",.5,.3),("05-narrador-a",.9,.5),("06-ines-a",1.0,.3),("07-raul-a",2.2,.3),("08-narrador-b",1.655,.25),("09-narrador-c",0.405,.2),("10-narrador-b",1.9,.7)]
SUSURROS=("02","03","04")  # susurros: 2 dB por debajo para que sigan sonando a susurro
def cortes(x,mx):
    """Tramos (ini,fin) que se quitan del centro de cada silencio más largo que mx."""
    w=SR//100;q=[max(map(abs,x[i:i+w]),default=0)<250 for i in range(0,len(x),w)]+[False];r=[];i=None
    for k,v in enumerate(q):
        if v and i is None: i=k
        if not v and i is not None:
            if (k-i)/100>mx+.03:
                h=int(mx*SR/2);r.append((i*w+h,k*w-h))
            i=None
    return r
def pcm(f,af=None):
    return array.array('h',subprocess.run(["ffmpeg","-v","error","-i",f]+(["-af",af] if af else [])+["-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True,check=True).stdout)
out=array.array('h');words=[]
for n,gap,mx in TAKES:
    f=f"{A}/vo-takes/{n}.mp3"
    e=subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af","apad=whole_dur=3,ebur128","-f","null","-"],capture_output=True,text=True).stderr
    g=(-18 if n[:2] in SUSURROS else -16)-float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1])
    v=1.07 if "narrador" in n else 1  # narrador un poco más ágil
    x=pcm(f,f"atempo={v},volume={g}dB,alimiter=limit=0.89:level=false")
    w=SR//100;lv=[max(map(abs,x[i:i+w]),default=0) for i in range(0,len(x),w)];on=[i for i,v in enumerate(lv) if v>500]
    a=max(0,on[0]-4)*w;b=min(len(x),(on[-1]+9)*w);x=x[a:b]
    cs=cortes(x,mx);y=array.array('h');p0=0
    for c,d in cs: y.extend(x[p0:c]);p0=d
    y.extend(x[p0:]);x=y
    def m(sec):
        z=sec*SR-a;return (z-sum(min(max(z-c,0),d-c) for c,d in cs))/SR
    for k in range(441): x[k]=x[k]*k//441; x[-1-k]=x[-1-k]*k//441
    t=len(out)/SR
    ws=json.load(open(f"{A}/vo-takes/{n}.words.json"))
    for q in ws: words.append({"word":q["word"],"start":round(max(t,t+m(q["start"]/v)),3),"end":round(min(t+len(x)/SR,t+m(q["end"]/v)),3)})
    print(f"{n}: {t:.2f}-{t+len(x)/SR:.2f} gain {g:+.1f} onset {on[0]/100:.2f}/{ws[0]['start']:.2f}")
    out.extend(x);out.extend([0]*int(gap*SR))
subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(SR),"-ac","1","-i","-","-b:a","192k",f"{A}/voiceover.mp3"],input=out.tobytes(),check=True)
json.dump(words,open(f"{A}/voiceover.words.json","w"),ensure_ascii=False,indent=1);print(f"total {len(out)/SR:.1f}s")
