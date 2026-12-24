/* sq.c: full Boolean lattice test. usage: sq n s a b
   weights +a on S, -b off. For every s-set A: u = max U(A), X=A+u, {y}=U(X) required;
   square [A, A+u+y]. Every other (s+1)-set X: edge [X, X+u_X]. Count conflicts. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int n,s,A_,B_; static u64 C[70][70];
static u64 rk(u64 S){u64 r=0;int i=0;while(S){int p=__builtin_ctzll(S);S&=S-1;i++;r+=C[p][i];}return r;}
static u64 Uw(u64 S){ long W=0,mn=0; u64 res=0;
  for(int t=0;t<2*n;t++){int p=t%n; W+= (S>>p&1)?A_:-B_; if(W<mn){ if(t>=n) res|=1ULL<<p; mn=W;} } return res; }
static u64 nextc(u64 x){u64 c=x&-x,r=x+c;return (((r^x)>>2)/c)|r;}
int main(int argc,char**argv){
  n=atoi(argv[1]);s=atoi(argv[2]);A_=atoi(argv[3]);B_=atoi(argv[4]);
  for(int i=0;i<70;i++){C[i][0]=1;for(int j=1;j<=i;j++)C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  unsigned char *usex=calloc(C[n][s+1]/8+1,1),*uset=calloc(C[n][s+2]/8+1,1);
  long cm=0,ct=0,cu=0,cy=0,nA=0,nX=0,hist[70]={0};
  for(u64 A=(1ULL<<s)-1;;A=nextc(A)){ nA++;
    u64 UA=Uw(A); hist[__builtin_popcountll(UA)]++;
    if(!UA){cu++;} else { int u=63-__builtin_clzll(UA); u64 X=A|1ULL<<u,UX=Uw(X);
      if(__builtin_popcountll(UX)!=1) cu++; else { if(!(UX&UA)) cy++;
        u64 r1=rk(X),r2=rk(A|UX),rt=rk(X|UX);
        if(usex[r1>>3]>>(r1&7)&1) cm++; usex[r1>>3]|=1<<(r1&7);
        if(usex[r2>>3]>>(r2&7)&1) cm++; usex[r2>>3]|=1<<(r2&7);
        if(uset[rt>>3]>>(rt&7)&1) ct++; uset[rt>>3]|=1<<(rt&7);}}
    if(A==(((1ULL<<s)-1)<<(n-s))) break; }
  for(u64 X=(1ULL<<(s+1))-1;;X=nextc(X)){ u64 r=rk(X);
    if(!(usex[r>>3]>>(r&7)&1)){ nX++; u64 UX=Uw(X); if(__builtin_popcountll(UX)!=1) cu++;
      else { u64 rt=rk(X|UX); if(uset[rt>>3]>>(rt&7)&1) ct++; uset[rt>>3]|=1<<(rt&7);} }
    if(X==(((1ULL<<(s+1))-1)<<(n-s-1))) break; }
  printf("n=%d s=%d a=%d b=%d tau(s+1)=%d sets=%ld edges=%ld |U|:",n,s,A_,B_,A_*(s+1)-B_*(n-s-1),nA,nX);
  for(int i=0;i<70;i++) if(hist[i]) printf(" %d:%ld",i,hist[i]);
  printf(" | mid=%ld top=%ld nonsing=%ld ynot=%ld %s\n",cm,ct,cu,cy,(cm|ct|cu|cy)?"FAIL":"OK");
}
