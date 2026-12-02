console.log((()=>{
'use strict';
let n=0;
for(let d=2;d<=9;d++){
 const N=3**d;
 const e=(N-1)/2;
 if(!(2n**BigInt(e)>4n)) throw Error('scalar-negation order cap');
 if(N/3%2!==1)throw Error('invariant linear functional level parity');
 n++;
}
// Verify the “each-sign” spare-selection claim combinatorially.
for(let m=1;m<=31;m+=2)for(let r=1;r<=19;r+=2)for(let v=2;v<=20;v+=2){
 if(m>1||r>1){if((r*m-1)/2<1)throw Error('odd-block spare point');}
 if(v>=4){if(v*m/2<=m)throw Error('even-block spare point');}
 n++;
}
return n;
})());
