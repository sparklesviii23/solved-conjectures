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

function try3([a,b,c],label){
 const A=adj(edges.B),r=label-1, es=[],v=[...c,...a,...b];
 for(let k=0;k<24;k++){
   let f=k-k%8;
   if(k>=8)es.push([k,k-8]);
   for(let j of A[k%8])es.push([k,j+f]);
   if(k<16)es.push([k,k+8]);
 }
 let seen=new Set(),sol=[],calls=0;
 function dfs(){
  if(v[r])return true;
  let key=String.fromCharCode(...v);
  if(seen.has(key))return false;
  seen.add(key);
  for(let [i,j] of es)if(v[i]>=2){
   v[i]-=2;v[j]++; let ok=dfs();v[i]+=2;v[j]--;
   if(ok){sol.unshift([i+1,j+1]);return true}
  }
  return false
 }
 let ok=dfs();
 console.log(ok,seen.size,JSON.stringify(sol));
}
try3([[0,0,0,1,1,0,1,1],[0,15,0,0,1,0,0,0],[1,0,0,1,0,0,1,1]],6);
