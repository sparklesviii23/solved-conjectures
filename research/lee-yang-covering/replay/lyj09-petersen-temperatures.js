// v1: all-sheet Petersen boxes, one-tail obstruction, fork repair. Node.js, BigInt, no dependencies.
'use strict';
function certify(p,g,pH,gH,u,v){
const Z=[u,v],W=[[(p+g)*u,(p-g)*v],[(p+g)*((p+g)*u*u-(p-g)*v*v),2n*p*(p-g)*u*v]],A=[(p**3n+p*g*g)*(u*u-v*v)+2n*p*g*g*(u*u+v*v),2n*(p**3n-p*g*g)*u*v],B=[2n*p*p*g*(u*u-v*v)+(p*p*g+g**3n)*(u*u+v*v),0n];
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
function check10(){
const n=10,F=1023,ev=makeEval(n);let tests=0,orbits=0,fails=0; const seen=new Set(); function canon(edges,plain){let best='~'; for(let k=0;k<10;k++) for(let sign of [1,-1]){let f=x=>{let b=0;for(let i=0;i<10;i++)if(x>>i&1)b|=1<<((k+i*sign+20)%10);return b}; let code=[f(plain),...edges.map(f).sort((a,b)=>a-b)].join(',');if(code<best)best=code;}return best;}
function rec(i,used,edges){while(i<n&&(used>>i&1))i++;
if(i===n){let avail=F^used;let plain=avail;for(;;){if((plain&(plain-1)&((plain&(plain-1))-1))===0){tests++;let c=canon(edges,plain);if(!seen.has(c)){seen.add(c);orbits++;if(ev(edges,plain,avail^plain)>=0n)fails++;}}
if(plain===0)break;plain=(plain-1)&avail;}return;}
rec(i+1,used,edges);
for(let j=i+1;j<n;j++)if(!(used>>j&1)&&[2,3].includes((j-i)%5)){let e=(1<<i)|(1<<j);rec(i+1,used|e,edges.concat(e));}}
rec(0,0,[]);return {tests,orbits,fails};}
function check15(){let n=15,F=(1<<n)-1,ev=makeEval(n),results=[];results.push(ev([],0,F)<0n);for(let j=1;j<=7;j++){let e=1|(1<<j);results.push(ev([e],F^e,0)<0n);}return results;}
function ring(n,u,v){const Z=[u,v],W=[(p+g)*u,(p-g)*v],w=mul(Z,W),tr=2n*p*w[0],det=(p*p-g*g)*(w[0]**2n+w[1]**2n);let a=2n,b=tr;for(let i=2;i<=n;i++)[a,b]=[b,tr*b-det*a];return b;}
function base(){
let E=[];for(let i=0;i<5;i++)E.push([i,(i+1)%5],[5+i,5+(i+2)%5],[i,i+5]);let H=Array(11).fill(0n);for(let spin=0;spin<1024;spin++){let same=E.filter(([x,y])=>((spin>>x)^(spin>>y))%2===0).length;let q=spin.toString(2).replaceAll('0','').length;H[q]+=pH**BigInt(same)*gH**BigInt(15-same);}let s=0n;for(let j=0;j<=10;j++){let z=mul(pow(Z,j),pow(conj(Z),10-j));s+=BigInt(H[j])*z[0];}return s;}
return {base:base(), ring:n=>ring(n,u,v), pentagon15:check15, pentagon10:check10};}

function insist(b,s){if(!b)throw Error(s)}; function cpower(u,v,n){let x=1n,y=0n;while(n--)[x,y]=[u*x-v*y,v*x+u*y];return [x,y];}
for(const [lo,hi,num,den] of [[395,405,169,1000],[405,425,168,1000],[425,0,1583,10000]]){
const c=certify(BigInt(lo),100n,BigInt(hi||425),100n,BigInt(den),BigInt(num));
const d2=c.pentagon10(),d3=c.pentagon15();const b=hi?c.base>0n:cpower(BigInt(den),BigInt(num),10)[0]>0n;let row={lo,hi:hi||'infinity',base:b,d4:c.ring(20)<0n,d3:d3.every(Boolean),d2};console.log(row);insist(b&&row.d4&&row.d3&&d2.tests===8248&&d2.orbits===473&&d2.fails===0,'box');}
const simple=certify(5n,1n,5n,1n,32n,5n);console.log('simple strong tail',simple.ring(10).toString());insist(simple.ring(10)<0n&&cpower(32n,5n,10)[0]>0n,'simple');
const failure=certify(2n,1n,2n,1n,3n,1n);console.log('P at atan(1/3):',String(failure.base));insist(failure.base===-1633452032n,'obstruction');
const repair=certify(2n,1n,2n,1n,25n,8n);const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],Z=[25n,8n], msg=([a,b])=>[3n*a,b];let path=Z;for(let i=2;i<=3;i++)path=mul(Z,msg(path));let branch=msg(path),fork=mul(Z,mul(branch,branch)),eff=mul(Z,msg(fork)),tr=4n*eff[0],de=3n*(eff[0]**2n+eff[1]**2n);let a=2n,b=tr;for(let j=2;j<=10;j++)[a,b]=[b,tr*b-de*a];console.log('fork repair t=atan(8/25):',String(repair.base), b<0n);insist(repair.base>0n&&b<0n,'fork');
