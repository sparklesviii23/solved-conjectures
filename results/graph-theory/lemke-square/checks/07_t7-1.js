// node check17.js — no dependencies. Rows use labels 1..8, indices 0..7.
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
// Send 2 via 1 and 3 first to odd entries in 4,6,8 then the rest to 4.
function greedy([a,b,c,d,e,f,g,h]) {
 const u=c>>1, odd=(d&1)+(f&1)+(h&1);
 return g+((a+(b>>1))>>1)+(d>>1)+(e>>1)+(f>>1)+(h>>1)+((u+Math.min(u,odd))>>1);
}
const memo=new Map();
function can(v,t) {
  if (greedy(v)>=t) return true;
  const k=8*key(v)+t;
  if (!memo.has(k)) memo.set(k,children(v,w=>can(w,t)));
  return memo.get(k);
}
// L1 thresholds for target 7; greater stock is handled by discarding.
for (const [n,t] of [[8,1],[10,2],[11,2],[12,2],[20,4]]) {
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
    if(b[3]>b[5] || b[5]>b[7]) return;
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
      const seenImage=new Set();
      for(const [i,j,k] of [[3,5,7],[3,7,5],[5,3,7],[5,7,3],[7,3,5],[7,5,3]]){
        const swap=v=>[v[0],v[1],v[2],v[i],v[4],v[j],v[6],v[k]];
        const im=swap(b);
        if(seenImage.has(key(im)))continue;
        seenImage.add(key(im));
        except.push({a:swap(a),b:im,o,g:[...gives.values()].map(swap)});
      }
    }
  });
  byMass.push(except.length-start);log(n,except.length);
}
log("parents, leaves after greedy, candidate pairs, exceptions",as.length,active,candidates,except.length);
log("exceptions by mass from 10 to 19",JSON.stringify(byMass));

const masks=[];
let singles=0;
for (const f of except) {
  // a direct gift to a neighbor
  masks.push([0,3,4,5,7].reduce((x,i)=>x+(f.g.some(v=>v[i]>0)?1<<i:0),0));
  const rem=Math.max(0,8-f.o);
  for (const c of as) {
    if(sum(c)!==rem) continue;
    singles++;
    if(!f.g.some(v=>can(add(c,v),1))) throw Error("failed single");
  }
}
log("singles",singles);
let pairs=0,unshared=0;
for (let i=0;i<except.length;i++) for(let j=0;j<=i;j++) {
  pairs++;
  if (masks[i]&masks[j]) continue; // two pebbles at a common neighbor suffice
  unshared++;
  const f=except[i],s=except[j];
  if(!f.g.some(v=>s.g.some(w=>can(add(v,w),1)))) throw Error("failed pair");
}
log("all empty-center pairs, of which unshared",pairs,unshared);

