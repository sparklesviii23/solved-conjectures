// node check20.js — no dependencies. Rows use labels 1..8, indices 0..7.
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

for(const T of [3,4,7]) {
function greedy([a,b,c,d,e,f,g,h]) {
 if(T===3){
   const u=(e>>1)+(g>>1), odd=(d&1)+(f&1)+(h&1);
   return c+((b+(a>>1))>>1)+(d>>1)+(f>>1)+(h>>1)+((u+Math.min(u,odd))>>1);
 }
 if(T===4){
   c+=(b>>1);g+=(a>>1);
   const u=(f>>1)+(h>>1),odd=(c&1)+(e&1)+(g&1);
   return d+(c>>1)+(e>>1)+(g>>1)+((u+Math.min(u,odd))>>1);
 }
 a+=b>>1;
 const u=c>>1,odd=(d&1)+(f&1)+(h&1);
 return g+(a>>1)+(d>>1)+(e>>1)+(f>>1)+(h>>1)+((u+Math.min(u,odd))>>1);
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
vec(12,v=>requireOK(can(v,2)));
vec(20,v=>requireOK(can(v,4)));
const bad=[];
for(let n=0;n<12;n++)vec(n,v=>{if(!can(v,2))bad.push(v.slice())});

function pieces(r,f,i=0,A=[],B=[]){
 if(i===8)return f(A,B);
 for(let a=0;a<=r[i];a++){A[i]=a;B[i]=r[i]-a;if(pieces(r,f,i+1,A,B))return true}
 return false;
}
const needG=new Map();
for(const b of bad)pieces(b,(u,v)=>{needG.set(key(u),Math.max(1+sh(v),needG.get(key(u))||0))});
const need=u=>needG.get(key(u))||0;

requireOK(need(Array(8).fill(0))===9);
let total=0, exceptions=[], maxMoves=0;
for(let n=9;n<=19;n++){
  vec(n,v=>{
    total++;
    if(n+3*(need(p(v))-1)<=32)return;
    exceptions.push(v.slice());
  });
}
for (const v of exceptions) {
  const n=sum(v);
  function check(u,d) {
    return n+3*(need(p(u))-1)<=32 || d>0&&children(u,w=>check(w,d-1));
  }
  let d=1;
  while(d<=3&&!check(v,d))d++;
  requireOK(d<=3);
  maxMoves=Math.max(d,maxMoves);
}
log("column, bad, tested, needed moves, max depth",T,bad.length,total,exceptions.length,maxMoves);
}

