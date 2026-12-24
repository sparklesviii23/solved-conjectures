/* gen.c: explicit partition for the tight case n = d + q(d+1), k = d+q (result_r2.md, Theorem M).
   Layer 1 (Theorem L): [F, F u Y_F] for every d-set F of Z_n.
   Remainder R (sets of size d+2..k-1 not in layer 1): greedy by levels with the family I(X) of the
   Bracket Lemma, made recursive by peeling top points (Lemma P).  Requires 2d >= (q-1)(q-2).
   Output: binary pairs (F,G) of uint64 to stdout; singletons at level k are omitted.
   usage: gen d q > out   (stderr: counts) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int n,d,q,k; static u64 C[70][70];
static u64 rk(u64 S){u64 r=0;int i=0;while(S){int p=__builtin_ctzll(S);S&=S-1;i++;r+=C[p][i];}return r;}
static u64 nextc(u64 x){u64 c=x&-x,r=x+c;return (((r^x)>>2)/c)|r;}
static u64 YF(u64 F){ long L=0;u64 res=0; for(int t=0;t<2*n;t++){int p=t%n;u64 b=1ULL<<p;
  if(F&b)L+=q; else { if(L>0)L--; else if(t>=n) res|=b;} } return res;}
/* U(X) on Z_m, weights +a on X, -1 off: positions p with every cyclic interval ending at p negative */
static u64 Uw(u64 X,int m,int a){ long W=0,mn=0; u64 res=0;
  for(int t=0;t<2*m;t++){int p=t%m; W+= (X>>p&1)?a:-1; if(W<mn){ if(t>=m) res|=1ULL<<p; mn=W;} } return res; }
static long NN(int s,int l){ return (long)(l+1)*(s+l-1)+1; }
/* interval top for X (s <= |X| <= K-1) in the problem (m points, bottom level s, top level K) */
static u64 itop(u64 X,int m,int s,int K){
  u64 P=0;
  while(m > NN(s,K-s)){ int t=m-1; if(X>>t&1){ X&=~(1ULL<<t); P|=1ULL<<t; K--; if(s>0) s--; } m--; }
  int a=K-s, i=K-__builtin_popcountll(X);
  u64 U=Uw(X,m,a), T=0;
  for(int j=0;j<i;j++){ if(!U){fprintf(stderr,"U too small\n");exit(2);} int h=63-__builtin_clzll(U); T|=1ULL<<h; U&=~(1ULL<<h);}
  return X|P|T;
}
int main(int argc,char**argv){
  d=atoi(argv[1]);q=atoi(argv[2]);n=d+q*(d+1);k=d+q;
  if(2*d < (q-1)*(q-2)){fprintf(stderr,"outside range\n");return 1;}
  for(int i=0;i<70;i++){C[i][0]=1;for(int j=1;j<=i;j++)C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  int s=d+2;
  unsigned char *L1[70]={0},*cov[70]={0};
  for(int L=s;L<=k-1;L++){ L1[L]=calloc(C[n][L]/8+1,1); cov[L]=calloc(C[n][L]/8+1,1); }
  u64 buf[2]; long nl1=0,nr=0;
  u64 last=((1ULL<<d)-1)<<(n-d);
  for(u64 F=(1ULL<<d)-1;;F=nextc(F)){
    u64 Y=YF(F); u64 G=F|Y; buf[0]=F;buf[1]=G; fwrite(buf,8,2,stdout); nl1++;
    for(u64 J=Y;;J=(J-1)&Y){ int L=d+__builtin_popcountll(J); if(L>=s && L<=k-1){u64 r=rk(F|J); L1[L][r>>3]|=1<<(r&7);} if(!J)break; }
    if(F==last) break; }
  for(int L=s;L<=k-1;L++){ u64 lastL=((1ULL<<L)-1)<<(n-L);
    for(u64 X=(1ULL<<L)-1;;X=nextc(X)){ u64 r=rk(X);
      if(!(L1[L][r>>3]>>(r&7)&1) && !(cov[L][r>>3]>>(r&7)&1)){
        u64 G=itop(X,n,s,k); buf[0]=X;buf[1]=G; fwrite(buf,8,2,stdout); nr++;
        u64 D=G&~X; for(u64 J=D;;J=(J-1)&D){ int LL=L+__builtin_popcountll(J); if(LL<=k-1){u64 r2=rk(X|J); cov[LL][r2>>3]|=1<<(r2&7);} if(!J)break; } }
      if(X==lastL) break; } }
  fprintf(stderr,"gen d=%d q=%d n=%d k=%d layer1=%ld remainder-intervals=%ld\n",d,q,n,k,nl1,nr);
  return 0;
}
