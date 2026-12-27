# narração dos vídeos: python narrar.py <pt|en> <voz> [vídeo...]   (Kokoro, voz de código aberto; KOKORO=pasta com model.onnx e voices.bin)
import sys,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from roteiro import V,FIM,FALA
D=os.path.dirname(os.path.abspath(__file__));K=os.environ['KOKORO'];lg,vz=sys.argv[1:3];li=0 if lg=='pt' else 1;alvo=sys.argv[3:] or list(V)
k=Kokoro(K+'/model.onnx',K+'/voices.bin');os.makedirs(f'{D}/txt/{lg}',exist_ok=True)
def diz(t,vel):
    a,sr=k.create(t,voice=vz,speed=vel,lang='pt-br' if li==0 else 'en-us');i=np.flatnonzero(np.abs(a)>.012)
    return (a[max(0,i[0]-480):i[-1]+1900],sr) if len(i) else (a,sr)
for v in alvo:
    c=V[v];ini=np.cumsum([0]+[x[2] for x in c['cor']]);tot=ini[-1]+FIM;L=FALA[v];out=np.zeros(int(tot*24000)+1,np.float32);fim=0
    for j,f in enumerate(L):
        q=max(ini[f[0]]+.06,fim+.05);lim=(ini[L[j+1][0]] if j+1<len(L) else tot-.2)-q
        a,sr=diz(f[1+li],1.08);d=len(a)/sr
        if d>lim:a,sr=diz(f[1+li],min(1.4,1.08*d/max(.3,lim)));d=len(a)/sr   # fala maior que o corte: acelera um pouco
        a=a/max(.05,np.sqrt(np.mean(a**2)))*.11;s=int(q*24000);a=a[:len(out)-s];out[s:s+len(a)]+=a;fim=q+d
        if d>lim+.25:print('  passou',v,round(d-lim,2),'s:',f[1+li])
    sf.write(f'{D}/txt/{lg}/{v}_voz.wav',np.clip(out,-1,1),24000);print(lg,vz,v,round(tot,1),'s; última fala termina em',round(fim,1))
