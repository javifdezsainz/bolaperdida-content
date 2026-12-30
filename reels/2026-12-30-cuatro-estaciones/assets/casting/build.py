"""Vídeo de casting: una ficha con rótulo por opción y sus tomas (nivel igualado a -16 LUFS)."""
import subprocess,re
from PIL import Image,ImageDraw,ImageFont
import glob,os
R="/home/user/bolaperdida-content/";SR=44100
F=[R+"brand/fonts/barlow-condensed-700.ttf"]

S=[("NARRADOR 1","Martin Osborne, el de siempre, más suave",["n1"]),("NARRADOR 2","Alejandro, abuelo que cuenta cuentos",["n2"]),("NARRADOR 3","Luis, maduro y cálido",["n3"]),("NARRADOR 4","Rafael, más teatral",["n4"]),
("JÓVENES A","Tomás: Antonio · Julián: Bernat",["y1a","y1b","y1c","y1d"]),("JÓVENES B","Tomás: Carlos · Julián: Dani",["y2a","y2b","y2c","y2d"]),
("40 Y 58 AÑOS","Julián: Rodrigo · Tomás: Pepe Joker",["m1","m2a","m2b"]),
("MAYORES A","Tomás: Julio · Julián: Alejandro",["o1a","o1b"]),("MAYORES B","Tomás: Gaspar · Julián: Luis",["o2a","o2b"])]
def pcm(n):
    e=subprocess.run(["ffmpeg","-hide_banner","-i",n+".mp3","-af","apad=whole_dur=3,ebur128","-f","null","-"],capture_output=True,text=True).stderr
    g=-16-float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1])
    return subprocess.run(["ffmpeg","-v","error","-i",n+".mp3","-af",f"volume={g}dB,alimiter=limit=0.89:level=false","-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True,check=True).stdout
def font(z): return ImageFont.truetype(F[0],z) if F else ImageFont.load_default(z)
os.makedirs("/tmp/cast",exist_ok=True);L=[];t=0
for i,(a,b,tk) in enumerate(S):
    au=bytes(2*int(.7*SR))+b"".join(pcm(k)+bytes(2*int(.25*SR)) for k in tk)+bytes(2*int(.5*SR))
    im=Image.new("RGB",(1080,1080),"#0B3D2E");d=ImageDraw.Draw(im)
    d.text((540,480),a,font=font(130),fill="#C8F25A",anchor="mm");d.text((540,620),b,font=font(50),fill="white",anchor="mm")
    im.save(f"/tmp/cast/{i}.png");open(f"/tmp/cast/{i}.raw","wb").write(au)
    subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","30","-i",f"/tmp/cast/{i}.png","-f","s16le","-ar",str(SR),"-ac","1","-i",f"/tmp/cast/{i}.raw","-shortest","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k",f"/tmp/cast/{i}.mp4"],check=True)
    L.append(f"file '/tmp/cast/{i}.mp4'");print(a,round(t,1));t+=len(au)/2/SR
open("/tmp/cast/l.txt","w").write("\n".join(L))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","/tmp/cast/l.txt","-c:v","copy","-c:a","aac","-b:a","192k","casting-voces.mp4"],check=True)
