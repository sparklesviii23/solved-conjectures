// node check50.js — no dependencies. Rows use labels 1..8, indices 0..7.
"use strict";
const log = (...args) => console.log(...args);
const graphs={
  "L": "12 23 34 45 56 67 71 36 38 47 57 58 78",
  "B": "12 23 34 45 56 71 36 38 47 57 58 13",
  "C": "12 23 34 45 56 71 36 38 67 78 57 58 46 48"
};
const roots={L:[1,3,4,7],B:[1,3,4,6,7],C:[3,6]};
const sym={L:["12365478","12385674"],B:["12345876"],C:["12345876","21754638"]};
for(const [G,graph] of Object.entries(graphs)){
const edges=graph.split(" ");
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

const covered=new Set([2,5,...roots[G]]);
for(const s of sym[G]) {
  const f=[...s].map(x=>Number(x)-1);
  if(new Set(f).size!==8 || f.some((t,i)=>!adj[i].every(j=>adj[t].includes(f[j]))))throw Error("symmetry");
  for(let i of covered)covered.add(f[i-1]+1);
}
if(covered.size!==8)throw Error("missing labels");
for(const T of roots[G]){
const root=T-1, near=adj[root],far=adj.map((a,i)=>i).filter(i=>root!==i&&!near.includes(i));
const send=far.map(i=>adj[i].filter(j=>near.includes(j)));
if(!send.every(a=>a.length>0))throw Error("ecc");
function greedy(v){
 const a=v.slice(); let n=v[root];
 for(let k=0;k<far.length;k++){
   let c=v[far[k]]>>1;
   for(let j of send[k])if(c && (a[j]&1)){a[j]++;c--;}
   a[send[k][0]]+=c;
 }
 for(let j of near)n+=a[j]>>1;
 return n;
}

const memo=new Map();
function can(v,t) {
  if (greedy(v)>=t) return true;
  const k=8*key(v)+t;
  if (!memo.has(k)) memo.set(k,children(v,w=>can(w,t)));
  return memo.get(k);
}
const sh=v=>sum(v)-sum(p(v)), simple=(a,j,d=1)=>a.map((x,i)=>x+d*(j===i));
const le=(a,b)=>a.every((x,i)=>x<=b[i]), sub=(a,b)=>a.map((x,i)=>x-b[i]);
const requireOK=(z)=>{if(!z)throw Error('check failed')};
for(const [n,t]of [[8,1],[12,2],[16,3],[20,4]])vec(n,v=>requireOK(can(v,t)));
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
const M=Array(9).fill(0);
for(const v of bad)for(let h=0;h<=8;h++)if(need(v)>h)M[h]=Math.max(M[h],1+sum(v));
requireOK(need(Array(8).fill(0))===9 && M[8]===1);
let exceptions=0,maxdepth=0,probes=0,repairs=0,residual=0;
for(const P of bad){
  const q=sum(P), h=need(P)-1;
  if(2*q+8+3*h<=32 || 2*q>19)continue;
  for(let m=0;m<256;m++){
    const n=2*q+count(m);
    if(n>19||n+3*h<=32)continue;
    const V=P.map((x,i)=>2*x+((m>>i)&1));
    function repair(u,d){return n+3*(need(p(u))-1)<=32 || d>0&&children(u,w=>repair(w,d-1));}
    let depth=1;
    while(depth<=6&&!repair(V,depth))depth++;
    if(depth>6)throw Error("x "+[G,T,V,n,h]);
    exceptions++;maxdepth=Math.max(maxdepth,depth);
  }
}
const sep=(v,x,y)=>pieces(v,(a,b)=>need(a)<=x&&need(b)<=y);
function count(n){return n?(n&1)+count(n>>1):0}
function ok(v,x,y,d){
 if(greedy(v)>=8||sep(p(v),x,y))return true;
 return d>0&&children(v,w=>ok(w,x,y,d-1))
}
let failures=[];
for(let d=2;d<=13;d++){
 let pairs=[],tried=0,basefail=0,rows=0;
 for(let x=0;x<=8;x++)for(let y=0;y<=x;y++)
 if(x+2*y>=25-d&&M[x]+M[y]>d&&!pairs.some(([i,j])=>i<=x&&j<=y))pairs.push([x,y]);
 for(const [x,y] of pairs){
  let prev=null;
  for(let q=d;q<M[x]+M[y]&&8+d+q<=35;q++){
   let nxt=[],z=q-d;
   function check(v){
    tried++;
    if(sep(v,x,y))return;
    basefail++;nxt.push(v.slice());
    for(let m=0;m<256;m++)if(count(m)===z){
     rows++;
     const row=v.map((t,i)=>2*t+1-((m>>i)&1));
     if(!ok(row,x,y,4))failures.push({d,x,y,row});
    }
   }
   if(prev===null)vec(q,check);
   else {
    let seen=new Set();
    for(let P of prev)for(let j=0;j<8;j++){
     let v=simple(P,j);
     if(!seen.has(key(v))){seen.add(key(v));check(v)}
    }
   }
   prev=nxt;
  }
 }
 probes+=rows;
}

for(const {d,x,y,row:Y} of failures){
 const q=sum(p(Y));requireOK(d===10&&x===5&&y===5&&q>=11&&sum(p(Y))===q);
 requireOK(2*M[6]<=q&&sum(Y)<=31);
 let num=0;
 // One incident leaf b and its parent a; if |b|+q>=20 the leaf already solves.
 for(let n=5;n+q<=19;n++)vec(n,b=>{
  if(sh(b)<5)return;
  let v=add(b,p(Y)),u=p(v);
  if(can(v,4))return;
  // v reaches at least three, so a must fail one. Enumerate X=a+u failing two.
  for(const X of bad){
   if(!le(u,X))continue;
   let a=sub(X,u);
   if(n+sum(a)<8||can(a,1))continue;
   function check(y,d){
     let w=add(b,p(y));
     if(can(w,4)||can(add(a,p(w)),2))return true;
     return d>0&&children(y,z=>check(z,d-1));
   }
   num++;
   if(!check(Y,4)){
     repairs++;
     function mid(w,e){return can(add(a,p(w)),2)||e>0&&children(w,z=>mid(z,e-1));}
     function more(y,d){return mid(add(b,p(y)),2)||d>0&&children(y,z=>more(z,d-1));}
     requireOK(more(Y,3));
   }
  }
 });
 residual+=num;
}
log(G,T,bad.length,M.join(','),exceptions,maxdepth,probes,failures.length,residual,repairs);
}
}
