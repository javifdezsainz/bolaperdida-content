"""Monta el reel (tras voces.py y app/pantalla.py): python3 montar.py salida.mp4. Cuatro procesos en paralelo."""
import json,math,os,random,subprocess,sys
from multiprocessing import Pool
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
A=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(A+"/../../..");W,H,FPS=1080,1920,30
GR,LI,CR=(11,61,46),(200,242,90),(255,247,228)
V=json.load(open(A+"/voiceover.json"));F={r["k"]:r for r in V["frases"]};DUR=V["dur"]
def mid(a,b,q=.55):return F[a]["b"]+(F[b]["a"]-F[a]["b"])*q
T=dict(mano=F["j3"]["b"]+.3,dos=F["j2"]["a"]-.12,ver=mid("j2","j3"),oto=mid("j3","t3",.7),inv=mid("j4","j5"),alba=mid("t4","n1"),movil=F["n1"]["sub"][2][0]-.12,tres=F["t5"]["a"]-.75,jov=F["a1"]["b"]+.75,cierre=F["j6"]["b"]+.85)
h=A+"/hook/"
# inicio, imagen, zoom ini/fin, centro ini/fin (0-1), entrada (s de fundido en acuarela), partículas, hoyo
S=[(0,h+"01-tee.png",1.0,1.07,(.5,.5),(.5,.42),0,"petalo","HOYO 1"),
(T["dos"],h+"02-dos.png",1.0,1.04,(.5,.4),(.5,.36),0,"petalo",None),
(T["ver"],h+"03-verano.png",1.0,1.07,(.5,.5),(.45,.45),.9,"mota","HOYO 7"),
(T["oto"],h+"04-otono.png",1.07,1.0,(.5,.42),(.5,.5),.9,"hoja","HOYO 13"),
(T["inv"],h+"05-invierno.png",1.0,1.08,(.5,.5),(.46,.38),.9,"copo","HOYO 18"),
(T["alba"],h+"06-alba.png",1.0,1.07,(.5,.5),(.52,.42),.9,None,None),
(T["movil"],A+"/app/movil-app.png",1.0,1.06,(.5,1),(.5,1),.35,None,None),
(T["tres"],h+"08a-mayores.png",1.0,1.09,(.5,.5),(.45,.45),.7,"petalo",None),
(T["cierre"],h+"09-cierre.png",1.0,1.04,(.5,.5),(.5,.5),.8,"petalo",None)]
END=[s[0] for s in S[1:]]+[DUR]
_c={}
def img(p):
    if p not in _c:_c[p]=Image.open(p).convert("RGB")
    return _c[p]
def font(p,z):
    t="/tmp/"+p.replace("woff2","ttf")
    return ImageFont.truetype(t,z)
def fuentes():
    from fontTools.ttLib import TTFont
    for p in("barlow-condensed-700.woff2","barlow-condensed-800.woff2"):
        f=TTFont(R+"/brand/fonts/"+p);f.flavor=None;f.save("/tmp/"+p.replace("woff2","ttf"))
def ease(x):x=min(max(x,0),1);return x*x*(3-2*x)
def plano(i,t,src=None):
    a,p,z0,z1,c0,c1,fd,_,_=S[i];b=END[i]+(S[i+1][6] if i+1<len(S) else 0);q=min(max((t-a)/(b-a),0),1)
    z=z0+(z1-z0)*q;im=img(src or p);w,g=im.size
    bw=min(w,g*W/H)/z;bh=bw*H/W;x=(w-bw)*(c0[0]+(c1[0]-c0[0])*q);y=(g-bh)*(c0[1]+(c1[1]-c0[1])*q)
    return im.resize((W,H),Image.BICUBIC,box=(x,y,x+bw,y+bh))
