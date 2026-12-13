// node corner20.js — no dependencies. Rows use labels 1..8, indices 0..7.
"use strict";
const log=(...args)=>console.log(...args);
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


vec(8,v=>requireOK(can(v,1)));
function pieces(r,f,i=0,A=[],B=[]){
 if(i===8)return f(A,B);
 for(let a=0;a<=r[i];a++){A[i]=a;B[i]=r[i]-a;if(pieces(r,f,i+1,A,B))return true}
 return false;
}
const needG=new Map();
for(const b of bad)pieces(b,(u,v)=>{needG.set(key(u),Math.max(1+sh(v),needG.get(key(u))||0))});
const need=u=>needG.get(key(u))||0;




let M1=Array.from({length:40},()=>Array(40).fill(-1)),L0=Array.from({length:17},()=>Array(17).fill(0)),L1=L0.map(a=>a.slice());
let L4=L0.map(a=>a.slice());
for(let x of bad)pieces(x,(g,d)=>{let h=sh(d),r=sum(p(d));L0[h][r]=Math.max(L0[h][r],sum(g)+1);if(g[1])L1[h][r]=Math.max(L1[h][r],sum(g)+1);if(g[3]===sum(g))L4[h][r]=Math.max(L4[h][r],sum(g)+1)});
requireOK(bad.length===5830 && L0[0][0]===16);
const E=[0,0,0,1,9,1,1,1];
for(const x of bad){
  requireOK(sh(x)<=8||key(x)===key(E));
  let deficit=8-sum(x)+2*sum(p(x));
  if(deficit<=2)requireOK(sum(p(x))<=deficit)
}
requireOK(L4[6][1]<=5&&L4[5][0]<=7);

let M=Array.from({length:40},()=>Array(40).fill(-1)), examples=Array(40);
const table=new Map();
const key64=v=>v.reduce((k,x)=>64*k+x,0);
function R(x){if(greedy(x)>=4)return -1;let k=key64(x);if(table.has(k))return table.get(k);let r=need(p(x))-1; if(r>=0)children(x,w=>(r=Math.min(r,R(w)),r<0));table.set(k,r);return r;}
let ctr=0;
for(const a of bad) for(let m=0;m<256;m++){
 const x=a.map((z,i)=>2*z+((m>>i)&1)), n=sum(x), h=sh(x);
 const r=R(x); if(r<0)continue;ctr++;requireOK(n<=31&&h<=16);
 M[n][h]=Math.max(r,M[n][h]);if(x[1])M1[n][h]=Math.max(r,M1[n][h]);
}

requireOK(ctr===196356);
log("F2, tested X, possible X:", bad.length,bad.length*256,ctr);
const bonusAt=x=>x<12?0:(x-3)>>2;
const stats=[0,0,0,0,0,0,0,0,0];
const residual=new Set();
for(let q=0;q<32;q++)for(let f=-1;f<=2;f++){
  if(f>=q)continue;
  const marked=f>=0, qf=q-f;
  for(let b=0;b<=9;b++){
    const U=[];
    for(let h=0;h<=16;h++)for(let d=Math.max(0,h-8);d<=h&&d+b<=15;d++){
      const n=h+d+q;
      function admissible(table,m,t){
        return m<=31&&table[m].some((r,k)=>r>=b&&k>=h&&k<=Math.min(h+t,(m+8)>>1));
      }
      if(!admissible(M,n,q)||marked&&!admissible(M1,n-f,qf))continue;
      let lim=15-b;
      for(let i=0;i<=d;i++){
        if(L0[h-i][d-i]<=q||marked&&L1[h-i][d-i]<=qf)
          lim=Math.min(lim,7-b+d-i);
      }
      if(lim<d) continue;
      U.push({h,d,a:L0[h][d],g:Math.max(1,L1[h][d]),lim})
    }
    function clash(x,y){return x.a+y.a<=q||marked&&(x.g+y.a<=qf||x.a+y.g<=qf)}
    for(let i=0;i<U.length;i++)for(let j=i;j<U.length;j++){
      const x=U[i],y=U[j]; if(clash(x,y))continue;
      for(let k=j;k<U.length;k++){
        const z=U[k]; if(clash(y,z)||clash(x,z))continue;
        const d=x.d+y.d+z.d; if(d>Math.min(x.lim,y.lim,z.lim))continue;
        stats[0]++;
        for(let c=0;c<=q;c++){
          const a=q-c;
          // f=-1 means there is no guarantee of a marked gift.
          // In that case v ranges from min(a,3) to 8.
          if(marked && a<=f)continue;
          for(let v=marked?f:Math.min(a,3);v<=(marked?f:8);v++){
          const L=56+v-b-x.h-y.h-z.h-a;
          const w=2*c+1+Math.min(a,5)+d;
          const wAny=2*c+1+a+d;
          stats[1]++;
          if(L<24+bonusAt(w)){
            if(b===9&&x.h===8&&y.h===8&&z.h===8&&d===0){stats[2]++;continue}
            // z spends s pairs on row 5 while still able to give one to B.
            const s=z.h-10;
            if(s>=2&&z.d>=9&&y.a<=1){stats[3]++;continue}
            if(s>=0&&s<=z.d&&Math.ceil((s-v)/2)>=y.a){stats[4]++;continue}
            throw Error("uncovered: "+JSON.stringify({a,c,v,b,x,y,z,L,w}));
          }
          if(w>=29&&L<=31)throw Error("high residual");
          if(L===24&&wAny>=15){
            stats[5]++;
            residual.add([a,c,v,b,x.h,x.d,y.h,y.d,z.h,z.d].join(","));
            requireOK(15-(2*c+1)-d>=L4[x.h][x.d]+L4[y.h][y.d]);
          }
          }
        }
      }
    }
  }
}
log("profiles, assignments, E, pair transfer, odd transfer, low:",stats.slice(0,6));
log("low profiles:",Array.from(residual));
}
