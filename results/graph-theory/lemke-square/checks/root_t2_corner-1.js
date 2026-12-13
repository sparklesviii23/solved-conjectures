// node corner20.js — no dependencies. Rows use labels 1..8, indices 0..7.
"use strict";
const log = (...args) => console.log(...args);
const edges = "12 23 34 45 56 67 71 36 38 47 57 58 78".split(" ");
const adj = Array.from({length:8}, () => []);
for (const edge of edges) {
  const [a,b] = [...edge].map(x => Number(x)-1);
  adj[a].push(b);
  adj[b].push(a);
}
const sum = v => v.reduce((x,y) => x+y,0);
const p = v => v.map(x => x>>1);
const key = v => v.reduce((k,x) => 32*k+x,0); // 40 bits at most.
function vec(n,f,i=0,v=[]) {
  if (i===7) {v[i]=n; f(v); return;}
  for (let x=0;x<=n;x++) {v[i]=x;vec(n-x,f,i+1,v);}
}
// Every visit gets a legal configuration after one internal move.
function children(v,f) {
  for (let i=0;i<8;i++) {
    if (v[i]<2) continue;
    v[i]-=2;
    for (const j of adj[i]) {
      v[j]++;
      const stop=f(v);
      v[j]--;
      if (stop) {v[i]+=2;return true;}
    }
    v[i]+=2;
  }
  return false;
}

for(const T of [2]) {
function greedy([a,b,c,d,e,f,g,h]) {
 return b+((a+((g+(e>>1))>>1))>>1)+((c+(d>>1)+(f>>1)+(h>>1))>>1);
}
const memo=new Map();
function can(v,t) {
  if (greedy(v)>=t) return true;
  const k=8*key(v)+t;
  if (!memo.has(k)) memo.set(k,children(v,w=>can(w,t)));
  return memo.get(k);
}
const sh=v=>sum(v)-sum(p(v));
const requireOK=(z)=>{if(!z)throw Error('check failed')};
vec(16,v=>requireOK(can(v,2)));
const bad=[];
for(let n=0;n<16;n++)vec(n,v=>{if(!can(v,2))bad.push(v.slice())});

function pieces(r,f,i=0,A=[],B=[]){
 if(i===8)return f(A,B);
 for(let a=0;a<=r[i];a++){A[i]=a;B[i]=r[i]-a;if(pieces(r,f,i+1,A,B))return true}
 return false;
}
const needG=new Map();
for(const b of bad)pieces(b,(u,v)=>{needG.set(key(u),Math.max(1+sh(v),needG.get(key(u))||0))});
const need=u=>needG.get(key(u))||0;



const M=Array(40).fill(0), bounds=Array(40).fill(-1), ec=Array(40).fill(0), ex=[];
const key64=v=>v.reduce((k,x)=>64*k+x,0),bM=new Map();
function low(u){let ru=need(p(u))-1;if(ru<0)return -1;
const k=key64(u);if(bM.has(k))return bM.get(k);
children(u,w=>{ru=Math.min(ru,low(w));return ru<0});
bM.set(k,ru);return ru;}
for(const a of bad) for(let m=0;m<256;m++){
 const x=a.map((z,i)=>2*z+((m>>i)&1)), n=sum(x);
 let v=need(p(x))-1; if(v<0)continue; M[n]++;if(v<=bounds[n]&&n+3*v<=32)continue;
 v=low(x);if(v>bounds[n])bounds[n]=v;if(v>=0&&n+3*v>32){ec[n]++;ex.push(x);}
}
requireOK(bad.length===5830 && ec.reduce((a,b)=>a+b,0)===37 && ec[6]===28 && ec[7]===8 && ec[8]===1 && ex.every(v=>v.every(x=>x<=1)));
log({bad:bad.length,mem:bM.size,bounds,ec});
}

