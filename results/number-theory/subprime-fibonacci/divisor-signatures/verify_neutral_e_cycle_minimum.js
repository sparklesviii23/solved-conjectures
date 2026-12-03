
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a;}
function f(a,b){a=BigInt(a);b=BigInt(b);let g=gcd(a,b);return[a/g,b/g];}
const table=[];
for(const [x,y] of [[15,4],[5,2],[3,10],[5,26]]){let H=2*x+5*y,Z=3*x-y;table.push([f(100*H+36*Z,100*H).join("/"),f(11*H+4*Z,11*H).join("/")]);}
if(JSON.stringify(table)!==JSON.stringify([["1619/1250","357/275"],["617/500","68/55"],["1391/1400","153/154"],["3401/3500","34/35"]]))throw Error("endpoint");
if(617n*34n**7n<=500n*35n**7n||357n*1391n**41n>=275n*1400n**41n)throw Error("ratio");
for(let j=1n;j<=30n;j++){
 let q=0n;for(let i=0n;i<j;i++)q+=100n**i;
 if(4n*(100n**j-1n)!==396n*q)throw Error("height lattice");
}
console.log({table,minOrdinarySteps:9+8*10});

