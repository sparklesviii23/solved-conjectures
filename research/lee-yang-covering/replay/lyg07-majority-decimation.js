// Replay elementary discrete identities in the three-port majority reduction.
// Node.js, no dependencies. All comparisons use integers at the stated exact examples.
let tests=0;
for(const a of [-1,1]) for(const b of [-1,1]) for(const c of [-1,1]) for(const d of [-1,1]){
 const s=[a,b,c], A=13, w=[4,4,4], maj=Math.sign(a+b+c), eq=(a===b&&b===c);
 const orig=(eq?A:4)*Number(d===maj);
 const decomposition=w.reduce((x,W,i)=>x+W*Number(s[(i+1)%3]===d&&s[(i+2)%3]===d),0)+(A-w.reduce((x,y)=>x+y,0))*Number(eq&&a===d);
 if(orig!==decomposition) throw Error('majority');
 tests++;
}
if(5*5*5-17*8!==-11)throw Error('inequality');
// At J=log 2, tanh J=3/5 and tanh(3J)=63/65. Source of 13/4:
// cosh(3J)/cosh J=(65/16)/(5/4)=13/4.
if(65*4*4!==13*16*5)throw Error('threshold');
// At arbitrary Y=tan t, squared magnitudes are cosh²(x)+Y²sinh²(x),
// up to a common 1/(1+Y²). All-equal to one-dissent ratios at J=log2
// exceed the zero-field 13/4. Check coefficient of Y² is positive.
if(63*63*25-65*65*9<=0)throw Error('monotonicity');
console.log('PASS', tests,'boundary states; signed and threshold examples exact');
