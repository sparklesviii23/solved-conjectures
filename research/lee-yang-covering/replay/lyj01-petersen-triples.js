// Standalone Node.js, no dependencies. Exact Gaussian-integer tensor contraction.
"use strict";

function perms(n){let out=[],a=[];function dfs(m){if(!m){out.push([...a]);return}for(let i=0;i<n;++i)if((m>>i)&1){a.push(i);dfs(m^(1<<i));a.pop()}}dfs((1<<n)-1);return out}
const P=perms(3), comp=P.map(a=>P.map(b=>P.findIndex(c=>c.every((x,i)=>x===a[b[i]])))), inv=P.map((a,i)=>comp[i].indexOf(0));
const V=[]; for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)V.push([i,j]);const E=[];for(let i=0;i<10;i++)for(let j=i+1;j<10;j++)if(!V[i].some(x=>V[j].includes(x)))E.push([i,j]);
const tv=[0],T=[],C=[];for(let t=0;t<tv.length;t++){let i=tv[t];for(let e=0;e<E.length;e++)if(E[e].includes(i)){let j=E[e][0]+E[e][1]-i;if(!tv.includes(j)){T.push([i,j,e]);tv.push(j);}}}for(let e=0;e<E.length;e++)if(!T.some(a=>a[2]===e))C.push(e);
const A=perms(5).map(p=>{let m=V.map(([x,y])=>V.findIndex(a=>a.includes(p[x])&&a.includes(p[y])));return E.map(([u,v])=>[E.findIndex(a=>a.includes(m[u])&&a.includes(m[v])),m[u]>m[v]]);});
const decode=(z)=>{let l=Array(15).fill(0);for(let e of C){l[e]=z%6;z=Math.floor(z/6)}return l};
function isConnected(l){let orb=new Set([0]);for(let k=0;k<3;k++)for(let i of [...orb])for(let e of C)orb.add(P[l[e]][i]);return orb.size===3;}
function rewire(l,act,h){let L=Array(15),rho=Array(10);for(let e=0;e<15;e++){let [f,swap]=act[e];L[f]=swap?inv[l[e]]:l[e];}rho[0]=h;for(let [u,v,e] of T){let p=u<v?L[e]:inv[L[e]];rho[v]=comp[p][rho[u]];}let z=0;for(let j=C.length-1;j>=0;j--){let e=C[j],[u,v]=E[e];z=6*z+comp[inv[rho[v]]][comp[L[e]][rho[u]]];}return z;}
function reps(){let seen=new Set(), rr=[],ct=0;for(let z=0;z<6**6;z++){let l=decode(z);if(!isConnected(l))continue;ct++;if(seen.has(z))continue;rr.push(z);for(let a of A)for(let h=0;h<6;h++)seen.add(rewire(l,a,h));}if(ct!==seen.size)throw Error('partition failure');return [ct,rr];}
function H(z){let L=decode(z),ee=[];for(let e=0;e<15;e++){let [u,v]=E[e];for(let j=0;j<3;j++)ee.push([3*u+j,3*v+P[L[e]][j]]);}return ee}

function ve(edges,n,d=9n,h=1n,K=4n) {
 let f=edges.map(([a,b])=>({v:[a,b], r:[K,1n,1n,K], i:[0n,0n,0n,0n]}));
 for(let j=0;j<n;j++) f.push({v:[j],r:[d,d],i:[h,-h]});
 let alive=new Set(Array.from({length:n},(_,i)=>i));
 while(alive.size) {
 let best=99,num=-1;
 for(let a of alive){let v=new Set;for(let t of f)if(t.v.includes(a))for(let b of t.v)v.add(b);if(v.size<best){best=v.size;num=a;}}
 let g=f.filter(t=>t.v.includes(num)); f=f.filter(t=>!t.v.includes(num));let s=[...new Set(g.flatMap(t=>t.v))].filter(b=>b!==num).sort((a,b)=>a-b);
 let vs=[num,...s],sz=1<<vs.length;let r=Array(sz).fill(1n), i=Array(sz).fill(0n);
 for(let t of g){let bits=t.v.map(k=>vs.indexOf(k));for(let m=0;m<sz;m++){let ix=0;for(let b=0;b<bits.length;b++)ix|=((m>>bits[b])&1)<<b;let x=r[m],y=i[m],u=t.r[ix],w=t.i[ix];r[m]=x*u-y*w;i[m]=x*w+y*u;}}
 f.push({v:s,r:Array.from({length:sz/2},(_,j)=>r[2*j]+r[2*j+1]),i:Array.from({length:sz/2},(_,j)=>i[2*j]+i[2*j+1])});alive.delete(num);
 }
 if(f.length!==1||f[0].i[0]!==0n)throw Error('not real');return f[0].r[0];
}
const [count, rr] = reps();
if(count!==46466 || rr.length!==133)throw Error('wrong counts');
let max=null,arg=-1;
for(let z of rr) { let a=ve(H(z),30); if(a>=0n)throw Error('cover not negative: '+z); if(max===null||a>max){max=a;arg=z;} }
let base=ve(E,10);
if(base!==5222310702716289024n || max!==-172759427917782848771136206908236740464950154871414194176n)throw Error('witness mismatch');
console.log(JSON.stringify({connected:count,orbits:rr.length,base:base.toString(),max:max.toString(),arg}));

// Sharp absolute normalized negative margin, for use in stability estimates.
let p=1n,q=1n,idx=-1;for(let z of rr) { const a=-ve(H(z),30), b=82n**15n*ve(H(z),30,1n,0n); if(a*q<p*b){p=a;q=b;idx=z;} }
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
let g=gcd(p,q);p/=g;q/=g;if(idx!==3||p!==160894755197486699345648481425118390903761754624n||q!==407272313256003704583579405144045589202880859375n)throw Error('normalized margin mismatch');console.log('gamma='+p+'/'+q);
