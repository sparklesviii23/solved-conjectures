// r3_equi.c Q1 Q2 STEP : for levels Q = Q1, Q1+STEP, ..., Q2 compare each gap length g with the model
// value 3kQ/pi^2 (gaps of length g>=3 only) (k = a'-a, Theorem B of round3.md). Prints, per Q, the share of gaps with
// |g - 3kQ/pi^2| > eps*Q for eps = 0.05, 0.02, 0.01, and the largest |g - 3kQ/pi^2|/Q.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c,char**v){ long Q1=atol(v[1]),Q2=atol(v[2]),ST=atol(v[3]);
  for(long Q=Q1;Q<=Q2;Q+=ST){ long a=1,b=Q,i=1,last=-1,first=-1,lastnum=-1,firstnum=-1; long num_prev=0; // track numerators
    long pn=0,pd=1,cn=1,cd=Q; long n=0,b5=0,b2=0,b1=0; double mx=0;
    for(;;){ if(cd==Q){ if(last>=0){ long g=i-last,k=cn-lastnum; if(g>=3){ double dev=fabs(g-3.0*k*Q/(M_PI*M_PI))/Q; n++; if(dev>0.05)b5++; if(dev>0.02)b2++; if(dev>0.01)b1++; if(dev>mx)mx=dev; } } else {first=i; firstnum=cn;} last=i; lastnum=cn; }
      long kk=(Q+pd)/cd; long nn=kk*cn-pn, nd=kk*cd-pd; pn=cn; pd=cd; cn=nn; cd=nd; i++; if(pn==1&&pd==1)break; }
    { long g=first+(i-1)-last,k=firstnum+Q-lastnum; if(g>=3){ double dev=fabs(g-3.0*k*Q/(M_PI*M_PI))/Q; n++; if(dev>0.05)b5++; if(dev>0.02)b2++; if(dev>0.01)b1++; if(dev>mx)mx=dev; } }
    printf("Q=%ld gaps=%ld share(dev>0.05Q)=%.4f share(>0.02Q)=%.4f share(>0.01Q)=%.4f max dev/Q=%.4f\n",Q,n,(double)b5/n,(double)b2/n,(double)b1/n,mx); fflush(stdout); }
}
