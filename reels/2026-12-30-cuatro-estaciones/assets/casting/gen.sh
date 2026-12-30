g(){ python3 ../../../../tools/tts.py "$2" "$1" --voice "$3" || echo FAIL $1; }
N='[warm, tender, slowly] Hay partidas que duran toda la vida. [pause] Y todas empiezan… con alguien que aún no conoces.'
MO=D7dkYvH17OKLgp4SLulf; AL=BsKnJiNFINLoFHTDzR0f; JU=7qXldmK3yFlWBHejdkpP; LU=GojDwihhnL1f7RrBuXsJ; RA=orF2qy9215xjwqqxqsWW; GA=nMvZRihyU408YNgNXHuX
DA=7QQzpAyzlKTVrRzQJmTE; AN=9iaRiYAiGlZImkI1Ruyh; BE=jadd0g0NRgNgE8nt4ofn; CA=QgCtSwnXVKRyDKcdnGOE; RO=vLKc7bavj1pLAULAyi3r; PE=VS8EG6AwAt596OVil44L; TO=iQXWnPwmu2KxbSS9c8R6
g n1 "$N" $MO; g n2 "$N" $AL; g n3 "$N" $LU; g n4 "$N" $RA
T1='[shy, soft] ¿Vienes solo?'; T2='[relieved, soft] También.'; J1='[shy, soft] Sí. ¿Y tú?'; J2='[smiling, warm] Pues ya somos dos.'
g y1a "$T1" $AN; g y1b "$J1" $BE; g y1c "$T2" $AN; g y1d "$J2" $BE
g y2a "$T1" $CA; g y2b "$J1" $DA; g y2c "$T2" $CA; g y2d "$J2" $DA
O1='[warm, calm] ¿El sábado que viene?'; O2='[smiling, tender, slowly] El sábado que viene.'
g o1a "$O1" $JU; g o1b "$O2" $AL
g o2a "$O1" $GA; g o2b "$O2" $LU
g m1 '[moved, quiet, smiling] Voy a ser padre. [pause] Eres el primero que lo sabe.' $RO
g m2a '[sad, low, tired] Hoy no tengo ganas de hablar.' $PE; g m2b '[gentle, warm] Pues jugamos callados.' $RO
