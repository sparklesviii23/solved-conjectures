// node corner43.js — no dependencies. Rows use labels 1..8, indices 0..7.
"use strict";
const log=(...args)=>console.log(...args);
const edges = "12 23 34 45 56 71 36 38 47 57 58 13".split(" ");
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
for(let x of bad)pieces(x,(g,d)=>{let h=sh(d),r=sum(p(d));L0[h][r]=Math.max(L0[h][r],sum(g)+1);if(g[1])L1[h][r]=Math.max(L1[h][r],sum(g)+1);if(!g[4])L4[h][r]=Math.max(L4[h][r],sum(g)+1)});
requireOK(bad.length===6152 && L0[0][0]===16);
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

requireOK(ctr===200442);
log("F2, tested X, possible X:", bad.length,bad.length*256,ctr);

const badkey=new Set(bad.map(key)), v1=bad.filter(z=>!can(z,1));
function add(a,b){return a.map((t,i)=>t+b[i])}
let need1=new Map();
for(let W of v1)pieces(W,(H,G)=>need1.set(key(H),Math.max(sum(G),need1.get(key(H))??-1)));
let groups=new Map();
function group(h,d){let k=h+10*d;if(!groups.has(k))groups.set(k,bad.filter(x=>sh(x)===h&&sum(p(x))===d).map(x=>[x,p(x)]));return groups.get(k)}
let pairs=new Map();
function maxC(ha,da,hf,df) {
 const k=[ha,da,hf,df].join();if(pairs.has(k))return pairs.get(k);
 let A=group(ha,da),F=group(hf,df),sol=-1;
 outer:for(let [aa,pa] of A)for(let [ff,pf] of F){
    let U=add(aa,pf),V=add(ff,pa);
    if(!badkey.has(key(U))||!badkey.has(key(V)))continue;
    let r=Math.min(need1.get(key(add(pa,pf)))??-1,need1.get(key(p(U)))??-1,need1.get(key(p(V)))??-1);
    if(r<=sol)continue;
    if(children(aa,w=>!badkey.has(key(add(ff,p(w)))))||children(ff,w=>!badkey.has(key(add(aa,p(w))))))continue;
    sol=r;
    if(sol===7-da-df)break outer;
 }
 pairs.set(k,sol);return sol;
}

function cells(q,f) {
 let l=[];
 for(let h=0;h<=16;h++)for(let d=Math.max(0,h-8);d<=h;d++){
   let x=M[h+d+q]?.slice(h,h+q+1)??[];
   let r=Math.max(-1,...x);
   if(f>=0){
    x=M1[h+d+q-f]?.slice(h,h+q-f+1)??[];
    r=Math.min(r,Math.max(-1,...x))
   }
   if(r<0)continue;
   let t=16,u=15-d;
   for(let j=d;j>=0;j--){
     if(L0[h-j][d-j]<=q||f>=0&&Math.max(1,L1[h-j][d-j])<=q-f){
      t=j;u=Math.min(u,7-j);break;
     }
   }
   l.push({h,d,r,u,a:L0[h][d],g:Math.max(1,L1[h][d]),l:L4[h][d]});
 }
 return l;
}

