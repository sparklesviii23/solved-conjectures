"use strict";
(function(){
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
const P=[];function go(n,k,a){if(!n){P.push(a);return;}for(let j=Math.min(n,k);j>=1;j--)go(n-j,j,[...a,j]);}go(15,15,[]);
let counts={},examples={};for(const p of P){let count={};for(let v of p)count[v]=(count[v]??0)+1;
 const odd=Object.entries(count).filter(([v,n])=>(+v*n)%2).length;
 const key=[2,3,5,7].find(d=>count[d]&&(d===2||count[d]>=2)&&p.filter(x=>x!==d).every(x=>gcd(x,d)===1));
 let c=odd!==1?'parity':key?'new '+key:'not counted';
 counts[c]=(counts[c]??0)+1;if(key&&odd===1)(examples[c]??=[]).push(p.join('+'));
}
const u=2n*5616n,v=2n*303264n;
const tests=[2n**27n>u**2n,2n**81n>v**4n,2n**135n>u**8n,2n**202n>v**8n,2n**189n>u**14n];
if(tests.some(x=>!x)||counts['new 2']!==42||counts['new 3']!==14||counts['new 5']!==4||counts['new 7']!==1)throw Error('margin');
console.log({counts,examples,margins:tests.length});

})();
