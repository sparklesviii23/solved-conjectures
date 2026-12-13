// Doppelgangers and Lemke graphs, Conjectures 7–9.
// This script verifies finite bases and arithmetic, not the general proofs.
const assert = require("node:assert/strict");

function k0(){
const adj=[[1,2],[0,3],[0,4,5,6],[1,4,5,6,7],[2,3,7],[2,3,7],[2,3,7],[3,4,5,6]];
let failures=[],cnt=0;
for(let t=0;t<8;t++){
 let d=Array(8).fill(0),memo=new Map();
 function win(){
 if(d[t]>=2)return true;
 let k=d.reduce((v,a)=>16*v+a,0);
 if(memo.has(k))return memo.get(k);
 for(let i=0;i<8;i++)if(i!==t&&d[i]>=2){
 d[i]-=2;
 for(let j of adj[i]){
 d[j]++; let yes=win(); d[j]--;
 if(yes){d[i]+=2;memo.set(k,true);return true;}
 }
 d[i]+=2
 }
 memo.set(k,false);return false;
 }
 function go(k,m){
 if(!m){
 if(d.filter(x=>x>0).length+d.reduce((a,b)=>a+b)>16){
 cnt++;if(!win())failures.push([t,d.slice()]);
 }
 return;
 }
 if(k===8)return;
 for(let a=0;a<=m&&!(k===t&&a);a++){d[k]=a;go(k+1,m-a);d[k]=0}
 }
 for(let m=10;m<=15;m++)go(0,m)
}
return [cnt,failures]
}


function verify8(){
 let res=[];
 for(const parts of [[4],[3,1],[2,2],[2,1,1],[1,1,1,1]]){
   const r=parts.length,n=6+r,P=Math.max(8,6+r);
   const adj=Array.from({length:n},()=>[]);
   function add(i,j){adj[i].push(j);adj[j].push(i)}
   for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)add(i,j);
   let y=1;
   for(let i=0;i<r;i++){add(5+i,5+r);for(let j=0;j<parts[i];j++)add(5+i,y++);}
   let cnt=0;
   for(let t=0;t<n;t++){
     const memo=new Map(),d=Array(n).fill(0);
     function win(){
       if(d[t])return true;
       let key=d.reduce((a,b)=>a*16+b,0);
       if(memo.has(key))return memo.get(key);
       for(let i=0;i<n;i++)if(d[i]>=2){
         d[i]-=2;
         for(const j of adj[i]){
           d[j]++; let yes=win();d[j]--;
           if(yes){d[i]+=2;memo.set(key,true);return true;}
         }
         d[i]+=2;
       }
       memo.set(key,false);return false;
     }
     function visit(i,m){
       if(i===n){if(!m){cnt++;if(!win())throw Error('failure '+parts+' / '+t+' / '+d)}return;}
       for(let j=0;j<=m&&!(i===t&&j);j++){d[i]=j;visit(i+1,m-j);}
     }
     visit(0,P);
   }
   res.push([parts,P,cnt]);
 }
 return res;
}


function verify(){
 const result=[];
 for(const parts of [[4],[3,1],[2,2],[2,1,1],[1,1,1,1]]){
   const r=parts.length,n=6+r,p=Math.max(8,6+r), H=8+parts.filter(x=>x%2).length/2;
   const adj=Array.from({length:n},()=>[]);
   function add(i,j){adj[i].push(j);adj[j].push(i)}
   for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)add(i,j);
   let y=1;
   for(let i=0;i<r;i++){add(5+i,5+r);for(let j=0;j<parts[i];j++)add(5+i,y++);}
   const count=[];
   for(let t=0;t<n;t++){
     const memo=new Map(),d=Array(n).fill(0);
     function win(q){
       if(d[t]>=q)return true;
       if(d[t]){d[t]--;let yes=win(q-1);d[t]++;return yes;}
       const key=2*d.reduce((a,b)=>a*20+b,0)+q;
       if(memo.has(key))return memo.get(key);
       for(let i=0;i<n;i++)if(d[i]>=2){
         d[i]-=2;
         for(const j of adj[i]){
           d[j]++; let yes=win(q); d[j]--;
           if(yes){d[i]+=2;memo.set(key,true);return true;}
         }
         d[i]+=2;
       }
       memo.set(key,false);return false;
     }
     let cnt=0;
     function visit(i,m,q){
       if(i===n){if(!m&&q>2*H){cnt++;if(!win(2))throw Error('failure '+parts+' / '+t+' / '+d)}return;}
       if(q+m+n-i<=2*H)return;
       const lim=i===t?0:adj[t].includes(i)?Math.min(1,m):m;
       for(let j=0;j<=lim;j++){d[i]=j;visit(i+1,m-j,q+j+(j>0));}
       d[i]=0;
     }
     for(let m=2*H+2-n;m<2*p;m++)visit(0,m,0);
     count.push(cnt);
   }
   result.push([parts,p,H,count]);
 }
 return result;
}


function checkCounterexampleCut() {
 const parts = [3, 1, 1, 1, 1, 1];
 let count = 0, least = Infinity;
 function visit(i, left, cost) {
   if (i === parts.length) {
     if (!left) { count++; least = Math.min(least, cost); }
     return;
   }
   for (let l = 0; l <= left; l++) {
     visit(i+1, left-l, cost + Math.max(2*l, 4*l-parts[i]));
   }
 }
 visit(0, 4, 0);
 // Each summand is nondecreasing. More than four deliveries
 // cannot lower the minimum.
 assert.deepEqual([count, least], [126, 11]);
 assert.ok(least > Math.floor(21/2));
}
const [tests7, witnesses7] = k0();
const wanted7 = [[0,[0,0,0,1,1,1,1,8]], [0,[0,0,0,1,1,1,1,9]]];
for (let i=3;i<=6;i++) {
 const C=[0,0,0,1,1,1,1,7]; C[i]=2; wanted7.push([0,C]);
}
assert.equal(tests7, 1039872);
assert.deepEqual(witnesses7.map(JSON.stringify).sort(), wanted7.map(JSON.stringify).sort());
console.log("Conjecture 7 at t=0: 1,039,872 placements; six expected violations.");
assert.deepEqual(verify8(), [
 [[4],8,9009], [[3,1],8,24024], [[2,2],8,24024],
 [[2,1,1],9,102960], [[1,1,1,1],10,437580]
]);
console.log("Conjecture 8 at k=2: 597,597 placements; all targets reached.");
checkCounterexampleCut();
console.log("Conjecture 9 witness: all 126 allocations require at least 11 net transfers.");
if (!process.argv.includes("--quick")) {
 const counts = verify().map(entry=>entry[3].reduce((a,b)=>a+b,0));
 assert.deepEqual(counts, [17765,43226,67976,745183,7357548]);
 console.log("Replacement criterion at k=2: 8,231,698 residual placements; two pebbles delivered.");
} else {
 console.log("Quick mode: replacement criterion base replay skipped.");
}
