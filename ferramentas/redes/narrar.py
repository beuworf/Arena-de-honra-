# narração dos vídeos: python narrar.py <pt|en> <voz> [vídeo...]   (voz 'dono' = falas do clonar.py na pasta FALAS; outra = Kokoro, voz de código aberto, KOKORO=pasta com model.onnx e voices.bin)
import sys,os,hashlib,subprocess as sp,numpy as np,soundfile as sf
from roteiro import V,FIM,FALA
D=os.path.dirname(os.path.abspath(__file__));lg,vz=sys.argv[1:3];li=0 if lg=='pt' else 1;alvo=sys.argv[3:] or list(V)
dono=vz=='dono'
if not dono:from kokoro_onnx import Kokoro;K=os.environ['KOKORO'];k=Kokoro(K+'/model.onnx',K+'/voices.bin')
os.makedirs(f'{D}/txt/{lg}',exist_ok=True)
def clone(t,vel):   # tira o silêncio das pontas e acelera sem mudar o tom
    r=sp.run(['ffmpeg','-v','error','-i',f"{os.environ['FALAS']}/{lg}_{hashlib.md5(t.encode()).hexdigest()[:10]}.wav",'-af',f'highpass=f=80,atempo={vel:.3f}','-ar','24000','-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy(),24000
def diz(t,vel):
    a,sr=clone(t,vel) if dono else k.create(t,voice=vz,speed=vel,lang='pt-br' if li==0 else 'en-us')
    e=np.sqrt(np.convolve(a**2,np.ones(480)/480,'same'));i=np.flatnonzero(e>max(.008,e.max()*.05));return a[max(0,i[0]-300):i[-1]+1200],sr
for v in alvo:
    c=V[v];ini=np.cumsum([0]+[x[2] for x in c['cor']]);tot=ini[-1]+FIM;L=FALA[v];out=np.zeros(int(tot*24000)+1,np.float32);fim=0
    for j,f in enumerate(L):
        q=max(ini[f[0]]+.06,fim+.05);lim=(ini[L[j+1][0]] if j+1<len(L) else tot-.2)-q
        b=1. if dono else 1.08;a,sr=diz(f[1+li],b);d=len(a)/sr
        if d>lim+.45*(dono and j+1<len(L)):a,sr=diz(f[1+li],min(1.4,b*d/max(.3,lim)));d=len(a)/sr   # fala maior que o corte: acelera um pouco
        a=a/max(.05,np.sqrt(np.mean(a**2)))*.11;s=int(q*24000);a=a[:len(out)-s];out[s:s+len(a)]+=a;fim=q+d
        if d>lim+.5:print('  passou',v,round(d-lim,2),'s:',f[1+li])
    sf.write(f'{D}/txt/{lg}/{v}_voz.wav',np.clip(out,-1,1),24000);print(lg,vz,v,round(tot,1),'s; última fala termina em',round(fim,1))
