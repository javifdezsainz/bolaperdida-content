"""Pantalla de la app repintada en acuarela, puesta en el móvil de la imagen 7 (a 2x)."""
import base64,os,random,subprocess,io
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));R=os.path.abspath(A+"/../../..")
X0,Y0,X1,Y1=210,168,730,1253;W,H=X1-X0,Y1-Y0;K=2
INV=os.path.exists(A+"/hook/05-invierno.png")
inv=A+("/hook/05-invierno.png" if INV else "/hook/provisionales/05-invierno-v1.png")
CARAS={"j":(305,500,82),"t":(628,550,82)}   # recortes de las caras en la imagen 5
def uri(im):
    b=io.BytesIO();im.save(b,"PNG");return "data:image/png;base64,"+base64.b64encode(b.getvalue()).decode()
im5=Image.open(inv).convert("RGB")
cara={k:uri(im5.crop((x-r,y-r,x+r,y+r)).resize((240,240),Image.LANCZOS)) for k,(x,y,r) in CARAS.items()}
valle=uri(Image.open(A+"/hook/01-tee.png").convert("RGB").crop((346,655,628,796)).resize((944,472),Image.LANCZOS))
def font(p): return "data:font/woff2;base64,"+base64.b64encode(open(R+"/brand/fonts/"+p,"rb").read()).decode()
emb=open(R+"/brand/logo/emblem.svg").read()
html=f"""<style>
@font-face{{font-family:B;src:url({font('barlow-condensed-800.woff2')})}}
@font-face{{font-family:I;src:url({font('inter-latin-wght.woff2')});font-weight:100 900}}
*{{box-sizing:border-box;margin:0}}body{{width:{W}px;height:{H}px;background:#f6ecd6;font-family:I;color:#0B2A20;overflow:hidden}}
.top{{background:#0B3D2E;height:104px;padding:38px 0 0 30px;display:flex;align-items:center;gap:14px;color:#fff;font:34px B;letter-spacing:.04em}}
.top svg{{width:46px;height:46px}}
h1{{font:54px/1 B;margin:28px 28px 16px;text-transform:uppercase}}
.f{{margin:0 24px;height:236px;border-radius:26px;background:url({valle}) center/cover}}
.d{{margin:18px 28px 0;font-size:29px;font-weight:700}} .s{{margin:4px 28px 0;font-size:24px;color:#3d5a4e;font-weight:500}}
h2{{font:36px/1 B;margin:34px 28px 14px;text-transform:uppercase}}
.p{{display:flex;align-items:center;gap:18px;margin:0 24px 14px;background:#fffaf0;border-radius:22px;padding:10px 16px;font-size:29px;font-weight:650;height:88px}}
.p i{{width:68px;height:68px;border-radius:50%;background-size:cover;flex:none}}
.v{{background:none;border:3px dashed #6d8a7c;color:#3d5a4e}} .v i{{border:3px dashed #6d8a7c;font:44px/58px I;text-align:center}}
.b{{position:absolute;left:24px;right:24px;bottom:34px;height:88px;border-radius:26px;background:#C8F25A;color:#0B3D2E;font-size:34px;font-weight:750;text-align:center;line-height:88px}}
</style><div class=top>{emb}BOLA PERDIDA</div><h1>Partida abierta</h1><div class=f></div>
<div class=d>Sábado · 9:00</div><div class=s>18 hoyos · Amistosa</div><h2>Jugadores (2/3)</h2>
<div class=p><i style="background-image:url({cara['j']})"></i>Julián</div><div class=p><i style="background-image:url({cara['t']})"></i>Tomás</div>
<div class="p v"><i>+</i>Falta uno</div><div class=b>Unirme</div>"""
open("/tmp/app.html","w").write("<!doctype html><meta charset=utf-8>"+html)
subprocess.run(["/opt/pw-browsers/chromium","--headless","--no-sandbox","--hide-scrollbars",f"--window-size={W},{H}",f"--force-device-scale-factor={K*2}","--virtual-time-budget=1000","--screenshot=/tmp/app.png","file:///tmp/app.html"],check=True,capture_output=True,timeout=50)
s=Image.open("/tmp/app.png").convert("RGB")
w,h=W*K,H*K;rng=np.random.default_rng(7)
def ruido(z,amp):
    n=Image.fromarray((rng.random((h//z+2,w//z+2))*255).astype("uint8")).resize((w,h),Image.BICUBIC)
    a=np.asarray(n,float)/255-.5;return a*amp
a=np.asarray(s.resize((w,h),Image.LANCZOS),float)
# borde de pincel: desplaza cada píxel con ruido suave
yy,xx=np.mgrid[0:h,0:w];dx=ruido(40,4.5);dy=ruido(40,4.5);dx[:100*K]=dy[:100*K]=0  # la cabecera con el logo no se deforma
a=a[np.clip(yy+dy,0,h-1).round().astype(int),np.clip(xx+dx,0,w-1).round().astype(int)]
# aguada: manchas de pigmento y borde más oscuro donde acaba el color
lum=Image.fromarray(a.mean(2).astype("uint8"));e=np.asarray(lum,float)-np.asarray(lum.filter(ImageFilter.GaussianBlur(9)),float)
m=1+ruido(260,.09)+ruido(90,.05)+ruido(3,.07)+np.clip(e,-30,0)/300
a=a*m[...,None]
base=Image.open(A+"/hook/07-movil.png").convert("RGB");big=base.resize((base.width*K,base.height*K),Image.LANCZOS)
papel=np.asarray(big.crop((X0*K,Y0*K,X1*K,Y1*K)),float)
a=a*np.array([1,.965,.90])*np.clip(papel/papel[h//2-300:h//2+300,300:w-300].mean((0,1)),.9,1.08)
sc=Image.fromarray(np.clip(a,0,255).astype("uint8"))
# máscara = zona crema real del dibujo, para respetar las esquinas
g=np.asarray(big,float);msk=(g.sum(2)>600);mm=np.zeros(msk.shape,"uint8");mm[Y0*K:Y1*K,X0*K:X1*K]=msk[Y0*K:Y1*K,X0*K:X1*K]*255
M=Image.fromarray(mm).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
lay=big.copy();lay.paste(sc,(X0*K,Y0*K));big.paste(lay,(0,0),M)
big.save(A+"/app/movil-app.png");big.resize((941,1672),Image.LANCZOS).save("/tmp/movil.png")
