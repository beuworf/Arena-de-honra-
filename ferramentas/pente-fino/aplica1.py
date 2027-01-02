# aplica as correções dos achados 1 e 2 e dos BOTs: python3 aplica1.py entrada.html saida.html
import sys
s=open(sys.argv[1],encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
# BOTs: só Normal, Esperta e Mestre
if 'BOT.iq=(BOT.iq+1)%4' in s:
    r("return v==null?1:Math.min(3,+v)}catch(e){return 1}","return Math.max(1,Math.min(3,v|0))}catch(e){return 1}")
    r("BOT.iq=(BOT.iq+1)%4;botSave()","BOT.iq=BOT.iq%3+1;botSave()")
# gancho das passivas nos golpes especiais
r("// multiplicador de dano das passivas num golpe/tiro do jogador","""// golpes especiais do jogador (explosões, agarrões, investidas, armadilhas): valem como golpe para os itens, 1 vez por inimigo por quadro
// spOn = o golpe é do próprio jogador (tem cmv e não é efeito extra, totem nem BOT); pasSp = avisa as passivas depois do dano
const spOn=(e,cmv,sc)=>cmv&&!sc&&!TWS&&!dead&&!NET.gh&&e.pSt!==t;
function pasSp(e,x,m,mg){if(e.pSt===t)return;e.pSt=t;if(!NET.gh&&!dead&&m!='g'&&PAS.spC!==t){PAS.spC=t;
  if(!NCG&&hasP('mar')&&(PAS.mar=(PAS.mar||0)+1)%4==0)pasQuake({m:1},e.x,e.z);if(!NCG&&hasP('rit')&&(PAS.rit=(PAS.rit||0)+1)%5==0){p.gcr=1;p.gcrT=t+1;pasArc()}}
  if(mg){pasZap(e,x);pasMag(e,x);lsMag()}else if((XL.lh||XL.ls)&&!NET.gh&&!dead&&t-(p.lsT||0)>.3){p.lsT=t;p.hp=Math.min(PMX,p.hp+lhV())}pasHit(e,m||'m',x,mg)}
// multiplicador de dano das passivas num golpe/tiro do jogador""")
r("mul=(cmv?cmbMul():1)*bc,am=a*mul*(BXF?bxM(e):1);e.hp-=am;","mul=(cmv?cmbMul():1)*bc,sp=spOn(e,cmv,scmb),am=a*mul*(BXF?bxM(e):1)*(sp?pasMul(e):1);e.hp-=am;")
r("e.kx=dx/d*kb;e.kz=dz/d*kb;eHit(e,a>=2?.44:.34,.12)}","e.kx=dx/d*kb;e.kz=dz/d*kb;eHit(e,a>=2?.44:.34,.12);if(sp)pasSp(e,am)}")
r("if(d<r){LHE=e;c1=c1||e;e.hp-=m*mul*(BXF?bxM(e):1);e.kx=dx/d*kb;e.kz=dz/d*kb;eHit(e,m>=2?.46:.36,.12);any=1}","if(d<r){LHE=e;c1=c1||e;const sp=spOn(e,cmv,scmb),am=m*mul*(BXF?bxM(e):1)*(sp?pasMul(e):1);e.hp-=am;e.kx=dx/d*kb;e.kz=dz/d*kb;eHit(e,m>=2?.46:.36,.12);any=1;if(sp)pasSp(e,am)}")
# o golpe normal marca o inimigo: os extras do mesmo quadro não contam de novo
r("function pasHit(e,m,x,mg){","function pasHit(e,m,x,mg){if(m=='m'&&e)e.pSt=t;")
# quem tirava vida direto
r("const cm_=crit(1),cr=CRT.on,da=cm_*3*mul*(1+RC.mag);e.hp-=da;","const cm_=crit(1),cr=CRT.on,da=cm_*3*mul*(1+RC.mag)*pasMulI(e);e.hp-=da;if(e!==h)pasSp(e,da,'g',1);")
r("e.bleed=6;e.hp-=.8*mul;eHit(e,.34,.1);any=1}","e.bleed=6;const am=.8*mul*(1+RC.phy)*pasMul(e);e.hp-=am;dmgNum(e,am);eHit(e,.34,.1);any=1;pasSp(e,am)}")
r("{q.hp-=2.2*mul;q.bleed=4;eHit(q,.44,.15);any=1}","{const am=2.2*mul*(1+RC.phy)*pasMul(q);q.hp-=am;dmgNum(q,am,1);q.bleed=4;eHit(q,.44,.15);any=1;pasSp(q,am)}")
r("e.hp-=cm_*m*mul*(e.stun>0?2:1)*(1+RC.phy)+RC.mg0*mul;","e.hp-=cm_*m*mul*(e.stun>0?2:1)*(1+RC.phy)*pasMul(e)+RC.mg0*mul;")
r("e.kx=dx/d*b;e.kz=dz/d*b;eHit(e,.5,.15);if(!e.boss)e.stun=Math.max(e.stun>0?e.stun:0,.6);cmbHit(cmv)}","e.kx=dx/d*b;e.kz=dz/d*b;eHit(e,.5,.15);if(!e.boss)e.stun=Math.max(e.stun>0?e.stun:0,.6);cmbHit(cmv);pasSp(e,Math.max(0,hb-e.hp))}")
r("dm=.8*cmbMul();let any=0;","dm=.8*cmbMul()*(1+RC.phy);let any=0;")
r("e.hp-=dm;eHit(e,.38,.12);any=1}}if(any)cmbHit(cmv);","const am=dm*pasMul(e);e.hp-=am;eHit(e,.38,.12);any=1;pasSp(e,am)}}if(any)cmbHit(cmv);")
# dano dos itens e do nível nos especiais que não cresciam
r("dm=1.6*W[wi].dm,mul=cmbMul();dmgE(q,dm,12","dm=1.6*W[wi].dm*(1+RC.phy),mul=cmbMul();dmgE(q,dm,12")
r("dmgE(q,2.2*W[wi].dm,14,p.x,p.z,cmbAction('PK','AH'))","dmgE(q,2.2*W[wi].dm*(1+RC.phy),14,p.x,p.z,cmbAction('PK','AH'))")
r("boom(p.x,p.z,5,1,22,cmbAction('PR','AS'))","boom(p.x,p.z,5,1+RC.phy,22,cmbAction('PR','AS'))")
r("boom(p.x,p.z,r,3.1*gm,18,cmv);for(const e of E)if(e.hp>0&&Math.hypot(e.x-p.x,e.z-p.z)<r)dmgNum(e,3.1*gm*mul,1);","const am=3.1*gm*(1+Math.max(RC.phy,RC.mag));boom(p.x,p.z,r,am,18,cmv);for(const e of E)if(e.hp>0&&Math.hypot(e.x-p.x,e.z-p.z)<r)dmgNum(e,am*mul,1);")
r("dmgE(q,1.6*gm,2,p.x,p.z,cmbAction('CTENT','DASH'))","dmgE(q,1.6*gm*(1+Math.max(RC.phy,RC.mag)),2,p.x,p.z,cmbAction('CTENT','DASH'))")
r("boom(p.x,p.z,9,10,24,cmbAction('GFIN','DASH'))","boom(p.x,p.z,9,10*(1+Math.max(RC.phy,RC.mag)),24,cmbAction('GFIN','DASH'))")
# raio dos olhos do Corrompido: conta para os itens de magia 4 vezes por segundo, sem gastar o 'próximo acerto'
r("{e.hp-=dps*dt;if(tick)eHit(e,.24,.08);else e.fl=.06;lzAny=1;","{if(tick){NCG=1;e.lzM=pasMulI(e);pasSp(e,dps*.25*e.lzM,'g',1);NCG=0}e.hp-=dps*dt*(e.lzM||1);if(tick)eHit(e,.24,.08);else e.fl=.06;lzAny=1;")
# raio puxado do Xamã no despertar já avisa por xamPas
r("boom(q.x,q.z,3.2,a,9,cmv);L.forEach(e=>xamPas","boom(q.x,q.z,3.2,a,9,cmv,1);L.forEach(e=>xamPas")
# armadilhas: contam para os itens, mas não gastam o 'próximo acerto'
r("function trTrig(o){","function trTrig(o){const n=NCG;NCG=1;try{trTrigG(o)}finally{NCG=n}}\nfunction trTrigG(o){")
# machado arremessado do Berserk
r("pjT.hp-=(pjT.k=='a'?ARMR:1)*cmbMul();","{const am=(pjT.k=='a'?ARMR:1)*cmbMul()*(1+RC.phy)*pasMul(pjT);pjT.hp-=am;dmgNum(pjT,am);pasSp(pjT,am)}")
open(sys.argv[2],'w',encoding='utf8').write(s)
