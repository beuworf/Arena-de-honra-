# pausa de impacto só nos inimigos: python3 aplica3.py entrada.html saida.html
import sys
s=open(sys.argv[1],encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
r("if(hs>0){hs-=rdt;dt=0}","HSF=hs>0?1:0;if(HSF)hs-=rdt;   // a pausa de impacto para só os inimigos (hzDt); o herói nunca para")
r("// multiplicador de dano das passivas num golpe/tiro do jogador","""// pausa de impacto: e.hz segura só o inimigo atingido (menor com mais velocidade de ataque; chefe: no máximo 0,04 s a cada 0,35 s); hs segura todos
var HSF=0;
function hzOn(e,s){if(!e||e.hp<=0)return;s/=Math.max(1,pAsp());if(e.boss){if(t<(e.hzC||0))return;e.hzC=t+.35;s=Math.min(s,.04)}e.hz=Math.max(e.hz||0,s)}
function hzDt(e,dt){if(HSF)return 0;if(e.hz>0){e.hz-=dt;return 0}return dt}
// multiplicador de dano das passivas num golpe/tiro do jogador""")
r("hs=Math.max(hs,.03+c.m*.015+(critAny?.025:0)+(p.k=='H'?.015:0));","const hz_=.03+c.m*.015+(critAny?.025:0)+(p.k=='H'?.015:0);")
r("IMP.ka=0;if(ka&&!NET.on)hs=Math.max(hs,ka>1?.16:.055);","IMP.ka=0;for(const [e] of hit)hzOn(e,Math.max(hz_,ka?.055:0));if(ka>1&&!NET.on)hs=Math.max(hs,.16);")
r("cmbHit(pjCmv);hs=.04;shake=.2}","cmbHit(pjCmv);hzOn(pjT,.04);shake=.2}")
r("if(!NET.c){bossAI(dt);","if(!NET.c){bossAI(HSF?0:dt);")
r("for(const e of NET.c?[]:E){const ex0=e.x,ez0=e.z;","const udt=dt;for(const e of NET.c?[]:E){const dt=hzDt(e,udt),ex0=e.x,ez0=e.z;")
open(sys.argv[2],'w',encoding='utf8').write(s)
