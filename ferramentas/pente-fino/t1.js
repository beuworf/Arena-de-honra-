require('./h.js')(async a=>{const ev=async(n,c)=>console.log(n,JSON.stringify(await a.ev('(()=>{'+c+'})()').catch(e=>'ERRO '+e.message.slice(0,300))));
await a.prep(1,1,5,40,0);
// ricochete: alvo na frente, outro ao lado fora do caminho
await ev('ricochete Disciplinado AWK3+',`clean();window.NOCMB=1;const o=[];for(const pc of ['atual','pc1']){clean();const A=foeAt(0,3),B=foeAt(4,4.5),C=foeAt(-4,5);FREEZE=[[A,0,3],[B,4,4.5],[C,-4,5]];stepN(3);
 if(pc=='atual')awSlash(0,1,{dmg:1.5,sp:34,t:.27,sc:.8,rc:3});else awSlash(0,1,{dmg:1.5,sp:34,t:.27,sc:.8,rc:3,pc:1});stepN(60);o.push([pc,AWK,...Q.map(e=>+(1e6-e.hp).toFixed(1))])}return o`);
await ev('ricochete combo real LLL',`clean();const A=foeAt(0,2.2),B=foeAt(4,3.5),C=foeAt(-4,3.5);FREEZE=[[A,0,2.2],[B,4,3.5],[C,-4,3.5]];for(let k=0;k<3;k++){p.bl=.25;stepN(18)}stepN(60);return Q.map(e=>+(1e6-e.hp).toFixed(1))`);
await a.prep(4,1,2,12,0);
await ev('Fera Alfa tamanho',`clean();FREEZE=null;const o=[AWK,an.type,AN[an.type][2]];AWK=0;stepN(5);o.push('antes',an.g.scale.x,an.max);awCheck(0);an.awB=0;stepN(5);o.push('depois',AWK,an.g.scale.x,an.max);an.hp=40;const h=an.hp;xApply();stepN(1);o.push('xApply vida do animal',h,an.hp);an.hp=150;xApply();stepN(1);o.push(an.hp,an.max);return o`);
await ev('atropelar: dano e volta',`clean();const A=foeAt(0,3);FREEZE=[[A,0,3]];an.x=1;an.z=0;an.en=100;an.alive=true;an.hp=an.max;stepN(2);const h0=A.hp;command();const o=[];stepN(200,i=>{if(i%10==0)o.push([i,an.mode,+(1e6-A.hp).toFixed(1),+A.kd.toFixed(1)].join('/'))});return o`);
await ev('atropelar alvo a 8m',`clean();const A=foeAt(0,8);FREEZE=[[A,0,8]];an.x=1;an.z=0;an.en=100;stepN(2);command();const o=[];stepN(400,i=>{if(i%20==0)o.push([i,an.mode,+(1e6-A.hp).toFixed(1)].join('/'))});return o`);
});
