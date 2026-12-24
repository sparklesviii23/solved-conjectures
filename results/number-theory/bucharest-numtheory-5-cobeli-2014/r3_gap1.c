// r3_gap1.c QM : for every Q in [3,QM] and every gap of length g>=3 between consecutive denominator-Q
// fractions of F_Q (cyclic), check Q <= 6g-11. Prints violations, the minimum of 6g-11-Q, and the
// number of equality cases. Used for the finite part of the GAP 1 proof (round3.md, Q < 795).
#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){ long QM=atol(v[1]); long viol=0, eq=0, minslack=1L<<60, ng=0;
  for(long Q=3;Q<=QM;Q++){ long a=1,b=Q,i=1,last=-1,first=-1;
    for(;;){ if(b==Q){ if(last>=0){ long g=i-last; if(g>=3){ ng++; long s=6*g-11-Q; if(s<0){viol++; printf("VIOLATION Q=%ld g=%ld\n",Q,g);} if(s==0)eq++; if(s<minslack)minslack=s; } } if(first<0)first=i; last=i; }
      long nb=((Q+a)/b)*b-a; a=b; b=nb; i++; if(a==1&&b==Q)break; }
    long g=first+(i-1)-last; if(g>=3){ ng++; long s=6*g-11-Q; if(s<0){viol++; printf("VIOLATION Q=%ld g=%ld\n",Q,g);} if(s==0)eq++; if(s<minslack)minslack=s; } }
  printf("QM=%ld gaps(g>=3)=%ld violations=%ld min(6g-11-Q)=%ld equality_cases=%ld\n",QM,ng,viol,minslack,eq); }
