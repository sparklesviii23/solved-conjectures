console.log((()=>{
'use strict';
let n=0;
function inv(a,M){a=(a%M+M)%M;for(let j=1;j<M;j+=2)if(a*j%M===1)return j;throw Error('even denominator');}
function ratio(a,b,M){return ((a*inv(b,M))%M+M)%M;}
function A(s,M){return ratio(6-s,3*s-8,M);}
function B(s,M){return ratio(2-5*s,15*s-4,M);}
for(let u=3;u<1024;u+=8){
 if(A(A(u,32),32)!==3 || B(u,16)!==11)throw Error('separation');
 n++;
}
for(const [a,b] of [[100n,10n],[100n,28n]])for(let X=2n;X<=100n;X++){
 function walk(D){
  if(D>X*X){if(D>100n*X*X)throw Error('stopping bound');return 1;}
  return walk(a*D)+walk(b*D);
 }
 if(walk(1n)<2)throw Error('leaf count');
 n++;
}
return n;
})());