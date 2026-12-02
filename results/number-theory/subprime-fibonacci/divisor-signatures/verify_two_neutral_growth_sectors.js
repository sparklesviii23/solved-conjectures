const assert = require("node:assert/strict");
const A=[[19,27,54,82,100],[2,3,6,9,11]];
const mul=([a,b,c,d,e],[f,g,h,i,j])=>[a*f+b*h,a*g+b*i,c*f+d*h,c*g+d*i,e*j];
const rows=[
 [[5,15,2,4,10],[11683,10000],[16,11]],
 [[21,35,4,8,28],[8831,8400],[1739,1540]]
];
for(const [X,[ln,ld],[un,ud]] of rows){
 let lo=false,hi=false;
 for(const [p,q] of [[X[2],X[0]],[X[3],X[1]]])for(const a of A)for(const b of [X,mul(X,X)]){
   const M=mul(b,a), n=M[0]*q+M[1]*p, d=M[4]*q;
   assert(ln*d<=ld*n&&ud*n<=un*d);
   lo||=ln*d===ld*n; hi||=un*d===ud*n;
 }
 assert(lo&&hi);
}
console.log("Passed: sixteen exact super-block amplification comparisons.");
