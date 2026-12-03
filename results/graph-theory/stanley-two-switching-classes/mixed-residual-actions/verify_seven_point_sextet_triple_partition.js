
const pr=[];for(let i=0;i<4;i++)for(let j=i;j<4;j++)pr.push([i,j]);const id=(a,b)=>a*4+b;const make=(a,b,sgn)=>{let v=Array(16).fill(0);v[id(a,b)]=1;if(a!==b)v[id(b,a)]=sgn;return v};const full=new Map(),mixed=new Map();let out=0;
function edge(m,u,v){if(!m.has(u))m.set(u,[]);if(!m.has(v))m.set(v,[]);m.get(u).push(v);m.get(v).push(u)}
for(const [a,b] of pr)for(const [c,d] of pr){
 let cs=[];for(const sign of [1,-1]){if(a===b&&sign<0){cs.push(0);continue;}let out=Array(16).fill(0),v=make(a,b,sign);
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){if(i&&Math.min(i-1,j)===c&&Math.max(i-1,j)===d)out[id(i-1,j)]+=i*v[id(i,j)];
 if(j&&Math.min(i,j-1)===c&&Math.max(i,j-1)===d)out[id(i,j-1)]+=j*v[id(i,j)];}
 let val=out[id(c,d)];if(c===d&&sign<0){if(out.some(Boolean))throw Error("orientation");val=0}
 else if(out.some((x,k)=>x!==val*make(c,d,sign)[k]))throw Error("orientation");
 cs.push(val);
 }
 if(cs[0]){edge(full,id(a,b),id(c,d));if(cs[1]){if(cs[1]!==cs[0])throw Error("coeff");edge(mixed,id(a,b),id(c,d));}else out++}
}
function reach(m,i){let s=new Set([i]),q=[i];while(q.length)for(const j of m.get(q.pop()))if(!s.has(j)){s.add(j);q.push(j);}return s.size;}
const a=[];for(let x=0;x<=27;x++)for(let y=0;y<=27;y++)if(13*x+7*y===27)a.push([x,y]);
if(reach(full,0)!==10||reach(mixed,1)!==6||!out||27%2!==1||JSON.stringify(a)!=="[[1,2]]"||6227020800n<=2n*11232n*2n**9n)throw Error('final');
console.log({occupancyProfiles:full.size,inside:mixed.size,outsideOnly:out,a});
