
const tests=[
 864n*48n**9n<2n**80n,
 11232n*720n**3n<2n**80n,
 303264n*6n**9n<2n**120n,
 303264n*6n**27n*2n**9n<2n**120n,
 303264n*6n**9n*2n**27n<2n**120n,
 3n**60n>2n*303264n*6n**9n,
 303264n*6n**27n<2n**120n,
 23328n*6n**9n<2n**39n,
 303264n*6n**3n<2n**39n,
 2n*4n**40n>2n*303264n
];
if(tests.includes(false))throw Error('order or support');
console.log({tests:tests.length,mixedGridLower:String(3n**60n),mixedGridUpper:String(2n*303264n*6n**9n)});