function lose(m,n,w,t,low){
 return (w>=29&&m<=31)||m<24+(w>=12?(w-3)>>2:0)||(low&&m<=25&&n>=17&&t>=14);
}
const stats=Array(8).fill(0),jj=cells(0,-1);
for(let a=0;a<32;a++)for(let v=0;v<=8;v++){
 let f=v<3&&v<a?v:-1;
 let U=cells(a,f);
 let extras=Array.from({length:16},(_,i)=>cells(a+i,f));
 let get=(i,t)=>extras[i].find(z=>z.d===t.d&&z.h===t.h);
 for(let c=0;c<=15&&c+a<32;c++){
  const V=extras[c],J=jj.filter(z=>z.d===c); 
  if(!J.length||!V.length||!U.length)continue;
  for(let i=0;i<U.length;i++)for(let k=i;k<U.length;k++){
    let x=U[i],y=U[k],d0=x.d+y.d;
    if(d0>15||x.u<y.d||y.u<x.d)continue;
    if(x.a+y.a<=a||f>=0&&Math.min(x.a+y.g,y.a+x.g)<=a-f)continue;
    for(let z of V){
      if(z.u<d0||x.u<y.d+z.d||y.u<x.d+z.d)continue;
      if(x.a+Math.max(0,z.a-c)<=a||y.a+Math.max(0,z.a-c)<=a)continue;
      if(f>=0&&(x.g+Math.max(0,z.a-c)<=a-f||y.g+Math.max(0,z.a-c)<=a-f||x.a+Math.max(1,z.g-c)<=a-f||y.a+Math.max(1,z.g-c)<=a-f))continue;
      let d=d0+z.d;
      let b=Math.min(x.r,y.r,z.r,x.u-y.d-z.d,y.u-x.d-z.d,z.u-d0);
      if(b<0)continue;
      let bf=Math.min(z.r,b+d0,Math.floor((15-z.d+8)/2));
      let L=56+v-a-x.h-y.h-z.h-bf, tt=Math.min(x.l,y.l);
      if(!lose(L,2*c+8+a+z.d,Math.min(23,2*c+1)+Math.min(5,a)+z.d,2*c+2+a+z.d,Math.min(x.l+y.l,tt+Math.max(0,z.l-c))>a-1))continue;
      function canmove(t,k){
        let q=k===z?c:0;
        for(let i=1;i<=t.d;i++){
          if(L0[t.h-i][t.d-i]>(t===z?c:0))break;
          let m=a+Math.max(0,Math.ceil((i-v)/2));
          if(k.a<=m+q||f>=0&&k.g<=a+q-f+Math.max(0,Math.ceil((i-8)/2))||v===0&&k.g<=a+q+1+Math.max(0,Math.ceil((i-1-8)/2)))return true;
        }
        return false;
      }
      if(canmove(x,y)||canmove(x,z)||canmove(y,x)||canmove(y,z)||canmove(z,x)||canmove(z,y))continue;
      stats[0]++;
      for(let j of J){
        let e=j.r; if(j.h===8&&!c)e=Math.min(e,8);
        let LC=56+v-a-j.h-e-x.h-y.h;
        let LA=56+v-a-j.h-Math.min(9,e+c)-z.h;
        let rem=56+v-a*2-j.h-c-x.h-y.h-z.h-d;
        if(rem<0||rem>7+Math.min(15-c,e*2)+Math.min(b*2,15-d))continue;
        function chains(hA,hF,cap=23) {
          let y5=Math.min(5,a),t=cap===3?1:16,cz=Math.min(c,t),cd=Math.min(z.d,t);
          let lw=Math.min(x.l+y.l,tt+z.l)>a-1;
          let alt=LA+Math.min(9,e+c)-hA;
          return lose(L+bf-Math.min(bf,hF),j.h+c+a+z.d,Math.min(cap,2*c+1)+y5+cd,2*Math.min(cap,c+1)+a+Math.min(z.d,2*t),Math.min(x.l+y.l,tt+Math.max(0,z.l-c))>a-1)
           &&lose(LC+e-Math.min(e,hA),z.h+z.d+a+c,Math.min(cap,2*z.d+1)+y5+cz,2*Math.min(cap,z.d+1)+a+Math.min(c,2*t),Math.min(x.l+y.l,tt+Math.max(0,z.l-Math.max(0,c-1)))>a-1)
           &&lose(alt-x.h,y.h+y.d+a,Math.min(cap,2*y.d+1)+y5,2*Math.min(cap,y.d+1)+a,lw)
           &&lose(alt-y.h,x.h+x.d+a,Math.min(cap,2*x.d+1)+y5,2*Math.min(cap,x.d+1)+a,lw);
        }
        if(!chains(Math.min(9,e+c),9))continue;
        let jj0=get(0,j),jj1=get(z.d,j),z0=get(0,z);if(!jj0||!jj1||!z0)continue;
        stats[1]++;
        for(let hA=0;hA<=Math.min(e+c,9);hA++)for(let dA=Math.max(0,hA-8,c-hA);dA<=hA;dA++){
          if(hA+dA>15||hA+dA>2*e+c||hA+dA>rem+c)continue;
          for(let hF=0;hF<=Math.min(b+d,9,bf+z.d);hF++)for(let dF=Math.max(0,hF-8,d-hF);dF<=hF&&dF+dA<=7;dF++){
            if(hF+dF>15||hF+dF>2*b+d)continue;
            let A=hA+dA-c,F=hF+dF-d,C=rem-A-F;
            if(C<0||C+dA+dF>7||dF>=L0[hA][dA]||dA>=L0[hF][dF])continue;
            if(!chains(hA,hF))continue;
            let u=Math.max(0,dF-z.d,F+d0-bf),uA=Math.max(0,dA-c,A-e);
            if(A+dF>jj0.u||A+u>jj1.u||hA-c>jj1.r)continue;
            if(F+d0+uA>z.u||F+d0+dA>z0.u||hF-z.d>z.r)continue;
            if(F+x.d+z.d+dA>y.u||F+y.d+z.d+dA>x.u||hF-x.d>x.r||hF-y.d>y.r)continue;
            stats[2]++;
            if(C>maxC(hA,dA,hF,dF))continue;
            stats[3]++;
            requireOK(dA===0&&dF===0);
            if(!chains(hA,hF,3))continue;
            stats[4]++;
            requireOK(x.h>=9&&y.h>=9);
          }
        }
      }
    }
  }
 }
}
log("profiles before and after screens:",stats,"parent profiles:",pairs.size);
}
