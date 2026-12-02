const assert = require("node:assert/strict");
const v2fac=n=>{let s=0;while(n){n=Math.floor(n/2);s+=n;}return s;};
let cases=0;
for(let f=0;f<=128;f++) for(let m=0;m<=128-f;m++) for(let c=1;3*c<=2*f+m;c++){
 const b=f+m;
 const exponent=m+c+f+v2fac(f)+v2fac(m);
 assert(exponent<=2*b+c-1);
 assert(exponent<3*b-1);
 cases++;
}
console.log(cases,"exact component and sibling-permutation inequalities checked.");
