/* nest.c (mode r: recursive family of Lemma P, "nest n K a l r", a ignored): exhaustive test of the nesting property (Nest) for the top-i bracket rule.
   usage: nest n K a l      (weights +a on X, -1 off; levels K-l..K-1)
   I(X) = [X, X + (i largest elements of U(X))], i = K-|X|.
   (Nest): I(X) and I(X') intersect only if X in I(X') or X' in I(X). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int n,K,A_,l; static u64 C[70][70];
static u64 rk(u64 S){u64 r=0;int i=0;while(S){int p=__builtin_ctzll(S);S&=S-1;i++;r+=C[p][i];}return r;}
static u64 Uw(u64 S){ long W=0,mn=0; u64 res=0;
  for(int t=0;t<2*n;t++){int p=t%n; W+= (S>>p&1)?A_:-1; if(W<mn){ if(t>=n) res|=1ULL<<p; mn=W;} } return res; }
static u64 nextc(u64 x){u64 c=x&-x,r=x+c;return (((r^x)>>2)/c)|r;}
static int REC=0;
static long NN(int s,int l){ return (long)(l+1)*(s+l-1)+1; }
static u64 Uw2(u64 X,int m,int a){ long W=0,mn=0; u64 res=0;
  for(int t=0;t<2*m;t++){int p=t%m; W+= (X>>p&1)?a:-1; if(W<mn){ if(t>=m) res|=1ULL<<p; mn=W;} } return res; }
static u64 itop(u64 X,int m,int s,int K){ u64 P=0;
  while(m > NN(s,K-s)){ int t=m-1; if(X>>t&1){ X&=~(1ULL<<t); P|=1ULL<<t; K--; if(s>0) s--; } m--; }
  if(m<NN(s,K-s)) return ~0ULL;
  int a=K-s, i=K-__builtin_popcountll(X); u64 U=Uw2(X,m,a), T=0;
  for(int j=0;j<i;j++){ if(!U) return ~0ULL; int h=63-__builtin_clzll(U); T|=1ULL<<h; U&=~(1ULL<<h);} return P|T; }
static u64 topi(u64 X,int i){ if(REC){ u64 T=itop(X,n,K-l,K); return T==~0ULL?T:(T&~X); }u64 U=Uw(X),T=0; for(int j=0;j<i;j++){ if(!U) return ~0ULL; int h=63-__builtin_clzll(U); T|=1ULL<<h; U&=~(1ULL<<h);} return T;}
#define MX 8
int main(int argc,char**argv){
  n=atoi(argv[1]);K=atoi(argv[2]);A_=atoi(argv[3]);l=atoi(argv[4]); REC=(argc>5);
  for(int i=0;i<70;i++){C[i][0]=1;for(int j=1;j<=i;j++)C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  u64 *lst[70]; unsigned char *cnt[70];
  for(int L=K-l;L<=K;L++){ lst[L]=calloc(C[n][L]*MX,8); cnt[L]=calloc(C[n][L],1); if(!lst[L]){printf("mem\n");return 1;}}
  long over=0,bad=0,small=0,tot=0;
  for(int L=K-l;L<=K-1;L++){ int i=K-L;
    for(u64 X=(1ULL<<L)-1;;X=nextc(X)){ tot++;
      u64 T=topi(X,i); if(T==~0ULL){small++;} else {
        /* enumerate subsets J of T */
        for(u64 J=T;;J=(J-1)&T){ u64 Z=X|J; int LZ=L+__builtin_popcountll(J); u64 r=rk(Z);
          if(cnt[LZ][r]>=MX) over++; else lst[LZ][r*MX+cnt[LZ][r]++]=X;
          if(!J) break; } }
      if(X==(((1ULL<<L)-1)<<(n-L))) break; } }
  /* check pairwise nesting per Z */
  for(int L=K-l;L<=K;L++) for(u64 r=0;r<C[n][L];r++){ int c=cnt[L][r];
    for(int x=0;x<c;x++) for(int y=x+1;y<c;y++){ u64 X=lst[L][r*MX+x],Y=lst[L][r*MX+y];
      int lx=__builtin_popcountll(X),ly=__builtin_popcountll(Y);
      u64 TX=X|topi(X,K-lx), TY=Y|topi(Y,K-ly);
      int ok = ((X&~Y)==0 && (Y&~TX)==0 && (X!=Y)) /* Y in I(X) */ || ((Y&~X)==0 && (X&~TY)==0);
      if(!ok) bad++; } }
  printf("%s n=%d K=%d a=%d l=%d sets=%ld nest-violations=%ld overflow=%ld smallU=%ld %s\n",REC?"recursive":"base",n,K,A_,l,tot,bad,over,small,(bad|over|small)?"FAIL":"OK");
}
