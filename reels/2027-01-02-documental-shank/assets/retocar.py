"""Retoques: franjas de los zapatos y marca de la bolsa (2), degradado oscuro arriba para los rótulos (2, 4, 4b, 7, 8), negro y captura con 20 de febrero."""
import os,cv2,numpy as np
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__));h=A+'/hook/';os.makedirs(h+'montaje',exist_ok=True);os.makedirs(A+'/app',exist_ok=True)
im=cv2.imread(h+'02-recreacion.png');m=np.zeros(im.shape[:2],np.uint8)
# cada franja se sustituye, fila a fila, por el cuero de sus dos lados
ho=im.copy()
for x0,y0,x1,y1,lean in [(286,1266,314,1288,9),(314,1240,338,1260,8)]:
    for y in range(y0,y1+1):
        k=(y1-y)/(y1-y0);a,b=int(x0+lean*k)-1,int(x1-5+lean*k)
        l,r=im[y,a-2:a+1].mean(0),im[y,b:b+3].mean(0)
        for x in range(a,b+1):
            q=(x-a)/(b-a);ho[y,x]=l*(1-q)+r*q
im=ho
cv2.circle(m,(180,973),9,255,-1)
out=cv2.inpaint(im,m,5,cv2.INPAINT_TELEA);cv2.imwrite('/tmp/02.png',out)
def grad(src,dst,k,fin):
    a=np.asarray(Image.open(src).convert('RGB')).astype(float);y=np.linspace(0,1,a.shape[0])
    g=1-k*np.clip(1-y/fin,0,1)**.6;Image.fromarray((a*g[:,None,None]).astype(np.uint8)).save(h+'montaje/'+dst)
grad('/tmp/02.png','02.png',.45,.5);grad(h+'04-testigos.png','04.png',.6,.42);grad(h+'04b-disimulando.png','04b.png',.6,.42)
grad(h+'07-tres-semanas.png','07.png',.5,.42);grad(h+'08-recaida.png','08.png',.55,.42)
Image.new('RGB',(1080,1920)).save(h+'montaje/negro.png')
a=Image.open('reels/2026-12-30-luz-hasta-el-15/assets/app/partidas-abiertas-23-ene.png').convert('RGB');b=Image.open('reels/2027-01-01-instrucciones-de-seguridad/assets/app/partidas.webp').convert('RGB')
t=b.crop((50,956,174,1078))  # ficha «20 FEB»
for y in (796,1035): a.paste(t,(50,y))
a.save(A+'/app/partidas-20-feb.png')
c=Image.open(h+'montaje/02.png').crop((240,1210,560,1330)).resize((1280,480));e=a.crop((0,720,780,1240));z=Image.new('RGB',(1280,1010));z.paste(c,(0,0));z.paste(e,(0,490));z.save('/tmp/r.png')
