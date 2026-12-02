const cutoff=2n**39n;
if(23328n*6n**9n>=cutoff||303264n*2n**9n>=cutoff)throw Error("group order");
if(303264n!==23328n*13n)throw Error("line index");
let hist=0,monotone=0,triples=0;
for(let a=0;a<=27;a++)for(let b=0;b<=27-a;b++){
 let c=27-a-b;
 if(b+2*c!==27)continue;
 hist++;
 if(a>=b&&b>=c){if(a!==9||b!==9||c!==9)throw Error("histogram");monotone++;}
}
for(let a=0;a<=9;a++)for(let b=0;b<=9;b++)for(let c=0;c<=9;c++){
 if(a+b+c!==13)continue;
 triples++;
 if([a,b,c].filter(Boolean).length<2||Math.max(a,b,c)<=4)throw Error("singleton triple");
}
console.log({hist,monotone,triples,parallelBound:String(23328n*6n**9n),cutoff:String(cutoff)});
