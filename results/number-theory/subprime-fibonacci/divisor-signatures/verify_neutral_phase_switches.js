const det=(x,y)=>x[0]*y[1]-x[1]*y[0];
let checks=0;
for(let d of [1n,2n,3n,5n,7n,11n])for(let e of [1n,2n,3n,5n,7n,11n])
for(let a=1n;a<=9n;a++)for(let b=1n;b<=9n;b++){
 let step=(d,[x,y])=>[d*y,x+y];
 let v=[a,b],w=[b,a+1n];
 if(det(step(d,step(e,v)),step(d,step(e,w)))!==d*e*det(v,w))throw Error("det");
 checks++;
}
for(let q=1n;q<=200n;q++){
 let r=0n;for(let j=1n;j<=q;j++)r+=3n+2n*j;
 if(r!==3n*q+q*(q+1n))throw Error("sum");
 checks++;
}
console.log({checks});
