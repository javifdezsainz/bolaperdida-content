"""Une las tomas a -16 LUFS con pausas exactas → voiceover.mp3 y voiceover.json (inicio y fin de cada frase)."""
import subprocess,re,os,json,array
A=os.path.dirname(os.path.abspath(__file__));SR=44100
INI=.7
# clave, toma, pausa después, subtítulo
L=[("t1","y1a",.30,"¿Vienes solo?"),("j1","dj1b",.35,"Sí. ¿Y tú?"),("t2","yub",.35,"Yo también."),("j2","dj2b",1.6,"Pues ya somos dos."),
("j3","vpb",.75,"Voy a ser padre."),("t6","en2",1.9,"Enhorabuena, amigo."),
("t3","lt1",0.95,"Hoy no tengo ganas de hablar."),("j4","m2b",1.7,"Pues jugamos callados."),
("j5","rob",.9,"¿El sábado que viene?"),("t4","lj5b",1.45,"El sábado que viene."),
("n1","mxa",1.75,["A los amigos de toda la vida","también hubo que conocerlos un día."]),
("t5","lvb",.35,"¿Vienes sola?"),("a1","lsb",1.5,"Sí, vengo sola."),("j6","dj6b",1.3,"Pues ya somos tres."),("n2","c1b",1.05,["El sábado que viene, no juegues solo.",""])]
if __name__=="__main__":
    out=array.array('h',[0]*int(INI*SR));R=[]
    for k,n,gap,sub in L:
        f=f"{A}/vo-takes/{n}.mp3"
        e=subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af","apad=whole_dur=3,ebur128","-f","null","-"],capture_output=True,text=True).stderr
        g=-16-float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1])
        x=array.array('h',subprocess.run(["ffmpeg","-v","error","-i",f,"-af",f"volume={g}dB,alimiter=limit=0.89:level=false","-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True,check=True).stdout)
        w=SR//100;lv=[max(map(abs,x[i:i+w]),default=0) for i in range(0,len(x),w)];on=[i for i,v in enumerate(lv) if v>600]
        a=max(0,on[0]-4)*w;b=min(len(x),(on[-1]+12)*w);x=x[a:b]
        # recorta silencios internos de más de 0,6 s
        q=[v<350 for v in lv[a//w:b//w]]+[False];i=None;cut=[]
        for j,v in enumerate(q):
            if v and i is None:i=j
            if not v and i is not None:
                if j-i>45:cut.append((i*w+22*w,j*w-22*w))
                i=None
        y=array.array('h');p=0
        for c,d in cut:y.extend(x[p:c]);p=d
        y.extend(x[p:]);x=y
        for m in range(441):x[m]=x[m]*m//441;x[-1-m]=x[-1-m]*m//441
        ws=json.load(open(f"{A}/vo-takes/{n}.words.json"));t=len(out)/SR
        def m(s):
            z=s*SR-a;return t+(z-sum(min(max(z-c,0),d-c) for c,d in cut))/SR
        r=dict(k=k,a=round(t,3),b=round(t+len(x)/SR,3),sub=[])
        if isinstance(sub,str):r["sub"]=[[r["a"],r["b"]+.25,sub]]
        elif sub:
            c=0;st=[]
            for q in sub:st.append(m(ws[c]["start"]));c+=len(q.split())
            st[0]=r["a"];st.append(r["b"]+.32)
            r["sub"]=[[st[i],st[i+1]-.07,q] for i,q in enumerate(sub)]
        R.append(r);print(k,n,r["a"],r["b"],f"{g:+.1f} dB",[z for z in r["sub"]][1:],ws[0]["start"],on[0]/100,on[-1]/100)
        out.extend(x);out.extend([0]*int(gap*SR))
    subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(SR),"-ac","1","-i","-","-b:a","192k",A+"/voiceover.mp3"],input=out.tobytes(),check=True)
    json.dump(dict(dur=len(out)/SR,frases=R),open(A+"/voiceover.json","w"),ensure_ascii=False,indent=1);print("total",round(len(out)/SR,2))
