"use strict";
(function () {
const A=303264n,B=23328n,F=362880n,T=1n<<120n;
const tests=[A*F**3n<T,B*2592n**9n<T,B*1296n**9n<T,B*162n**9n<T,A*6n**36n<T,2n*A*6n**9n<4n**40n,2n*B<60000n];
if(tests.some(x=>!x))throw Error('bound');console.log({comparisons:tests.length});
})();
