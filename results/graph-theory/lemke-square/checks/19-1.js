// node check19.js — no dependencies. Rows use labels 1..8, indices 0..7.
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
const add = (a,b) => a.map((x,i) => x+b[i]);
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

for (const T of [3,1]){
function greedy([a,b,c,d,e,f,g,h]) {
 if(T===1)return a+((b+(c>>1))>>1)+((g+(d>>1)+(e>>1)+(f>>1)+(h>>1))>>1);
 if(T===3){
   const u=(e>>1)+(g>>1), odd=(d&1)+(f&1)+(h&1);
   return c+((b+(a>>1))>>1)+(d>>1)+(f>>1)+(h>>1)+((u+Math.min(u,odd))>>1);
 }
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

for(const [n,t] of [[12,2],[20,4]])vec(n,v=>requireOK(can(v,t)));
const bad=[];
for(let n=0;n<12;n++)vec(n,v=>{if(!can(v,2))bad.push(v.slice())});
log("bad rows",bad.length);
function pieces(r,f,i=0,A=[],B=[]){
 if(i===8)return f(A,B);
 for(let a=0;a<=r[i];a++){A[i]=a;B[i]=r[i]-a;if(pieces(r,f,i+1,A,B))return true}
 return false;
}
const needG=new Map();
for(const b of bad)pieces(b,(u,v)=>{needG.set(key(u),Math.max(1+sh(v),needG.get(key(u))||0))});
const need=u=>needG.get(key(u))||0;
let U=new Map();
function bound(v){
 if(greedy(v)>=4)return -1;
 let k=key(v),x=U.get(k); if(x!==undefined)return x;
 x=need(p(v))-1;
 if(x>=0)children(v,w=>{x=Math.min(x,bound(w));return x<0});
 U.set(k,x);return x;
}

let best=Array(9).fill(-1),count=Array(9).fill(0);
for(let n=0;n<20;n++)vec(n,v=>{
 let x=bound(v); if(x<0)return;
 requireOK(n+3*x<=32);
 best[x]=Math.max(best[x],n);count[x]++;
});
log(T,best,count);
}
