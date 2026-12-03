"use strict";
(function () {
const mod=(a,p)=>(a%p+p)%p;
function inv(a,p){for(let x=1;x<p;x++)if(mod(a*x,p)===1)return x;throw Error('inverse');}
const p=17,hmod=mod(464*inv(500,p),p),uB=mod(3*inv(11,p),p),uC=inv(27,p);
let z=1,ord=0;do {z=z*hmod%p;ord++}while(z!==1);
if(hmod!==8||ord!==8||uB!==8||uC!==12||612%p)throw Error('projective constants');
let tests=0;
for(let H=0;H<p;H++)for(let x=0;x<p;x++){
 let hp=mod((464*H+612*x)*inv(500,p),p),xp=mod((27*H+41*x)*inv(500,p),p);
 if(hp!==mod(8*H,p))throw Error('height');
 if(H&&mod(xp*inv(hp,p),p)!==mod(2-2*x*inv(H,p),p))throw Error('projective');
 tests++;
}
let best=Infinity, tup=null;
for(let b=1;b<=40;b++)for(let c=7*b+1;c<=41*b;c++) {
 let e=8*Math.ceil((b+c)/8),l=6*e+3*b+4*c;
 if(l<best){best=l;tup=[b,c,e];}
}
if(best!==131||tup.join()!=='1,8,16')throw Error('period bound');
let forbid=0, o=1, seq=[];
for(let j=0;j<16;j++){seq.push(o);o=o*14%17;}
if(new Set(seq).size!==16||o!==1||seq[13]!==5)throw Error('height-zero character');
for(let bt=1;bt<=4;bt++)for(let ct=8;ct<=10;ct++) {
 if(3*(bt-1)+4*(ct-8)>9)continue;
 if(mod(ct-3*bt,16)===0)throw Error('short height-zero period');
 forbid++;
}
console.log({tests,ord,best,tup,forbid});
})();
