
const tests=[
864n*24n**9n<2n**53n,11232n*24n**3n<2n**53n,
11232n*24n**18n<2n**107n,11232n*24n**9n<2n**107n,
11232n*8n**27n<2n**107n,3n*5n**13n>2n*11232n,
5n**27n>2n*11232n,11232n*2n**36n<2n**53n,
11232n*2n**72n<2n**107n,3n**54n>2n*11232n*2n**54n,
11232n*2n**81n<2n**107n,11232n*2n**27n<2n**53n,
3n**27n>2n*11232n*2n**27n];
if(tests.includes(false))throw Error('margin');
for(let j=0;j<=4;j++)if(BigInt(j+1)**4n<5n**BigInt(j))throw Error('mixed footprint');
console.log({tests:tests.length});

