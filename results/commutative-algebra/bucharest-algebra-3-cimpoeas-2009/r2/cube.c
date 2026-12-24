/* cube.c: full-lattice test of a 3-level bracket rule. usage: cube n s a
   weights +a on S, -1 off. Cube C(A) = [A, A + top three of U(A)] (linear order 0..n-1).
   Checks R1 (cubes pairwise disjoint), R3 (top(C(A)) = top(Q(A+max U(A)))), R4 (free grandchild
   A+u_{m-2}+u_{m-1} is not a middle of Q(X) for X outside C(A)). Q(X) = [X, X + top two of U(X)]. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int n,s,A_; static u64 C[70][70];
static u64 rk(u64 S){u64 r=0;int i=0;while(S){int p=__builtin_ctzll(S);S&=S-1;i++;r+=C[p][i];}return r;}
static u64 Uw(u64 S){ long W=0,mn=0; u64 res=0;
  for(int t=0;t<2*n;t++){int p=t%n; W+= (S>>p&1)?A_:-1; if(W<mn){ if(t>=n) res|=1ULL<<p; mn=W;} } return res; }
static u64 nextc(u64 x){u64 c=x&-x,r=x+c;return (((r^x)>>2)/c)|r;}
static int hib(u64 x){return 63-__builtin_clzll(x);}
static u64 top2(u64 X){u64 U=Uw(X); int a=hib(U); U&=~(1ULL<<a); int b=hib(U); return (1ULL<<a)|(1ULL<<b);}
int main(int argc,char**argv){
  n=atoi(argv[1]);s=atoi(argv[2]);A_=atoi(argv[3]);
  for(int i=0;i<70;i++){C[i][0]=1;for(int j=1;j<=i;j++)C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  unsigned char *m1=calloc(C[n][s+1]/8+1,1),*m2=calloc(C[n][s+2]/8+1,1),*m3=calloc(C[n][s+3]/8+1,1);
  long c1=0,c3=0,c4=0,nA=0,bad=0;
  for(u64 A=(1ULL<<s)-1;;A=nextc(A)){ nA++;
    u64 U=Uw(A); if(__builtin_popcountll(U)<3){bad++; goto nx;}
    int z=hib(U); u64 U2=U&~(1ULL<<z); int y=hib(U2); u64 U3=U2&~(1ULL<<y); int x=hib(U3);
    u64 T=A|1ULL<<x|1ULL<<y|1ULL<<z;
    /* R3 */ if(((A|1ULL<<z)|top2(A|1ULL<<z))!=T) c3++;
    int e[3]={x,y,z};
    for(int i=0;i<3;i++){u64 r=rk(A|1ULL<<e[i]); if(m1[r>>3]>>(r&7)&1) c1++; m1[r>>3]|=1<<(r&7);
      u64 r2=rk(T&~(1ULL<<e[i])); if(m2[r2>>3]>>(r2&7)&1) c1++; m2[r2>>3]|=1<<(r2&7);}
    {u64 r=rk(T); if(m3[r>>3]>>(r&7)&1) c1++; m3[r>>3]|=1<<(r&7);}
    /* R4: free grandchild = A+x+y (the one without z) */
    u64 Y=A|1ULL<<x|1ULL<<y;
    for(u64 t=A;t;t&=t-1){int p=__builtin_ctzll(t); u64 X=Y&~(1ULL<<p); if(top2(X)>>p&1) c4++;}
    nx: if(A==(((1ULL<<s)-1)<<(n-s))) break; }
  printf("n=%d s=%d a=%d cubes=%ld R1-conflicts=%ld R3-fail=%ld R4-fail=%ld small-U=%ld %s\n",n,s,A_,nA,c1,c3,c4,bad,(c1|c3|c4|bad)?"FAIL":"OK");
}
