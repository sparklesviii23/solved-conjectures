console.log((()=>{
'use strict';
let n=0;
for(let m=1;m<=31;m+=2)for(let s=2;s<=200;s+=4){
 const rank=m*s/2;if(rank%2!==1)throw Error('rank parity');
 if(m*s<4 && (m!==1||s!==2))throw Error('rank one exception');
 n++;
}
for(let d=1n;d<=18n;d++){
 const nlabels=3n**d-1n;
 if((nlabels%4n===0n)!==(d%2n===0n))throw Error('ternary parity');
 n++;
}
return n;
})());
