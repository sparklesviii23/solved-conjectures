const assert = require("node:assert/strict");
const nu2=n=>{let v=0;while(n%2===0){n/=2;v++;}return v;};
const GL=e=>Array.from({length:e},(_,i)=>nu2(3**(i+1)-1)).reduce((s,x)=>s+x,0);
assert.deepEqual([3,5,6,7].map(GL),[5,10,13,14]);
const factorial=n=>n<=1?1:n*factorial(n-1);
for(const [k,maximal] of [[3,4],[4,6],[5,4]]){
 let top=0, eligible=[];
 for(let f=0;f<=4;f++) for(let m=0;m<=4-f;m++){
   const z=4-f-m;
   if(2*f+m!==k) continue;
   const d=f+z+[f,m,z].map(n=>nu2(factorial(n))).reduce((s,x)=>s+x,0);
   top=Math.max(top,d);
   if(d>=k+2) eligible.push([f,m,z]);
 }
 assert.equal(top,maximal);
 assert.deepEqual(eligible,k===4?[[2,0,2]]:[]);
}
console.log("Passed: GL 2-parts and the three exact four-pair orbit bounds.");
