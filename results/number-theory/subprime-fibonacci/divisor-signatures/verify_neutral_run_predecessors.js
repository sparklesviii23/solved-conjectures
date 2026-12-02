const assert = require("node:assert/strict");
const X={B:[5,15,2,4,10],C:[3,5,10,26,28],D:[21,35,4,8,28]};
const F={B:[1921,1485],C:[1477,1500],D:[17459,13365]};
const U=[[395,79],[360,99],[45,225]], E=[[19,27,54,82,100],[2,3,6,9,11]];
for (const [k,[a,b,c,d,e]] of Object.entries(X)) {
  const [p,q]=F[k]; let attains=false;
  for(const [x,y] of U) for(const [i,j,l,m,n] of E){
    const u=a*x+b*y,v=c*x+d*y;
    const s=i*u+j*v,t=l*u+m*v;
    for(const [r,w] of [[s,395],[t,225],[2*s+5*t,1215],[4*s+7*t,2133]]){
      assert(r*q<=w*e*n*p); if(r*q===w*e*n*p) attains=true;
    }
  }
  assert(attains);
}
for (const [key,x,y] of [["AA",1,3],["AB",2,4],["BA",0,3],["BB",0,4]]) {
  const bad=[0,1,2,3].filter(k=>(x*3**k+y)%5===0);
  assert.deepEqual(bad, {AA:[3],AB:[1],BA:[],BB:[]}[key]);
}
console.log("Passed: 72 exact gauge comparisons and four spacer filters.");
