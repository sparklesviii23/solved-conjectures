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
 function quick(v,t) {
  let s=v[r],odd=0;
  if(s>=t)return true;
  for(let i of N){s+=v[i]>>1;odd|=(v[i]&1)<<i;}
  if(s>=t)return true;
  for(let q=0;q<D.length;q++){
   let x=v[D[q]]>>1;
   if(!x)continue;
   for(let j of via[q])if(odd&(1<<j)){
    odd^=1<<j; s++;
    if(!--x) break;
   }
   s+=x>>1;
   if(x&1)odd|=1<<via[q][0];
   if(s>=t)return true;
  }
  return false;
 }
 const mem=new Map();
 function can(v,t) {
  if(quick(v,t))return true;
  const k=key(v)*8+t;
  if(!mem.has(k))mem.set(k,children(v,w=>can(w,t)));
  return mem.get(k);
 }
 for(let [m,t] of [[8,1],[10,2],[11,2],[12,2],[20,4]]) {
  vec(m,v=>{
   if((m===10||m===11)&&m-total(half(v))<=8)return;
   if(!can(v,t))throw Error("threshold "+JSON.stringify([G,label,m,t,v]));
  });
 }
 let pa=[],byM=[],exception=[],leaves=0,pairs=0;
 for(let m=0;m<8;m++)vec(m,a=>{if(!can(a,1))pa.push({v:a.slice(),m})});
 for(let m=10;m<20;m++){
  const start=exception.length;
  vec(m,b=>{
   if(quick(b,4))return;
   const h=half(b),s=total(h);
   if(m-s<=8||can(b,4))return;
   leaves++;
   const cur=[];
   for(let {v:a,m:n} of pa) {
    const o=n+m-16;
    if(o<=0||n+s>=12)continue;
    const w=plus(a,h);
    if(total(half(w))>=o||can(w,2))continue;
    cur.push({a,o,menu:new Map()});pairs++;
   }
   if(!cur.length)return;
   const vis=new Set(), packets=new Set();
   function dfs(v){
    const k=key(v);
    if(vis.has(k))return false;
    vis.add(k);
    let p=half(v),z=key(p);
    if(!packets.has(z)){
     packets.add(z);
     for(let i=cur.length-1;i>=0;i--){
      let {a,o,menu}=cur[i],w=plus(a,p),d=half(w);
      if(total(d)>=o||can(w,2)){cur[i]=cur[cur.length-1];cur.pop()}
      else menu.set(key(d),d);
     }
    }
    return cur.length===0||children(v,dfs);
   }
   dfs(b);
   for(const {a,o,menu} of cur){
    let g=[...menu.values()],mask=0;
    for(let i of N)if(g.some(d=>d[i]>0))mask|=1<<i;
    exception.push({a,b:b.slice(),o,g,mask});
   }
  });
  byM.push(exception.length-start);
 }
 const bad=[];
 let singles=0,both=0,unshared=0;
 for(let i=0;i<exception.length;i++){
  const e=exception[i];
  for(let {v:c,m} of pa)if(m===Math.max(0,8-e.o)){
   singles++;
   if(!e.g.some(d=>can(plus(c,d),1)))bad.push([e.a,e.b,c]);
  }
  for(let j=0;j<=i;j++) {
   let f=exception[j];both++;
   if(e.mask&f.mask)continue;
   unshared++;
   if(!e.g.some(d=>f.g.some(h=>can(plus(d,h),1))))throw Error("double "+JSON.stringify([G,label,e,f]));
  }
 }

 const expected=[[[0,0,0,1,1,0,1,1],[0,15,0,0,1,0,0,0],[1,0,0,1,0,0,1,1]],[[1,0,0,1,0,0,1,1],[0,15,0,1,1,0,1,1],[0,0,0,0,0,0,1,0]],[[1,0,0,1,0,0,1,0],[0,15,0,1,1,0,1,1],[0,0,0,0,0,0,1,1]]];
 if(G==="B"&&label===6){
  if(JSON.stringify(bad)!==JSON.stringify(expected))throw Error("wrong residuals");
  const [a,b]=bad[0], w=Array(8).fill(0);
  let e=exception.find(f=>key(f.a)===key(a)&&key(f.b)===key(b));
  for(let j of D)if(!e.g.some(d=>d[j]))throw Error("missing far-column delivery");
  let checked=0;
  function sibling(i=0){
   if(i===8){
    if(total(w)-total(half(w))===8){
     checked++;
     if(!can(w,2))throw Error("sibling "+JSON.stringify(w));
    }
    return;
   }
   for(let x=0;x<=(i===1?0:2*a[i]+1);x++){w[i]=x;sibling(i+1)}
  }
  sibling(); console.log("sibling stocks",checked);
  for(let [P,Q,C] of bad.slice(1)){
   const v=[...C,...P,...Q];
   for(let [i,j] of [[18,10],[18,10],[10,9],[9,15],[15,7],[7,5],[18,10],[18,10],[10,18],[18,17],[18,17],[17,23],[18,19],[18,19],[19,20],[20,12],[12,13],[23,21],[21,13],[13,5],[5,6]]){
    --i;--j;
    if(v[i]<2||!(Math.abs(i-j)===8||((i>>3)===(j>>3)&&A[i%8].includes(j%8))))throw Error("bad repair");
    v[i]-=2;v[j]++;
   }
   if(!v[r])throw Error("unsolved repair");
  }
 }else if(bad.length)throw Error("unexpected residual");
 console.log(JSON.stringify([G,label,pa.length,leaves,pairs,byM,exception.length,singles,both,unshared]));
}

function catalogue(){
 const map={L:[1,3,4,7],B:[1,3,4,6,7],C:[3,6]}, base="12 23 34 45 56 71 36 38 57 58", extra="13 47 67 78 46 48 68".split(" ");
 function edge(i,j){return 1<<(Math.max(i,j)*(Math.max(i,j)-1)/2+Math.min(i,j))}
 function code(str){return str.split(" ").reduce((z,e)=>z|edge(+e[0]-1,+e[1]-1),0)}
 const perm=[];
 function walk(p){if(p.length===8){perm.push(p);return;}for(let i of V)if(!p.includes(i))walk(p.concat(i))}
 walk([]);
 const span=[];
 for(let [G,roots] of Object.entries(map)){
  let edgesG=edges[G].split(" ").map(e=>[+e[0]-1,+e[1]-1]);
  for(let f of perm){
   let c=0,m=0;
   for(let [a,b] of edgesG)c|=edge(f[a],f[b]);
   for(let i of roots)m|=1<<f[i-1];
   span.push([c,m]);
  }
 }
 let count=0,rcount=0;
 for(let s=0;s<128;s++){
  const graph=[base,...extra.filter((e,i)=>(s>>i)&1)].join(" ");
  let c=code(graph),A=adj(graph),cover=0;
  for(let [m,r] of span)if((c&m)===m)cover|=r;
  if(!cover)continue;
  count++;
  for(let i of V){
   let near=V.every(j=>i===j||A[i].includes(j)||A[i].some(k=>A[k].includes(j)));
   if(near!==Boolean(cover&(1<<i)))throw Error("coverage "+JSON.stringify([s,i,cover]));
   if(near)rcount++;
  }
 }
 console.log("labelled supports", count, "easy targets",rcount)
 return map;
}

const map=catalogue();
for(let [G,roots] of Object.entries(map))for(let i of roots)test(G,i);
