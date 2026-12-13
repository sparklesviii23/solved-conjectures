// node check08.js — no dependencies. Rows use labels 1..8, indices 0..7.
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

for(const j of [0,2,3,4,6]){
  const memo=new Map();
  function get(v,t){
    if(v[j]>=t)return true;
    const k=key(v)*4+t;
    if(!memo.has(k))memo.set(k,children(v,w=>get(w,t)));
    return memo.get(k);
  }
  let tests=0;
  vec(8,v=>{if(!get(v,1))throw Error("class 0");});
  for(let n=10;n<=15;n++)vec(n,v=>{
    if(n-sum(p(v))<=8)return;
    if(!get(v,2))throw Error("gift"); tests++;
  });
  log("loan column",j+1,tests);
}
for (const T of [3,4,7]){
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
// L1 thresholds for the chosen target; greater stock is handled by discarding.
for (const [n,t] of [[8,1],[10,2],[11,2],[12,2],[16,3],[20,4]]) {
  let tested=0;
  vec(n,v=>{
    if ((n===10 || n===11) && n-sum(p(v))<=8) return;
    if (!can(v,t)) throw Error("base threshold failed");
    tested++;
  });
  log("threshold",n,t,tested);
}
const as=[];
for (let n=0;n<=7;n++) vec(n,v=>{if (!can(v,1)) as.push(v.slice());});
const except=[];
let candidates=0, active=0, byMass=[];
for (let n=10;n<=19;n++) {
  const start=except.length;
  vec(n,b=>{
    const hb=p(b), m=sum(hb);
    if (n-m<=8 || greedy(b)>=4) return;
    active++;
    if(b[5]>b[7]) return;
    const cand=[];
    for (const a of as) {
      const x=sum(a), o=x+n-16;
      if (o<=0 || x+m>=12) continue;
      const w=add(a,hb);
      if (sum(p(w))>=o || can(w,2)) continue;
      candidates++;

      cand.push({a,o,gives:new Map()});
    }
    if (!cand.length) return;
    const seen=new Set(), masked=new Set();
    function visit(v) {
      const k=key(v);
      if (seen.has(k))return false;
      seen.add(k);
      const h=p(v), z=key(h);
      if(!masked.has(z)){
        masked.add(z);
        for(let i=cand.length-1;i>=0;i--){
          const {a,o,gives}=cand[i];
          const w=add(a,h),d=p(w);
          if(sum(d)>=o || can(w,2)){cand[i]=cand[cand.length-1];cand.pop();continue;}
          gives.set(key(d),d);
        }
      }
      return !cand.length || children(v,visit);
    }
    visit(b);
    for(const {a,o,gives} of cand){
      except.push({a,b:b.slice(),o,g:[...gives.values()]});
      if(b[5]<b[7]){
        const swap=([A,B,C,D,E,F,G,H])=>[A,B,C,D,E,H,G,F];
        except.push({a:swap(a),b:swap(b),o,g:[...gives.values()].map(swap)});
      }
    }
  });
  byMass.push(except.length-start);log(n,except.length);
}
log("parents, leaves after greedy, candidate pairs, exceptions",as.length,active,candidates,except.length);
log("exceptions by mass from 10 to 19",JSON.stringify(byMass));

const as2=[], bs=[];
for(let n=0;n<16;n++)vec(n,v=>{
 if(can(v,3))return;
 let k=can(v,2)?2:can(v,1)?1:0,u=p(v),d=8-n+sum(u);
 if(k<2)as2.push({v:v.slice(),k,d});
 bs.push({v:v.slice(),u,k,d});
});
const le=(a,b)=>a.every((x,i)=>x<=b[i]);
const sub=(a,b)=>a.map((x,i)=>x-b[i]);
let cold=0;
for(const {v:X,d:D} of as2)for (const {v:b,u,k,d} of bs){
 if(d+D>=1||!le(u,X))continue;
 const a=sub(X,u);
 if(k>=1&&can(a,1))continue;
 let direct=false;
 for(let i=0;i<8;i++){
   if(i===1)continue;
   const bright=b.slice();bright[i]++;
   const seen=new Set();
   function win(v){
     let h=key(v);if(seen.has(h))return false;
     seen.add(h);return can(add(a,p(v)),2)||children(v,win);
   }
   if(win(bright)){direct=true;break;}
 }
 if(direct)continue;
 const gives=new Map(), seen=new Set();
 function visit(v){
   if(seen.has(key(v)))return false;seen.add(key(v));
   const w=p(add(a,p(v)));gives.set(key(w),w);return children(v,visit);
 }
 visit(b);
 const o=sum(a)+sum(b)-15;
 if(o<=0)throw Error("bad exception excess");
 cold++;except.push({a,b,o,g:[...gives.values()]});
}
log("target / unsolved for 2 / unsolved for 3 / cold exceptions",T,as2.length,bs.length,cold);
 let residual=0, scenarios=0,fail=0;
for (let i=0;i<except.length;i++) for (let j=-1;j<=i;j++) {
  const f=except[i], s=j<0?{o:0,g:[Array(8).fill(0)]}:except[j];
  const rem=j<0?Math.max(0,8-f.o):0;
  scenarios++;
  for (const c of as) {
    if (sum(c)!==rem) continue;
    residual++;
    if (!f.g.some(v=>s.g.some(w=>can(add(add(c,v),w),1)))) {
      throw Error("pair closure failed")
    }
  }
}
log("scenarios and residuals and failures",scenarios,residual,fail);


}
