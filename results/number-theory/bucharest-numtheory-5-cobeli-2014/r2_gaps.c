// r2_gaps.c : for each Q<=QM, gaps D between consecutive fractions of denominator Q in F_Q
// (cyclically on [0,1), 0/1~1/1; D = difference of positions). Prints N(D)=#(Q,pair) with D<=DM,
// excluding D=2, and the largest Q seen for each D.
#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){ long QM=atol(v[1]); int DM=atoi(v[2]);
  long *N=calloc(DM+1,sizeof(long)), *mq=calloc(DM+1,sizeof(long)); long n2=0;
  for(long Q=2;Q<=QM;Q++){ long a=1,b=Q,i=1,last=-1,first=-1;
    for(;;){ if(b==Q){ if(last>=0){ long D=i-last; if(D==2)n2++; else if(D<=DM){N[D]++; if(Q>mq[D])mq[D]=Q;} } if(first<0)first=i; last=i; }
      long nb=((Q+a)/b)*b-a; a=b; b=nb; i++; if(a==1&&b==Q)break; }
    long D=first+(i-1)-last; if(D==2)n2++; else if(D<=DM){N[D]++; if(Q>mq[D])mq[D]=Q;} }
  printf("QM=%ld n2=%ld\n",QM,n2); for(int D=1;D<=DM;D++) printf("%d %ld %ld\n",D,N[D],mq[D]); }
