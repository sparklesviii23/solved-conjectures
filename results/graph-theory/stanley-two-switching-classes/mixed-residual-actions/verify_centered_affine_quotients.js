console.log((()=>{
'use strict';
let n=0;
for(let d=4n;d<=20n;d++){
 let q=3n**d;
 if((q-1n)/2n<=1n+2n*d*d)throw Error('rank bound');
 n++;
}
const g=(27-1)*(27-3)*(27-9);
if(g!==11232||g/2>=2**13||2*(g/3)>=2**13)throw Error('rank-three bounds');
for(let m=1;m<=31;m+=2)for(let s=0;s<=m;s++){
 if((s>m/2)===((m-s)>m/2))throw Error('majority complement');
 n++;
}
return n;
})());
