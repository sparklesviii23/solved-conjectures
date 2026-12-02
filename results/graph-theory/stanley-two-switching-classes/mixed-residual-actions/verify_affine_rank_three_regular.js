console.log((()=>{
'use strict';
const check=(g,m,a,r)=>BigInt(g)*BigInt(m)**27n*BigInt(a)**BigInt(r)<2n**BigInt((27*m-3)/2);
if(!check(303264,19,18,27)||!check(303264,9,81,1)||!check(303264,63,63**4,27)||!check(23328,7,6,1))throw Error('threshold');
for(let m of [11,13,17])if(!check(303264,m,m-1,9))throw Error('r=9 threshold');
let n=0;
for(let m=19;m<200;m+=2){if(!check(303264,m,m-1,27))throw Error('monotonic check');n++}
return n+7;
})());