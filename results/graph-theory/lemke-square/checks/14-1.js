// node check14.js — no dependencies. Rows use labels 1..8, indices 0..7.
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

function greedy([a,b,c,d,e,f,g,h]) {

   const u=(e>>1)+(g>>1), odd=(d&1)+(f&1)+(h&1);
   return c+((b+(a>>1))>>1)+(d>>1)+(f>>1)+(h>>1)+((u+Math.min(u,odd))>>1);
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
log("bad rows",bad.length);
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
log("M",M);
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
 log('d,pairs,tried,basefail,rows',d,pairs,tried,basefail,rows)
}
log("leftovers",failures);
for(const {d,x,y,row:Y} of failures){
 const q=p(Y)[0];requireOK(d===10&&x===5&&y===5&&q>=11&&sum(p(Y))===q);
 requireOK(2*M[6]<=q&&sum(Y)<=31);
 let num=0;
 // One incident leaf b and its parent a; if |b|+q>=20 the leaf already solves.
 for(let n=5;n+q<=19;n++)vec(n,b=>{
  if(sh(b)<5)return;
  let v=simple(b,0,q),u=p(v);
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
   requireOK(check(Y,4));
  }
 });
 log("single-branch residual tests",q,num)
}
log("all checks pass");

