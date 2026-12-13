"use strict";
const edges = {
 L:"12 23 34 45 56 67 71 36 38 47 57 58 78",
 B:"12 23 34 45 56 71 36 38 47 57 58 13",
 C:"12 23 34 45 56 71 36 38 67 78 57 58 46 48"
};
const V=[0,1,2,3,4,5,6,7];
function adj(str) {
 let A=V.map(()=>[]);
 for(const e of str.split(" ")) {let [u,v]=e.split("").map(t=>+t-1);A[u].push(v);A[v].push(u);}
 return A;
}
function test(G,label) {
 const A=adj(edges[G]), r=label-1, N=A[r], D=V.filter(i=>i!==r&&!N.includes(i));
 const via=D.map(i=>A[i].filter(j=>N.includes(j)));
 if(via.some(x=>!x.length))throw Error("ecc");
 const key=v=>v.reduce((k,x)=>32*k+x,0), total=v=>v.reduce((a,b)=>a+b,0),
       plus=(v,w)=>v.map((x,i)=>x+w[i]), half=v=>v.map(x=>x>>1);
 function vec(n,F,i=0,v=[]) {
  if(i===7){v[i]=n;F(v);return;}
  for(let t=0;t<=n;t++){v[i]=t;vec(n-t,F,i+1,v)}
 }
 function children(v,F) {
  for(let i=0;i<8;i++)if(v[i]>=2){
   v[i]-=2;
   for(let j of A[i]){
    v[j]++; let ok=F(v); v[j]--;
    if(ok){v[i]+=2;return true}
   }
   v[i]+=2;
  }
  return false;
 }

 const dp=new Map();
 function any(v,t){
  if(v[2]>=t||v[4]>=t||v[5]>=t)return true;
  const k=key(v)*8+t;
  if(!dp.has(k))dp.set(k,children(v,w=>any(w,t)));
  return dp.get(k)
 }
 function can(v){return v[r]!==0||children(v,can)}
 let passive=0,singletons=0;
 const attempt=Array(8).fill(0);
 function passiveScan(i=0){
  if(i===8){
   if(total(attempt)-total(half(attempt))!==8)return;
   passive++;
   if(any(attempt,2))return;
   if(attempt.some(x=>x!==1))throw Error("passive residual");
   singletons++;return;
  }
  for(let n=0;n<=3;n++){attempt[i]=n;passiveScan(i+1)}
 }
 passiveScan();
 const pa=[];
 for(let m=0;m<8;m++)vec(m,a=>{if(!can(a))pa.push(a.slice())});
 let seen=0,pairs=0,res=0;
 for(let m=10;m<20;m++){
  vec(m,b=>{
   if([2,4,5].some(i=>b[i]+A[i].reduce((z,j)=>z+(b[j]>>1),0)>=4))return;
   if(m-total(half(b))<=8||any(b,4))return;
   seen++;
   for(let a of pa) {
    const o=total(a)+m-16;
    if(o<0)continue;
    pairs++;
    const visited=new Set()
    function ok(v){
     let k=key(v);
     if(visited.has(k))return false;
     visited.add(k);
     const w=plus(a,half(v));
     if(any(w,2)||total(half(w))>o)return true;
     return children(v,ok)
    }
    if(!ok(b))throw Error("active residual "+JSON.stringify([a,b]));
   }
  });
 }
 console.log(passive,singletons,pa.length,seen,pairs);
}
test("B",6);
