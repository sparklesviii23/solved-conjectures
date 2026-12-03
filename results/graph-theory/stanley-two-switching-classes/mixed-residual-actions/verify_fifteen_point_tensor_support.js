"use strict";
(function () {
const a=120n;
const d=Array.from({length:16},(_,i)=>{let b=BigInt(Math.ceil(i/3)+1),c=((1n<<BigInt(i))+a-1n)/a;return b>c?b:c;});
let st=[1n];for(let i=0;i<27;i++){let f=Array(15*(i+1)+1).fill(null);for(let j=0;j<st.length;j++)for(let u=0;u<=15;u++){let v=st[j]*d[u];if(f[j+u]===null||v<f[j+u])f[j+u]=v;}st=f;}
const lo=st.slice(202).reduce((a,b)=>a<b?a:b),hi=2n*23328n*6n**9n;
if(lo!==1759218604441600n||hi!==470184984576n||lo<=hi)throw Error('margin');
console.log({local:d.map(String),lower:String(lo),upper:String(hi)});
})();
