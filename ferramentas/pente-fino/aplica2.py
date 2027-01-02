# achados 1 a 7 e 10 dos agentes + Voadora: python3 aplica2.py entrada.html saida.html
import sys
s=open(sys.argv[1],encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
r("sc:.8,rc:AWK>=3?3:0})","sc:.8,rc:AWK>=3?3:0,pc:AWK>=3?1:8})")
r("if(!q||pd<3.5)an.mode=0;","if(!q||pd>18)an.mode=0;")
r("an.g.scale.setScalar(AN[an.type][2]);anLegs","an.g.scale.setScalar(AN[an.type][2]*(AWK>=1?1.2:1));anLegs")
r("if(an.awB!==an.max){an.max=Math.round(an.max*1.4);an.hp=Math.min(an.max,an.hp*1.4);an.awB=an.max;if(an.g)an.g.scale.setScalar(1.2)}","const aw0=AWK>=1?1:0;if(an.awB!==aw0){an.awB=aw0;xApply()}")
r("Math.round([110,70,60][an.type|0]*PMX/100);if(nm!==an.max)","Math.round([110,70,60][an.type|0]*PMX/100*(AWK>=1?1.4:1));if(nm!==an.max)")
r("if(m.alive){const tgt=m.cmd>0?nearest(22,p.x,p.z)","if(m.alive){if(wi==9){const nh=Math.round((m.k=='z'?70:m.k=='m'?40:120)*PMX/100*(AWK>=1?1.3:1));if(nh!==m.max&&NM[m.k]===m){m.hp=Math.min(nh,m.hp+Math.max(0,nh-m.max));m.max=nh}}const tgt=m.cmd>0?nearest(22,p.x,p.z)")
r("dm:2.6*lm*dm})","dm:2.6*lm*csDm()})")
r("(c.upT>0?c.upC||0:0))/2)","(c.upT>0?c.upC||0:0))/(AWK>=9?1:2))")
r("p.dg=.25;p.dv=Math.min(34,d/.25);p.inv=.3;CD.pk=1;","p.dg=.25;p.dv=Math.min(56,d/.25);p.inv=.3;CD.pk=1;")
r("GM.needsUpdate=true;GM.color.setHex(0xffffff);if(typeof GRS","GM.needsUpdate=true;GM.color.setHex(i==4?0x9a9eb0:0xffffff);if(typeof GRS")
open(sys.argv[2],'w',encoding='utf8').write(s)
