// Arbitrarily matched pentagon pairs: all finite covers, independent e^(2J_e) in [79/20,81/20]. Run with Node.js.
'use strict';
const u=1000n,v=169n,Z=[u,v],p=79n,g=20n,W=[[(p+g)*u,(p-g)*v],[(p+g)*((p+g)*u*u-(p-g)*v*v),2n*p*(p-g)*u*v]],A=[(p**3n+p*g*g)*(u*u-v*v)+2n*p*g*g*(u*u+v*v),2n*(p**3n-p*g*g)*u*v],B=[2n*p*p*g*(u*u-v*v)+(p*p*g+g**3n)*(u*u+v*v),0n];
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],conj=([a,b])=>[a,-b],pow=(z,n)=>{let r=[1n,0n];while(n-- >0)r=mul(r,z);return r};
function makeEval(n){
const full=(1<<n)-1,pc=new Uint8Array(1<<n),weights=[];
for(let i=1;i<=full;i++)pc[i]=pc[i>>1]+(i&1);
for(let s=0;s<(1<<(n-1));s++){let k=BigInt(pc[s^((s<<1&full)|(s>>(n-1)))]);weights.push(p**(BigInt(n)-k)*g**k)};
const cache=new Map();
return function evalcase(edges,plain,arms){let m=edges.length,np=pc[plain],na=pc[arms],sum=0n;
for(let s=0;s<weights.length;s++){
let q=pc[s],p=pc[s&plain],a=pc[s&arms],pp=0,nn=0;
for(let e of edges){let w=s&e;if(w===e)pp++;else if(!w)nn++;}
let key=[q,np,na,p,a,pp,nn,m].join(',');
let scalar=cache.get(key);
if(scalar===undefined){
let z=[1n,0n];for(let [f,k] of [[Z,q],[conj(Z),n-q],[W[0],p],[conj(W[0]),np-p],[W[1],a],[conj(W[1]),na-a],[A,pp],[conj(A),nn],[B,m-pp-nn]])z=mul(z,pow(f,k)); scalar=z[0];cache.set(key,scalar);}
sum+=weights[s]*scalar;
}return 2n*sum;
}
}
function check15(){let n=15,F=(1<<n)-1,ev=makeEval(n),results=[];results.push(ev([],0,F)<0n);for(let j=1;j<=7;j++){let e=1|(1<<j);results.push(ev([e],F^e,0)<0n);}return results;}
function ring(n,u,v){const Z=[u,v],W=[(p+g)*u,(p-g)*v],w=mul(Z,W),tr=2n*p*w[0],det=(p*p-g*g)*(w[0]**2n+w[1]**2n);let a=2n,b=tr;for(let i=2;i<=n;i++)[a,b]=[b,tr*b-det*a];return b;}

