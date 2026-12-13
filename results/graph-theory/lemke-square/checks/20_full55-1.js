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

for(const T of [5]) {
function greedy([a,b,c,d,e,f,g,h]) {
 if(T===5){
   a+=(b>>1);
   const u=(c>>1), odd=(d&1)+(f&1)+(h&1);
   return e+((g+(a>>1))>>1)+(d>>1)+(f>>1)+(h>>1)+((u+Math.min(u,odd))>>1);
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
vec(8,v=>requireOK(can(v,1)));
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


let total=0, moved=0, maxDepth=0;
for(const a of bad) for(let m=0;m<256;m++){
 const x=a.map((z,i)=>2*z+((m>>i)&1)), n=sum(x);
 function good(u,d){
  const k=need(p(u));
  return !k || n+3*(k-1)<=32 || d>0&&children(u,w=>good(w,d-1));
 }
 total++;
 if(good(x,0))continue;
 moved++;
 let d=1;
 while(d<=9&&!good(x,d))d++;
 requireOK(d<=9);
 maxDepth=Math.max(maxDepth,d);
}
log("column, bad, tested, needed moves, max depth",T,bad.length,total,moved,maxDepth);

requireOK(need(Array(8).fill(0))===9);
const badkey=new Set(bad.map(key)), v1=bad.filter(z=>!can(z,1));
const fail1=new Set(v1.map(key));
function add(a,b){return a.map((t,i)=>t+b[i])}
function won(v,a,c){
 const w=add(a,p(v));
 return !badkey.has(key(w)) || !fail1.has(key(add(c,p(w))));
}
const cold=new Map();
for(const W of bad){
 if (can(p(W),1))continue;
 pieces(W,(H,A)=>{
   const r=sum(H),h=sh(W),m=sum(A);
   if(r+h+8<17||can(A,1))return;
   const q=key(H);
   if(!cold.has(q))cold.set(q,[]);
   cold.get(q).push({a:A.slice(),m,h});
 })
}
function reject(v,rec,n) {
 const a=rec.a;
 let r=0,k=0;
 for(let i=0;i<8;i++){const t=a[i]+(v[i]>>1); if(t>15)return true;k=32*k+t;r+=t>>1}
 return r>=n+rec.m-16||!badkey.has(k)
}
function prune(x,b,kill,depth){
 const seen=new Map(),packets=new Set();
 function step(v,d){
  const k=key(p(v));
  if(!packets.has(k)){
   packets.add(k);
   for(let j=b.length-1;j>=0;j--){
    if(kill(v,b[j])){b[j]=b[b.length-1];b.pop()}
   }
  }
  if(!b.length) return true;
  if(!d)return false;
  const keyv=v.reduce((r,t)=>r*64+t,0);if((seen.get(keyv)||0)>=d)return false;
  seen.set(keyv,d);
  return children(v,w=>step(w,d-1))
 }
 for(let j=1;j<=depth;j++)if(step(x,j))return;
}
let pairs=0,left=0,triples=0,failed=0;
for(const H of bad){
 const cands=cold.get(key(H));if(!cands)continue;
 const r=sum(H);
 for(let m=0;m<256;m++){
   const x=H.map((a,i)=>2*a+((m>>i)&1)), n=sum(x);
   if(n-r<9||x[1]>=2*x[0]+5)continue;
   const b=cands.filter(z=>n-r+z.h>=17);
   if(!b.length)continue;
   pairs+=b.length;
   prune(x,b,(v,z)=>reject(v,z,n),4);
   left+=b.length;
   if(!b.length)continue;
   const list=[];
   for(const {a} of b){
    const w=add(a,H);
    for(const c of v1)if(sum(c)+n+sum(a)>=24&&fail1.has(key(add(c,p(w)))))list.push({a,c})
   }
   triples+=list.length;
   if(!list.length)continue;
   prune(x,list,(v,z)=>won(v,z.a,z.c),12);
   for(const {a,c} of list){
     failed++;
     const mass=n+sum(a)+sum(c);
     log("exception",x,a,c,mass);
     requireOK(mass<=25&&x[1]>=15);
     const z=x.slice();z[0]--;z[6]++;
     requireOK(z[0]>=0);
     const l=[{a,c}];prune(z,l,(v,t)=>won(v,t.a,t.c),3);
     requireOK(!l.length);
     if(mass===25){
       requireOK(x[1]===17&&x[0]===7);
       const u=x.slice();u[1]--;u[2]++;
       const ll=[{a,c}];prune(u,ll,(v,t)=>won(v,t.a,t.c),3);
       requireOK(!ll.length);
     }
   }
 }
}
log("candidate pairs, pairs left, triples, exceptions",pairs,left,triples,failed);
}

