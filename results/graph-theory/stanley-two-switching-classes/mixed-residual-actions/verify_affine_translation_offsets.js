console.log((()=>{
'use strict';
let n=0;
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++){
 const mod=z=>(z+9)%3;
 if(!(a||b)||!(c||d))continue;
 const s=new Set();
 for(let x=0;x<3;x++)for(let y=0;y<3;y++)s.add([mod(a*x+b*y),mod(c*x+d*y)].join(','));
 if(s.size!==(mod(a*d-b*c)?9:3))throw Error('wrong translation orbit');
 n++;
}
return n;
})());