rng=np.random.default_rng(3)
def _ruido():
    s=np.zeros((H//4,W//4))
    for z,k in((160,1),(60,.45),(18,.18)):
        n=Image.fromarray((rng.random((H//4//z+3,W//4//z+3))*255).astype("uint8")).resize((W//4,H//4),Image.BICUBIC);s+=np.asarray(n,float)/255*k
    s=np.argsort(np.argsort(s,axis=None)).reshape(s.shape)/s.size
    return s
NO=_ruido()
def aguada(a,b,q):
    """La imagen nueva entra como una mancha de acuarela que se extiende."""
    m=np.clip((q*1.35-NO)/.35,0,1);m=m*m*(3-2*m)
    return Image.composite(b,a,Image.fromarray((m*255).astype("uint8")).resize((W,H),Image.BICUBIC))
def sprite(tipo,s,ang,flip,al=255):
    k=3;n=int(s*k*1.6);im=Image.new("RGBA",(n,n),(0,0,0,0));d=ImageDraw.Draw(im);c=n/2;r=s*k/2
    if tipo=="petalo":
        pts=[]
        for j in range(40):
            u=j/39*math.pi*2;x=math.cos(u);y=math.sin(u)*.62*(1-.35*x)
            if x>.9:x-=.12*(1-abs(y)*4) if abs(y)<.25 else 0
            pts.append((c+x*r,c+y*r*flip))
        d.polygon(pts,fill=(253,222,228,al),outline=(214,140,156,al),width=k);d.line((c-r*.8,c,c+r*.2,c),fill=(236,176,190,al),width=k)
    elif tipo=="hoja":
        pts=[(c+math.cos(j/24*2*math.pi)*r,c+math.sin(j/24*2*math.pi)*r*.55*flip*(1.15 if j%3 else .8)) for j in range(24)]
        d.polygon(pts,fill=(240,178,44,al),outline=(150,92,24,al),width=k);d.line((c-r*1.25,c,c+r*.8,c),fill=(168,104,28,al),width=k)
    else:
        col=(255,246,205) if tipo=="mota" else (250,252,255);d.ellipse((c-r,c-r,c+r,c+r),fill=col+(int(al*.75),));im=im.filter(ImageFilter.GaussianBlur(k*(1.2 if tipo=="mota" else .9)))
    return im.rotate(ang,Image.BICUBIC).resize((n//k,n//k),Image.LANCZOS)
def particulas(f,tipo,t,sem,al):
    if not tipo or al<=0:return
    r=random.Random(sem);n=dict(petalo=9,hoja=9,mota=12,copo=16)[tipo]
    for _ in range(n):
        s=r.uniform(*dict(petalo=(20,38),hoja=(26,48),mota=(6,12),copo=(6,13))[tipo]);vy=r.uniform(*dict(petalo=(70,130),hoja=(90,160),mota=(-22,-8),copo=(35,70))[tipo]);vx=r.uniform(*dict(petalo=(30,80),hoja=(-60,10),mota=(-10,14),copo=(-12,12))[tipo])
        x0,y0,ph,w=r.uniform(0,W),r.uniform(0,H+200),r.uniform(0,6.28),r.uniform(1.1,2.2)
        x=(x0+vx*t+math.sin(ph+t*w)*28)%(W+120)-60;y=(y0+vy*t)%(H+200)-100
        o=sprite(tipo,s,(ph*57+t*w*45)%360,.45+.55*abs(math.cos(ph+t*w)),int(255*al))
        f.paste(o,(int(x-o.width/2),int(y-o.height/2)),o)
def rafaga(f,q):
    """Ráfaga de pétalos de izquierda a derecha; tapa el paso de mayores a jóvenes."""
    r=random.Random(11)
    for _ in range(340):
        s=r.uniform(34,120);d=r.uniform(-.24,.24);u=(q-.5+d)*2.5+.5
        x=-200+u*(W+400);y=r.uniform(330,1690)+math.sin(u*5+s)*70
        if -150<x<W+150:
            o=sprite("petalo",s,(s*9+u*420)%360,.5+.5*abs(math.cos(u*7+s)));f.paste(o,(int(x-o.width/2),int(y-o.height/2)),o)
def etiqueta(f,txt,al):
    if al<=0:return
    k=2;ft=font("barlow-condensed-800.woff2",76*k);w=int(ft.getlength(txt))+84*k;g=112*k;o=Image.new("RGBA",(w+40,g+40),(0,0,0,0));d=ImageDraw.Draw(o);r=random.Random(5);p=[]
    n=60
    for j in range(n):
        u=j/n*4;e=int(u);v=u-e;x,y=[(v,0),(1,v),(1-v,1),(0,1-v)][e];p.append((20+x*w+r.uniform(-4,4)*k,20+y*g+r.uniform(-3,3)*k))
    d.polygon(p,fill=CR+(238,));d.text((w/2+20,g/2+22),txt,font=ft,fill=GR+(255,),anchor="mm")
    o=o.resize((o.width//k,o.height//k),Image.LANCZOS);o.putalpha(o.getchannel("A").point(lambda v:int(v*al)));f.paste(o,((W-o.width)//2,270),o)
def subtitulo(f,txt,al,y=1420):
    ft=font("barlow-condensed-700.woff2",74);L=[];c=""
    for p in txt.split():
        n=(c+" "+p).strip()
        if ft.getlength(n)>940 and c:L.append(c);c=p
        else:c=n
    L.append(c)
    if len(L)==2:
        ws=txt.split();L=min(([" ".join(ws[:i])," ".join(ws[i:])] for i in range(1,len(ws))),key=lambda z:abs(ft.getlength(z[0])-ft.getlength(z[1])))
    o=Image.new("RGBA",(W,300),(0,0,0,0));d=ImageDraw.Draw(o)
    for i,l in enumerate(L):d.text((W/2,150+(i-(len(L)-1)/2)*84),l,font=ft,fill=(7,32,24,235),anchor="mm",stroke_width=9,stroke_fill=(7,32,24,235))
    o=o.filter(ImageFilter.GaussianBlur(5));d=ImageDraw.Draw(o)
    for i,l in enumerate(L):d.text((W/2,150+(i-(len(L)-1)/2)*84),l,font=ft,fill=CR+(255,),anchor="mm",stroke_width=4,stroke_fill=(7,45,34,255))
    o.putalpha(o.getchannel("A").point(lambda v:int(v*al)));f.paste(o,(0,y-150),o)
def cierre(f,t):
    """Logo completo en versión invertida (guía de estilo), botón y web, dentro de la zona segura."""
    k=2;o=Image.new("RGBA",(W*k,900*k),(0,0,0,0));d=ImageDraw.Draw(o)
    ft=font("barlow-condensed-800.woff2",110*k);txt="BOLA PERDIDA";tr=.04*110*k;w=sum(ft.getlength(c)+tr for c in txt)-tr;D=118*k;gp=26*k;x=(W*k-w-D-gp)/2;y=60*k;e=D/336
    d.ellipse((x,y,x+D,y+D),fill=GR)
    for cx,cy,r in((206,214,17),(270,186,17),(318,248,17),(232,280,17),(286,320,17),(182,300,13),(338,310,13),(240,346,13)):
        X,Y,Q=x+(cx-88)*e,y+(cy-88)*e,r*e;d.ellipse((X-Q,Y-Q,X+Q,Y+Q),fill=LI)
    x+=D+gp
    for c in txt:d.text((x,y+D/2),c,font=ft,fill=GR,anchor="lm");x+=ft.getlength(c)+tr
    b=font("barlow-condensed-800.woff2",78*k);w=b.getlength("CREA TU CUENTA GRATIS")+110*k;X=(W*k-w)/2;d.rounded_rectangle((X,290*k,X+w,430*k),36*k,fill=LI);d.text((W*k/2,361*k),"CREA TU CUENTA GRATIS",font=b,fill=GR,anchor="mm")
    d.text((W*k/2,540*k),"bolaperdida.es",font=font("barlow-condensed-800.woff2",112*k),fill=GR,anchor="mm")
    o=o.resize((W,900),Image.LANCZOS);al=ease((t-.75)/.6);o.putalpha(o.getchannel("A").point(lambda v:int(v*al)));f.paste(o,(0,int(560+14*(1-al))),o)
G0,G1=T["jov"]-.55,T["jov"]+.55
def cuadro(t):
    i=max(j for j,s in enumerate(S) if s[0]<=t);a,p,*_,fd,tp,hoyo=S[i]
    def base(j,t):
        if j==2 and os.path.exists(h+"03b-mano.png") and t>T["mano"]:
            # corte a un plano algo más cerrado: así no se ve que las bolsas y el paisaje cambian respecto a la 3
            q=(t-T["mano"])/(END[2]+.9-T["mano"]);im=img(h+"03b-mano.png");bw=730-26*q;bh=bw*H/W;x=112+13*q;y=345+14*q
            return im.resize((W,H),Image.BICUBIC,box=(x,y,x+bw,y+bh))
        if j!=7:return plano(j,t)
        q=ease((t-T["jov"]+.16)/.32)
        if q<=0:return plano(7,t)
        n=plano(7,t,h+"08b-jovenes.png");return n if q>=1 else Image.blend(plano(7,t),n,q)
    f=base(i,t);e=ease((t-a)/fd) if fd else 1
    if e<1:f=aguada(base(i-1,t),f,e)
    if i and e<1:particulas(f,S[i-1][7],t,i-1 if i>1 and S[i-2][7]!=S[i-1][7] else 4,1-e)
    particulas(f,tp,t,i if i and S[i-1][7]!=tp else 4,e)
    if G0<=t<=G1:rafaga(f,(t-G0)/(G1-G0))
    if hoyo:etiqueta(f,hoyo,min(ease((t-a-(.45 if i else -.3))/.4),ease((a+3.0-t)/.4)))
    if i==len(S)-1:cierre(f,t-a)
    for r in V["frases"]:
        for x,y,s in r["sub"]:
            if s and x-.05<=t<=y:subtitulo(f,s,min(1,(t-x+.05)/.12,(y-t)/.12),1495 if i==6 else 1420)
    return f
def tramo(a):
    k,n0,n1=a;o=f"/tmp/ce{k}.mp4";p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-threads","1","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
    for n in range(n0,n1):p.stdin.write(cuadro(n/FPS).tobytes())
    p.stdin.close();p.wait();return o
if __name__=="__main__":
    fuentes();print({k:round(v,2) for k,v in T.items()},round(DUR,2))
    if sys.argv[1]=="hoja":  # hoja de contactos: montar.py hoja t1 t2 …
        X=[cuadro(float(t)).resize((360,640),Image.LANCZOS) for t in sys.argv[2:]];c=6;o=Image.new("RGB",(360*c,640*math.ceil(len(X)/c)))
        for j,x in enumerate(X):o.paste(x,(j%c*360,j//c*640))
        o.save("/tmp/hoja.png");sys.exit()
    N=int(DUR*FPS);m=16;c=[round(N*j/m) for j in range(m+1)]
    with Pool(4) as P:L=P.map(tramo,[(j,c[j],c[j+1]) for j in range(m)],1)
    open("/tmp/ce.txt","w").write("\n".join(f"file '{x}'" for x in L))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","/tmp/ce.txt","-i",A+"/voiceover.mp3","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",sys.argv[1]],check=True)
