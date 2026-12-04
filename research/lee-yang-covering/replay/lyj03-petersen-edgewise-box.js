// Petersen cover witnesses, independent e^(2J_e) in [79/20,81/20]. Run with Node.js.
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
function check10(){
const n=10,F=1023,ev=makeEval(n);let tests=0,fails=0;
function rec(i,used,edges){while(i<n&&(used>>i&1))i++;
if(i===n){let avail=F^used;let plain=avail;for(;;){if((plain&(plain-1)&((plain&(plain-1))-1))===0){let s=ev(edges,plain,avail^plain);tests++;if(s>=0n)throw Error('FAIL '+JSON.stringify([edges,plain,String(s)]));}
if(plain===0)break;plain=(plain-1)&avail;}return;}
rec(i+1,used,edges);
for(let j=i+1;j<n;j++)if(!(used>>j&1)&&[2,3].includes((j-i)%5)){let e=(1<<i)|(1<<j);rec(i+1,used|e,edges.concat(e));}}
rec(0,0,[]);return {tests,fails};}
function check15(){let n=15,F=(1<<n)-1,ev=makeEval(n),results=[];results.push(ev([],0,F)<0n);for(let j=1;j<=7;j++){let e=1|(1<<j);results.push(ev([e],F^e,0)<0n);}return results;}
function ring(n,u,v){const Z=[u,v],W=[(p+g)*u,(p-g)*v],w=mul(Z,W),tr=2n*p*w[0],det=(p*p-g*g)*(w[0]**2n+w[1]**2n);let a=2n,b=tr;for(let i=2;i<=n;i++)[a,b]=[b,tr*b-det*a];return b;}
function base(){
let E=[];for(let i=0;i<5;i++)E.push([i,(i+1)%5],[5+i,5+(i+2)%5],[i,i+5]);let H=Array(11).fill(0n);for(let spin=0;spin<1024;spin++){let same=E.filter(([x,y])=>((spin>>x)^(spin>>y))%2===0).length;let q=spin.toString(2).replaceAll('0','').length;H[q]+=81n**BigInt(same)*20n**BigInt(15-same);}let s=0n;for(let j=0;j<=10;j++){let z=mul(pow(Z,j),pow(conj(Z),10-j));s+=BigInt(H[j])*z[0];}return s;}
const checks={base:base()>0n,circle20:ring(20,u,v)<0n,pentagon15:check15(),pentagon10:check10()};console.log(JSON.stringify(checks));if(!checks.base || !checks.circle20 || !checks.pentagon15.every(Boolean) || checks.pentagon10.tests!==8248 || checks.pentagon10.fails!==0)throw Error('certificate failed');
