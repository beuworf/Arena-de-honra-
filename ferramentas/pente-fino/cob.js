// cobertura: cada botão de cada classe -> dano causado x passivas acionadas
module.exports=async({pg,ev,log})=>{await ev(`(()=>{window.__C={h:0,m:0,mg:0,z:0,hx:0};const o1=pasHit,o2=pasMulI,o3=pasMag;pasHit=function(e,m,x,g){__C.h++;__C.hx+=x>0?x:0;__C.t=(__C.t||'')+m;return o1(e,m,x,g)};pasMulI=function(e){__C.m++;return o2(e)};pasMag=function(e,x){__C.mg++;return o3(e,x)};
 window.__key=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:c,bubbles:true,cancelable:true}));return 1})()`);
 const CL=(process.env.CL||'0,1,2,3,4,5,6,7,8,9,10,11,12,13').split(',').map(Number),NV=+(process.env.NV||1);
 const A=[['○',['J']],['○○○',['J','J','J']],['△',['K']],['△△△',['K','K','K']],['○○△',['J','J','K']],['△○',['K','J']],['□',['L']],['□seg',['L+']],['△seg',['K+']],['○seg',['J+']],['R',['R']],['E',['E']],['F',['F']],['Q',['Q']],['✕○',['_','J']],['✕△',['_','K']],['✕□',['_','L']],['✕✕',['_','_']],['□○',['L','J']],['□△',['L','K']],['R1○',['S','J']]];
 const KC={J:'KeyJ',K:'KeyK',L:'KeyL',R:'KeyR',E:'KeyE',F:'KeyF',Q:'KeyQ',_:'Space',S:'ShiftLeft'};
 for(const w of CL){await ev(`(()=>{wi=${w};cls=clsOf(${w});window.LABOFF=1;showScr('play');openC();start(${w});for(let i=0;i<20;i++)upd(.016);XL.lv=${NV};return 1})()`).catch(e=>log('ini',w,e.message.slice(0,200)));
  for(const [n,ks] of A){const r=await ev(`(()=>{const ks=${JSON.stringify(ks)},KC=${JSON.stringify(KC)};for(const k in KC)__key(KC[k],0);
   for(let i=0;i<40;i++){p.hp=PMX;E.length=0;upd(1/60)}
   p.x=0;p.z=0;p.y=0;p.vy=0;p.f=p.dir=0;p.att=0;p.dg=0;p.stn=0;pst=100;for(const k in CD)CD[k]=0;try{ARQ.fill(ARQM)}catch(e){}p.hp=PMX*.9;
   E.length=0;const D=[];for(const [x,z] of [[0,2],[.9,2.6],[-1,2.8]]){spawn('n');const e=E[E.length-1];e.hp=e.mx=1e6;e.x=x;e.z=z;e.sp=0;e.cd=99;e.sz=1;e.boss=0;e.dorm=0;if(e.g)e.g.position.set(x,0,z);D.push(e)}for(const e of E)if(!D.includes(e))e.hp=0;
   __C.h=__C.m=__C.mg=__C.hx=0;__C.t='';let q=ks.slice(),wt=0,hold=null;
   for(let i=0;i<200;i++){for(const e of D){e.cd=99;e.sp=0;e.wind=0}p.hp=Math.max(p.hp,PMX*.5);if(q.length&&i>=wt){const k=q.shift(),h=k[1]=='+',c=KC[k[0]];__key(c,1);if(h)hold=[c,i+75];else{upd(1/60);__key(c,0)}wt=i+(k[0]=='_'?9:k[0]=='S'?8:17)}if(hold&&i>=hold[1]){__key(hold[0],0);hold=null}upd(1/60);if(E.length>D.length+12)break}
   let dn=0;for(const e of D)dn+=1e6-e.hp;return [dn,__C.h,__C.hx,__C.m,__C.mg,[...new Set(__C.t)].join('')]})()`).catch(e=>['ERRO '+e.message.slice(0,140)]);
   if(typeof r[0]=='string')log(w,n,r[0]);else log(w,n,'dano',r[0].toFixed(1),'pasHit',r[1],'x',r[2].toFixed(1),'mul',r[3],'mag',r[4],r[5],r[0]>.3&&!r[1]?'<<< SEM PASSIVA':r[0]>.3&&r[2]<r[0]*.6?'< parte':'')}}};
