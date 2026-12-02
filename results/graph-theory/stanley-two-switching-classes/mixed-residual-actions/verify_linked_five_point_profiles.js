let I=new Map(),cnt=0;const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function rec(rows,min){
 if(rows.length<5){for(let x=min;x<8;x++)rec([...rows,x],x);return;}
 cnt++;
 const u=[0,0,0],v=[0,0,0];let t=0;
 for(let x of rows){if(x===7)t++;for(let i=0;i<3;i++){u[i]+=(x>>i)&1;const m=7^(1<<i);v[i]+=+((x&m)===m);}}
 const s=u.map((x,i)=>x+6*v[i]);
 const key=[t,...[1,2,3].map(p=>s.reduce((z,x)=>z+x**p,0))].join(",");
 const can=perms.map(p=>rows.map(x=>p.reduce((r,j,i)=>r+(((x>>j)&1)<<i),0)).sort((a,b)=>a-b).join("")).sort()[0];
 if(I.has(key)&&I.get(key)!==can)throw Error(key);I.set(key,can);
}
rec([],0);
if(cnt!==792||I.size!==190||new Set(I.values()).size!==190)throw Error("profile count");
console.log({localProfiles:cnt,orbits:I.size});
