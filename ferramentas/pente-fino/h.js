// auxiliar: prepara boneco(s) parado(s) e mede
const L=require('./lib.js');
const PREP=`window.Q=[];
window.clean=()=>{E.forEach(enRelE);E.length=0;prClear();AWZ.forEach(z=>S.remove(z.m));AWZ.length=0;AWCL.length=0;AWR.length=0;HG.length=0;MN.length=0;NM.z=NM.m=NM.s=null;TM.length=0;TOT.length=0;SF.length=0;Q=[];EP.length=0;
 Object.assign(p,{x:0,z:0,y:0,vy:0,f:0,att:0,dg:0,dcd:0,bl:0,bh:0,bs:0,br:0,ct:0,seq:'',stn:0,sh:0,blk:0,gi:0,wf:0,ax:0,pl:0,hp:PMX,inv:0,mhq:null,stg:null,glide:0,kn:null,rh:0,big:0,chg:0,hc:0,aN:0,aseq:'',mA:0});pj.visible=false;for(const k in CD)CD[k]=0;pst=100;for(const k in K)K[k]=0;cmbClearState(CMB_S)};
window.foeAt=(x,z,o)=>{spawn((o&&o.k)||'n');const e=E[E.length-1];e.x=x;e.z=z;e.hp=e.mx=(o&&o.hp)||1e6;e.dorm=0;e.dlh=e.hp;e.ht=0;e.g.position.set(x,0,z);Q.push(e);return e};
window.NOSP=1;
window.stepN=(n,f)=>{for(let i=0;i<n;i++){sp=99;bsp=99;LT=1;if(window.NOSP)for(let j=E.length-1;j>=0;j--)if(!Q.includes(E[j])){enRelE(E[j]);E.splice(j,1)}for(const e of Q){e.cd=9;if(!e.mov){e.sp=0}}if(window.FREEZE)for(const [e,x,z] of FREEZE){e.x=x;e.z=z}if(window.NOCMB)cmbClearState(CMB_S);if(window.RCP!=null){RC.phy=RCP;RC.mag=RCM}if(window.HPF)p.hp=Math.min(p.hp,PMX);hs=0;if(f)f(i);loopBody(last+16.7)}};
1`;
module.exports=(fn,opt)=>L('pc',Object.assign({esp:800,set:{ql:0}},opt||{}),async a=>{a.prep=async(w,dif=1,f=1,nv=1,pts=0)=>{await a.begin(w,dif,'bom',f,nv,pts);await a.ev('try{LAB.stop&&LAB.stop()}catch(e){};1');await a.ev(PREP)};await fn(a)});
