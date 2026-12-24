// r2_unitgap.c : mean value of A(Q)/Q, A(Q) = sum over consecutive units a<a' mod Q (cyclic) of 1/(a'-a)^2.
// Heuristic constant c = (pi^4/54) * mean(A(Q)/Q)  (compare with log 2). Not a proof.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c,char**v){ int X=atoi(v[1]); char*m=malloc(X+2); double sw=0,su=0; int pf[32];
  for(int Q=2;Q<=X;Q++){ int n=Q,k=0; for(int p=2;(long)p*p<=n;p++) if(n%p==0){pf[k++]=p; while(n%p==0)n/=p;} if(n>1)pf[k++]=n;
    for(int a=0;a<Q;a++) m[a]=1; for(int i=0;i<k;i++) for(int a=0;a<Q;a+=pf[i]) m[a]=0;
    int first=-1,last=-1; double A=0; for(int a=1;a<Q;a++) if(m[a]){ if(last>=0){double t=a-last; A+=1/(t*t);} else first=a; last=a; }
    { double t=first+Q-last; A+=1/(t*t); }
    sw+=A; su+=A/Q;
    if(Q%20000==0 || Q==X){ double w=sw/((double)Q*Q/2), u=su/Q; printf("X=%d  weighted mean=%.6f  c=%.6f   plain mean=%.6f c=%.6f   log2=%.6f\n",Q,w,pow(M_PI,4)/54*w,u,pow(M_PI,4)/54*u,log(2.0)); fflush(stdout);} }
}
