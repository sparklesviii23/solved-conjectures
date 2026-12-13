const W={"22":[[[0,10000],[0,20000],[15567,0],[7784,7784],[3892,3892],[6811,7708],[0,0],[7784,7784],[3892,2185],[7784,7784],[3892,3783],[1946,1946],[1946,1946],[1946,1946],[1946,1946],[0,0],[0,15567],[0,7784],[973,3892],[0,1946],[4865,3406],[0,0],[4865,3892]],[[0,0],[16782,0],[0,11610],[0,0],[0,0],[0,0],[0,0],[0,0],[7500,0],[5987,0],[5987,0],[6744,3750],[6744,3750],[6744,3750],[2680,3750],[15000,15000],[11610,0],[15001,7217],[7500,7500],[4064,3750],[7500,7500],[7500,7500],[7500,7500]],[[8391,0],[0,0],[0,8391],[0,0],[0,0],[0,0],[2098,0],[0,0],[2098,2098],[4196,4196],[2098,0],[525,1049],[525,1049],[0,1049],[525,1049],[2098,4196],[8391,2825],[4196,4196],[2098,2098],[525,1049],[1049,2098],[2098,2098],[1049,2098]],[[1610,0],[3219,0],[1610,0],[805,805],[202,403],[805,0],[805,805],[805,805],[0,0],[0,0],[0,0],[202,202],[202,202],[0,202],[202,202],[0,0],[0,1610],[0,805],[403,403],[202,202],[403,403],[403,403],[403,403]],[[0,0],[0,20000],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0]],[[0,0],[0,0],[0,0],[0,0],[914,0],[0,0],[0,0],[0,0],[8620,9397],[7629,0],[6163,9113],[5660,3729],[0,1767],[4807,3608],[6022,4148],[4146,3320],[2418,11424],[2035,8022],[4572,11066],[7362,5637],[6008,5614],[6522,5756],[3055,5745],[3107,3770],[7578,0],[2440,3664],[1990,815],[0,692],[1996,1204],[1919,1371],[2611,1233],[23484,21951],[44794,22023],[22459,635],[12111,11429],[3867,5733],[12455,11373],[11338,11176],[11617,11363]],[[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0]],[[2825,0],[20000,0],[10000,10000],[9318,9318],[1553,4659],[9318,9318],[805,0],[9318,9318],[0,0],[0,0],[0,9318],[0,4659],[3106,2330],[0,4659],[707,707],[4659,4659],[0,0],[0,0],[986,493],[3106,2330],[3106,2330],[0,354],[1553,2330],[0,0],[0,18989],[0,0],[4659,4659],[3106,2330],[4659,4659],[707,707],[4659,4659],[0,0],[0,18989],[986,9318],[4659,4659],[1553,2330],[4659,4659],[707,707],[4659,4659]]]};

const E="12 23 34 45 56 67 71 36 38 47 57 58 78".split(" "), g=Array.from({length:8},()=>[]);
for(const [a,b] of E) g[a-1].push(b-1),g[b-1].push(a-1);
const G=Array.from({length:64},(_,i)=>g[i>>3].map(x=>8*x+(i&7)).concat(g[i&7].map(x=>(i&~7)+x)));
function distance(y){const d=Array(64).fill(99), queue=[y];d[y]=0;for(const u of queue)for(const v of G[u])if(d[v]===99)d[v]=d[u]+1,queue.push(v);return d;}
const D=G.map((_,y)=>distance(y));
const V=G.map((_,i)=>i);
function id(i){return ''+((i>>3)+1)+((i&7)+1)}

const scale=10000;
function cone(r,u,wtlist,mode,cover) {
 const d=D[r], y=V.find(x=>d[x]===6),S=V.filter(x=>x!==y&&d[x]===D[x][u]+1);
 const children=V.map(()=>[]), wt=[];
 for(const x of S){
   wt[x]=wtlist[S.indexOf(x)];if(wt[x].length!==2||wtlist.length!==S.length)throw Error("wrong list");for(let j=0;j<2;j++){let v=wt[x][j];if(!Number.isInteger(v)||v<0||v>100000)throw Error("weight");cover[x][j]+=v;}
   if(x===u)continue;
   const opts=G[x].filter(v=>d[v]+1===d[x]&&S.includes(v));
   const rank=v=>(mode&1?-1:1)*(mode&2?8*(v%8)+(v>>3):v);
   const p=opts.sort((a,b)=>rank(a)-rank(b))[0];children[p].push(x);
 }
 function insert(map,a,z){const k=a.join(),old=map.get(k);if(!old||z>old[1])map.set(k,[a,z]);}
 function branch(x){
   const per=1<<(6-d[x]), capacity=1<<d[x];let dp=new Map();
   for(let i=0;i<=capacity-1;i++)insert(dp,Array(i).fill(per),(i%2)*wt[x][0]+(i-i%2)*wt[x][1]);
   for(const child of children[x]){
     let inc=branch(child),upd=new Map();
     for(const [a,i] of dp.values())for(const [b,j] of inc.values()){
       let L=a.concat(b).sort((a,b)=>b-a).slice(0,capacity);
       if(L.length===capacity&&L[capacity-1]===per)continue;
       insert(upd,L,i+j);
     }
     dp=upd;
   }
   if(x===u)return dp;
   let top=new Map();for(let [a,i] of dp.values()){
     let L=[];for(let l=0;l<a.length;l+=2)L.push(a[l]+(a[l+1]||0));insert(top,L,i)
   }
   return top;
 }
 let out=branch(u),cap=Array(64).fill(0);
 for(let [a,i] of out.values()){let bound=a.reduce((s,t)=>s+t,0);cap[bound]=Math.max(cap[bound],i)}
 for(let i=1;i<64;i++)cap[i]=Math.max(cap[i],cap[i-1]);return cap;
}

function group(r){
 const P=['468','486','648','684','846','864'].map(p=>Array.from('123'+p[0]+'5'+p[1]+'7'+p[2],x=>+x-1));
 const all=[];
 for(const a of P)for(const b of P)for(let s=0;s<=(r===33?0:1);s++){
   const h=V.map(i=>s?8*b[i&7]+a[i>>3]:8*a[i>>3]+b[i&7]);
   if(h[r]!==r||new Set(h).size!==64)throw Error('permutation');
   for(const x of V)for(const v of G[x])if(D[r][x]+1===D[r][v]){
     if(D[r][x]!==D[r][h[x]]||D[r][v]!==D[r][h[v]]||!G[h[x]].includes(h[v]))throw Error('DAG');
   }
   all.push(h)
 }
 return all
}
for(const [r,reps,t,b] of [[9,[1,17],50,1]]){
 const wt=W[id(r)],cover=V.map(()=>[0,0]),sum=V.map(()=>0);
 const y=V.find(x=>D[r][x]===6);
 if(!V.every(x=>D[r][x]+D[y][x]===6))throw Error('antipode');
 for(const [j,u] of reps.entries())for(let m=0;m<4;m++){
   const cap=cone(r,u,wt[4*j+m],m,cover);
   for(const i of V)sum[i]+=cap[i];
 }
 const hs=group(r), all=V.map(()=>[0,0]);
 for(const h of hs)for(const x of V)for(let j=0;j<2;j++)all[h[x]][j]+=cover[x][j];
 for(const x of V)if(x!==r&&x!==y&&Math.min(...all[x])<scale*hs.length)throw Error('coverage');
 console.log(id(r),t,sum[t],(t+b)*scale); if(sum[t]>=(t+b)*scale) throw Error('shortfall');
}

