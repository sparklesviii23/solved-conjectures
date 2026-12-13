// node corner44.js — no dependencies. Rows use labels 1..8, indices 0..7.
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
let ctr=0;const m5=Array.from({length:40},()=>Array.from({length:40},()=>Array(40).fill(100)));
for(const a of bad) for(let m=0;m<256;m++){
 const x=a.map((z,i)=>2*z+((m>>i)&1)), n=sum(x), h=sh(x);
 const r=R(x); if(r<0)continue;ctr++;requireOK(n<=31&&h<=16);
 m5[n][h][r]=Math.min(m5[n][h][r],x[4]); M[n][h]=Math.max(r,M[n][h]);if(x[1])M1[n][h]=Math.max(r,M1[n][h]);
}

requireOK(ctr===200442);
log("F2, tested X, possible X:", bad.length,bad.length*256,ctr);
const bonusAt=x=>x<12?0:(x-3)>>2;
const low=true;

let stat=[0,0,0,0,0,0,0,0,0],left=[],all=[];
for(let b=0;b<=9;b++){
 const T=[];
 for(let h=0;h<=16;h++)for(let d=Math.max(0,h-8);d<=h&&d+b<=15;d++){
    const alt=[];
    const ok=(q,marked=false)=>{
      let n=h+d+q;
      return n<=31&&(marked?M1:M)[n].some((r,k)=>r>=b&&k>=h&&k<=Math.min(h+q,(n+8)>>1));
    };
    for(let q=0;q<32;q++){
      let row=[];
      for(let f=-1;f<=2;f++){
        if(f>=q||!ok(q)||f>=0&&!ok(q-f,true)){row.push(-1);continue}
        let lim=15-b;
        for(let i=0;i<=d;i++){
          if(L0[h-i][d-i]<=q||f>=0&&L1[h-i][d-i]<=q-f)
            lim=Math.min(lim,7-b+d-i);
        }
        row.push(lim);
      }
      alt.push(row);
    }
    T.push({h,d,a:L0[h][d],g:Math.max(1,L1[h][d]),r:L4[h][d],alt,m:8-h+d});
 }
 for(let Q=0;Q<=31;Q++){
   const U=T.filter(x=>x.alt[Q][0]>=x.d);
   for(let i=0;i<U.length;i++)for(let j=i;j<U.length;j++){
    const x=U[i],y=U[j],d=x.d+y.d;
    if(x.a+y.a<=Q||d>Math.min(x.alt[Q][0],y.alt[Q][0]))continue;
    for(let z of T){
     const e=z.d,q=Q-e,dt=d+e;
     if(e>Q||dt+b>15||z.alt[d][0]<e)continue;
     stat[0]++;
     const L0min=56-b-x.h-y.h-z.h-Q;
     if(L0min>=32)continue;
     for(let c=0;c<=q;c++){
       const a=q-c, w=2*c+1+Math.min(a,5)+d,wAny=2*c+1+a+d;
       const k=a+d;
       if(k>31||z.alt[k][0]<e)continue;
       if(x.a+z.a<=q+y.d&&x.a<=q&&z.a<=a+y.d)continue;
       if(y.a+z.a<=q+x.d&&y.a<=q&&z.a<=a+x.d)continue;
       let lower=L0min+c; 
       for(let v=0;v<=8;v++){
          const L=lower+v+Math.max(0,e+b-9);
          if(L>=32)break;
          if(L>=24+bonusAt(w)&&w<29&&(!low||L>25||wAny<13||2*c+8+a+d<17))continue;
          if(v<=2&&a>v&&(x.alt[Q][1+v]<d||y.alt[Q][1+v]<d||z.alt[k][1+v]<e||x.g+y.a<=Q-v||y.g+x.a<=Q-v))continue;
          stat[1]++;
          if(L>=24+bonusAt(w)&&w<29&&q-1>=x.r+y.r){stat[2]++;continue}
          if(b===9&&x.h===8&&y.h===8&&z.h===8&&dt===0){stat[3]++;continue}
          let win=false;
          for(let [m,n] of [[x,y],[y,x]]){
           for(let u=0;u<=m.d;u++){
             let mm=L0[m.h-u][m.d-u];
             for(let t=0;t<=e;t++){
               let zz=L0[z.h-t][e-t]; 
               if(Math.max(0,mm-c-t)+Math.max(0,zz-n.d-u)<=a)win=true;
             }
             let bonus=Math.max(0,Math.ceil((u-v)/2));
             if(mm+n.a<=Q+bonus)win=true;
           }
          }
          if(win){stat[4]++;continue}
          for(let s=1;s<=e;s++){
           let ls=lower+v+Math.max(0,Math.ceil((s-v)/2))+Math.max(0,e-s+b-9);
           let ws=2*c+1+d+Math.min(a+Math.ceil(s/2),Math.floor((11+s)/2));
           let upper=25-lower-v-Math.max(0,e-s+b-9), tt=Math.min(s,upper), wanys=wAny+tt;
           if(ls>=24+bonusAt(ws)&&(ws<29||ls>31)&&(!low||ls>25||wanys<13||2*c+8+a+d+tt<17||Math.max(q-1,q+s-3)>=x.r+y.r))win=true;
          }
          if(win){stat[5]++;continue}
          for(let [m,n] of [[x,y],[y,x]]){
           for(let t=0;t<=e;t++){
             const zz=L0[z.h-t][e-t];
             let m0=m.g;
             // s packets z to Y and turn mass-odd guarantee
             for(let s=1;s<=t;s++){
              if(8-v+a>=10||L0[8-v+a][a]<=s){
               if(c+t-s+1>=m0&&zz<=n.d)win=true
              }
             }
           }
          }
          if(win){stat[6]++;continue}
          if(low)for(let s=0;s<=e;s++){
            let ls=lower+v+Math.max(0,Math.ceil((s-v)/2))+Math.max(0,e-s+b-9);
            let ws=2*c+1+d+Math.min(a+Math.ceil(s/2),Math.floor((11+s)/2));
            if(ls<24+bonusAt(ws)||ws>=29)continue;
            function possible(m,q,p5){
              let N=m.h+m.d+q, cap=2*m.d+1+p5;
              return m5[N].some((row,h)=>h>=m.h&&row.some((p,r)=>r>=b&&p<=cap))
            }
            if(!possible(x,Q,Math.min(e+1,e-s+3))||!possible(y,Q,Math.min(e+1,e-s+3))||!possible(z,k,d+1)){win=true;stat[7]++;break}
            if(v<=2&&a>v&&q-v>=x.g+y.r&&q-v-2>=y.r){win=true;stat[8]++;break}
          }
          if(win)continue;
          if(!low)throw Error("C chain classification error");let item=[a,c,v,b,x.h,x.d,y.h,y.d,z.h,z.d,L,w];
          left.push(item)
       }
     }
    }
   }
 }
}
log(stat,left.length,left.slice(0,20));requireOK(!left.length);
}