function list5(pre=[],rest=[1,2,3,4]){if(!rest.length)return pre[0]<pre[3]?[[0,...pre]]:[];return rest.flatMap(i=>list5(pre.concat(i),rest.filter(j=>j!==i)))}
function bases(){let res=[];
for(const cyc of list5()){
let E=[];for(let i=0;i<5;i++)E.push([i,(i+1)%5],[5+cyc[i],5+cyc[(i+1)%5]],[i,i+5]);
let H=Array(11).fill(0n);for(let spin=0;spin<1024;spin++){let same=E.filter(([x,y])=>(((spin>>x)^(spin>>y))&1)===0).length;let q=spin.toString(2).replaceAll('0','').length;H[q]+=81n**BigInt(same)*20n**BigInt(15-same);}
let q=H.reduce((a,x,j)=>a+BigInt(x)*mul(pow(Z,j),pow(conj(Z),10-j))[0],0n);res.push([cyc.join(''),String(q)]);}
return res }
function canon(n){let mp=Array.from({length:2*n},(_,k)=>Array.from({length:1<<n},(_,mask)=>{let b=0;for(let i=0;i<n;i++)if(mask>>i&1)b|=1<<((n+(k<n?i:-i)+k)%n);return b;}));return function(E,P){let x=E.join(',')+':'+P;for(const m of mp){let y=E.map(e=>m[e]).sort((a,b)=>a-b).join(',')+':'+m[P];if(y<x)return false;}return true;}}
function all10(){let can=canon(10),ev=makeEval(10),F=1023,rep=0,all=0,bad=[];
function rec(i,used,E){while(i<10&&(used>>i&1))i++;if(i===10){E=E.slice().sort((a,b)=>a-b);let avail=F^used;let p=avail;for(;;){if((p&(p-1)&((p&(p-1))-1))===0){all++;if(can(E,p)){rep++;if(ev(E,p,avail^p)>=0n)bad.push([E,p]);}}if(!p)break;p=(p-1)&avail;}return;}
rec(i+1,used,E);for(let j=i+1;j<10;j++)if(!(used>>j&1)&&(j-i)%5!==0)rec(i+1,used|(1<<i)|(1<<j),E.concat((1<<i)|(1<<j)));}rec(0,0,[]);return {rep,all,bad};}
function flatChains(){
 const plus=(x,y)=>[x[0]+y[0],x[1]+y[1]];
 const scale=(x,k)=>[x[0]*k,x[1]*k];
 const feed=x=>plus(scale(x,p),scale(conj(x),g));
 // Conditional partition of one pentagon at fixed outgoing spin +; incoming port is 0.
 function pent(d,m){let tot=[0n,0n];for(let mask=0;mask<32;mask++){
   if(!(mask>>d&1))continue;let w=[1n,0n];for(let j=0;j<5;j++){let a=mask>>j&1,b=mask>>((j+1)%5)&1;w=scale(mul(w,a?Z:conj(Z)),a===b?p:g);}
   tot=plus(tot,mul(w,mask&1?m:conj(m)));}return tot;}
 let out=[];for(let bits=0;bits<8;bits++){let w=pent(0,[1n,0n]);for(let j=0;j<3;j++)w=pent(1+(bits>>j&1),feed(w));w=pent(0,feed(w));out.push(2n*w[0]);}return out;
}

function flatRing4(){
const plus=(x,y)=>[x[0]+y[0],x[1]+y[1]],scale=(x,k)=>[x[0]*k,x[1]*k];function ker(d){
let C=Array.from({length:2},()=>[[0n,0n],[0n,0n]]);for(let m=0;m<32;m++){
let t=[1n,0n];for(let j=0;j<5;j++){let a=m>>j&1,b=m>>((j+1)%5)&1;t=scale(mul(t,a?Z:conj(Z)),a===b?p:g);}
let out=m>>d&1,inn=m&1;for(let next=0;next<2;next++)C[inn][next]=plus(C[inn][next],scale(t,out===next?p:g));}return C;}
const M=[ker(1),ker(2)],traces=[];for(let b=0;b<16;b++){let trace=[0n,0n];for(let h=0;h<16;h++){let w=[1n,0n];for(let j=0;j<4;j++)w=mul(w,M[b>>j&1][h>>j&1][h>>((j+1)%4)&1]);trace=plus(trace,w);}traces.push(trace[0]);}return traces;}
const h4=flatRing4();if(h4.some(x=>x>=0n)||h4.length!==16)throw Error("Four-cell flat cycle failed");
const b=bases(),d2=all10(),d3=check15(),d4=ring(20,u,v),f=flatChains();
const OK=b.length===12&&b.every(x=>BigInt(x[1])>0n)&&d2.all===49800&&d2.rep===2705&&!d2.bad.length&&d3.length===8&&d3.every(Boolean)&&d4<0n&&f.length===8&&f.every(x=>x<0n);
if(!OK)throw Error('One of the exact certificates failed.');
console.log(JSON.stringify({orders:b.length,minBase:String(b.map(x=>BigInt(x[1])).reduce((a,b)=>a<b?a:b)),labeled:d2.all,orbits:d2.rep,d2fail:d2.bad.length,d3:d3.length,longRing20:d4<0n,flat:f.length,flat4:h4.length,flatMax:String(f.reduce((a,b)=>a>b?a:b))}));
