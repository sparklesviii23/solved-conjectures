"use strict";
(function () {
const A=303264n,B=23328n,U=1n<<201n;
const tests=[A*1307674368000n**3n<U,B*933120n**9n<U,A*120n**9n*6n**27n<U,2n*A*120n**9n<4n**67n,2n*A*6n**9n<6n**40n,A*6n**9n*10n**27n<U];
if(tests.some(x=>!x))throw Error('margin');console.log({margins:tests.length});
})();
