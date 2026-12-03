"use strict";
(function () {
const mod=(a,p)=>(a%p+p)%p;
let hCases=0;
for(let H=0;H<27;H+=3)for(let Z=0;Z<27;Z++) {
 const B=mod((8*H-Z)*19,27), C=mod((Z-2*H)*1,27);
 if(mod(B,9)!==mod(2*H-Z,9)||mod(C,9)!==mod(Z-2*H,9))throw Error('mod 9');
 if(mod(36*Z*10,27)!==9*(Z%3))throw Error('height step');
 hCases++;
}
const valid=[];
for(let bt=2;bt<=40;bt+=2)for(let ct=8;ct<=50;ct++)if(mod(ct-3*bt,16)===0&&54+3*bt+4*ct<114)valid.push([bt,ct,54+3*bt+4*ct]);
if(JSON.stringify(valid)!=='[[8,8,110]]')throw Error('period candidate');
for(let negative=0;negative<=8;negative++)for(let last=0;last<=1;last++)
 if(mod(8-2*negative,3)===0&&mod(9-2*(negative+last),3)===0)throw Error('two charges');
console.log({hCases,valid});
})();
