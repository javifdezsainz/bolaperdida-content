"""Mezcla final: la música del owner sube 6 dB en las páginas de cómic (sin voz) y queda igual bajo el narrador; se corta el negro final.
  python3 mezcla_final.py EXPORT.mov V2.mp4 SALIDA.mov   (desde la raíz del repo)"""
import sys,subprocess,tempfile;sys.path.insert(0,"tools")
import duck_music as d,numpy as np
M,V,O=sys.argv[1:4];T=tempfile.mkdtemp();d.wav(M,T+"/m.wav",2);d.wav(V,T+"/v.wav",1)
mus,vo,lag=d.split(T+"/m.wav",T+"/v.wav");t=np.arange(len(mus))/d.SR
g=10**(np.interp(t,[22.1,22.7,28.75,29.15],[6,0,0,6])/20)
mus=mus*g[:,None];d.report(mus,vo,"final");d.wr(T+"/x.wav",mus+vo[:,None])
subprocess.run(["ffmpeg","-v","error","-y","-i",M,"-i",T+"/x.wav","-map","0:v","-map","1:a","-c:v","copy","-tag:v","hvc1","-af","alimiter=limit=0.89:level=false","-c:a","aac","-b:a","192k","-t","33.8","-movflags","+faststart",O],check=True)
