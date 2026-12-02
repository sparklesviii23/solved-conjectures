console.log((()=>{
'use strict';
const A=[[-8,3],[6,-1]];
const N=([a,b,c,d])=>[[-d,b],[c,-a]];
const X=[{n:A.map((r)=>r.map((_,j)=>r[0]*A[0][j]+r[1]*A[1][j])),p:100},{n:N([5,15,2,4]),p:10},{n:N([3,5,10,26]),p:28},{n:N([21,35,4,8]),p:28}];
const mod=(a,p)=>(a%p+p)%p;
function line(x,y,p){x=mod(x,p);y=mod(y,p);if(!x&&!y)return -1;if(!x)return p;for(let i=0;i<p;i++)if(i*x%p===y)return i;throw Error('line');}
function step(a,M,p){
 if(a===p+1){if(mod(M[0][0]*M[1][1]-M[0][1]*M[1][0],p))return a;let l=line(...M[0],p);return l<0?line(...M[1],p):l}
 const x=a===p?0:1,y=a===p?1:a;
 return line(x*M[0][0]+y*M[1][0],x*M[0][1]+y*M[1][1],p);
}
const states=[[6,8]], idx=new Map([['6,8',0]]), adj=[];
for(let i=0;i<states.length;i++){
 adj.push(X.map(({n})=>{
 let a=step(states[i][0],n,5),b=step(states[i][1],n,7);
 if(a<0||b<0)return -1;let key=[a,b].join(',');
 if(!idx.has(key)){idx.set(key,states.length);states.push([a,b]);}
 return idx.get(key);
 }));
}
if(states.length!==29)throw Error('state count');
const w=[147911n,384592n,250859n,250859n],Q=1000000n;
for(let i=0;i<4;i++)if(w[i]**200n*BigInt(X[i].p)**83n < Q**200n)throw Error('weight insufficient');
let v=states.map(()=>1n);for(let l=0;l<15;l++)v=adj.map(a=>a.reduce((s,j,k)=>s+(j<0?0n:w[k]*v[j]),0n));
let max=v.reduce((x,y)=>x>y?x:y);
if(max>=Q**15n)throw Error('no contraction');
return [states.length,'15 iterations',max.toString(),(Q**15n).toString()];
})());