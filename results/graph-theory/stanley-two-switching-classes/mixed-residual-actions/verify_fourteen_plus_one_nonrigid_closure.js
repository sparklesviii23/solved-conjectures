"use strict";
(function () {
const a=5616n,T=1n<<188n,H=2n*a*2n**9n;
const tests=[a*5040n**9n<T,a*2n**27n*5040n**9n<T,a*28n**27n<T,2n*3n**94n>2n*a*5040n**9n,2n**27n>H,a*2n**9n*14n**27n<T,5n*8n**13n>H];
const d=Array.from({length:15},(_,j)=>j===0?1n:(((1n<<BigInt(j))+167n)/168n>2n?((1n<<BigInt(j))+167n)/168n:2n));
let v=[1n];for(let i=0;i<27;i++){let w=Array(14*(i+1)+1).fill(null);for(let n=0;n<v.length;n++)for(let j=0;j<=14;j++){let t=v[n]*d[j];if(w[n+j]===null||t<w[n+j])w[n+j]=t;}v=w;}
let L=v.slice(189).reduce((x,y)=>x<y?x:y);
if(tests.some(x=>!x)||L!==16777216n||L<=H)throw Error('margin');
console.log({margins:tests.length,fanoLower:String(L),fanoUpper:String(H)});
})();
