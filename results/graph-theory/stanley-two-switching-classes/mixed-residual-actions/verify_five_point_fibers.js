const c=2n**66n;if(303264n*120n**3n>=c||23328n*10n**9n>=c)throw Error("order");
if(23328n*5n**9n>=c)throw Error("holonomy");
const out=[];
for(let a=0;a<=4;a++){
 const w=27-6*a;
 const support=2n**BigInt(w+(w-1)/2+3*a)*(a?90n:1n);
 if(support<=606528n)throw Error("support");
 out.push([a,w,String(support)]);
}
console.log(out);
