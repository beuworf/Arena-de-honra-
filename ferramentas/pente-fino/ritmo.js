// ritmo do combo base: golpes por segundo (tempo real) no vazio x acertando, com velocidade de ataque crescente
module.exports=async({ev,log})=>{const CL=(process.env.CL||'8,1').split(',').map(Number),SEQ=process.env.SEQ||'o';
 await ev(`(()=>{window.__N=0;window.__K=0;const o=strike;strike=function(){__N++;return o()};return 1})()`);
 for(const w of CL){await ev(`(()=>{wi=${w};cls=clsOf(${w});showScr('play');openC();start(${w});for(let i=0;i<20;i++)upd(.016);return 1})()`).catch(e=>log('ini',e.message));
 for(const as of (process.env.AS||"0,1,2").split(",").map(Number)){const r={};for(const m of ["vazio","acerto","matando"]){r[m]=await ev(`(()=>{const m='${m}',sq='${SEQ}';XL.as=${as};XL.cx=m=='acerto+critico'?5:0;const oc=crit;
   for(let i=0;i<30;i++){E.length=0;p.hp=PMX;loopBody(last+16.7)}p.x=p.z=p.y=0;p.att=0;hs=0;p.bl=p.bh=0;
   const mk=()=>{spawn('n');const e=E[E.length-1];e.hp=e.mx=1e6;e.dlh=e.hp;e.dorm=0;return e};E.length=0;let D=m=='vazio'?[]:[mk()];__N=0;let fz=0,k=0;
   for(let i=0;i<360;i++){sp=99;bsp=99;p.x=0;p.z=0;p.f=p.dir=0;p.hp=PMX;p.stn=0;pst=100;for(let j=E.length-1;j>=0;j--)if(!D.includes(E[j]))E.splice(j,1);
     for(const e of D){e.x=0;e.z=1.7;e.kx=e.kz=0;e.cd=9;e.wind=0;e.sp=0;e.lf=0;e.y=0;if(m=='matando'){if(e.hp<=0||!E.includes(e)){D=[mk()];D[0].hp=D[0].mx=.5;D[0].x=0;D[0].z=1.7;break}}}
     if(!(p.bl>0)&&!(p.bh>0)){const c=sq[k%sq.length];if(c=='o')p.bl=.25;else p.bh=.25;k++}
     if(hs>0)fz++;loopBody(last+16.7)}
   return [+(__N/6).toFixed(2),Math.round(fz/3.6)]})()`).catch(e=>'ERRO '+e.message.slice(0,200))}
  const v=r.vazio[0];log(w,'vel +'+as*100+'%',Object.entries(r).map(([k,x])=>typeof x=='string'?x:k+' '+x[0]+'/s ('+(x[0]/v*100-100).toFixed(0)+'%, parado '+x[1]+'%)').join(' | '))}}};
