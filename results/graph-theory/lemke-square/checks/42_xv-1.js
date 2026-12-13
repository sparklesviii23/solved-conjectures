const E={"L":"12 23 34 45 56 67 71 36 38 47 57 58 78","B":"12 23 34 45 56 71 36 38 47 57 58 13","C":"12 23 34 45 56 71 36 38 67 78 57 58 46 48"};

function branch25(g,z){
 const rep=`const top=x.slice().sort((i,j)=>j-i);
       requireOK(mass<=25 && n>=17 && x[4]<=1 && top[0]+top[1]>=14);
       if(mass===24) {
         requireOK(x.some((v,i)=>{if(v<2||i===1)return false;let u=x.slice();u[i]--;u[1]++;return greedy(u)>=4}));
       } else {
         requireOK(mass===25 && (x[5]===15||x[7]===15));
       }`;
 return z.replace(E.L,E[g]).replace('requireOK(mass===24&&[3,5,7].some(i=>x[i]===15));',rep).split('requireOK(JSON.stringify(counts)')[0]+'}'
}
function branch27(g,z){
 return z.replace(E.L,E[g]).replace('bad.length===5830','bad.length==='+({B:6152,C:5900})[g]).replace('ctr===196356','ctr==='+({B:200442,C:197204})[g]).replace('g[3]===sum(g)','!g[4]').replace('if(L===24&&wAny>=15){','if(L<=25&&wAny>=13&&2*c+8+a+d>=17){').replace('15-(2*c+1)-d>=','q-1>=')
}

