/* betti4.h -- multigraded Betti numbers of K[H], H=<n1..n4>, via squarefree divisor
 * complexes: beta_{i,s} = dim reduced H_{i-1}(Delta_s), Delta_s = {T subset [4] :
 * s - sum_T n_j in H}. Complexes on <= 4 vertices have torsion-free homology, so the
 * numbers do not depend on the field. Uses NSR / nsin from ../ALGEBRA-43/nslib.h. */
#ifndef BETTI4_H
#define BETTI4_H
#include "../ALGEBRA-43/nslib.h"
#define PR 1000003LL
static int rankmod(ll M[16][16], int r, int c){
  int rk=0;
  for(int col=0;col<c && rk<r;col++){
    int p=-1; for(int i=rk;i<r;i++) if(M[i][col]%PR){p=i;break;}
    if(p<0) continue;
    for(int j=0;j<c;j++){ ll t=M[p][j]; M[p][j]=M[rk][j]; M[rk][j]=t; }
    ll inv=1, b=(M[rk][col]%PR+PR)%PR, ex=PR-2; while(ex){ if(ex&1) inv=inv*b%PR; b=b*b%PR; ex>>=1; }
    for(int i=0;i<r;i++) if(i!=rk && M[i][col]%PR){
      ll f=(M[i][col]%PR+PR)%PR*inv%PR;
      for(int j=0;j<c;j++) M[i][j]=((M[i][j]-f*M[rk][j])%PR+PR)%PR;
    }
    rk++;
  }
  return rk;
}
/* reduced homology dims h[0..3] of complex given by face mask (bit T set if T face), n vertices */
static void redhom(int n, unsigned faces, int h[4]){
  int fl[6][16], fc[6]={0}; /* faces by size */
  for(unsigned T=0;T<(1u<<n);T++) if(faces>>T&1){ int k=__builtin_popcount(T); fl[k][fc[k]++]=T; }
  int rk[6]={0}; /* rk[k] = rank of boundary from size k to size k-1 (k>=1), size0 = empty face (reduced) */
  for(int k=1;k<=n;k++){
    ll M[16][16]; int r=fc[k-1], c=fc[k];
    if(!r||!c){ rk[k]=0; continue; }
    for(int i=0;i<r;i++) for(int j=0;j<c;j++){
      unsigned A=fl[k-1][i], B=fl[k][j]; M[i][j]=0;
      if((A&B)==A){ unsigned v=B^A; int pos=__builtin_popcount(B&(v-1)); M[i][j]=(pos&1)?PR-1:1; }
    }
    rk[k]=rankmod(M,r,c);
  }
  /* reduced H_{k-1} = faces of size k  minus rk[k] minus rk[k+1] */
  for(int k=1;k<=4;k++){ int v=(k<=n?fc[k]:0)-(k<=n?rk[k]:0)-(k+1<=n?rk[k+1]:0); h[k-1]=v; }
}
/* total Betti numbers b[1..3]; also optional list of degrees */
static void betti4(const NSR *R, ll b[4], ll *deg1, int *nd1){
  ll S=0; for(int i=0;i<R->e;i++) S+=R->mg[i];
  b[0]=1; b[1]=b[2]=b[3]=0; int n=R->e; if(nd1) *nd1=0;
  for(ll s=1;s<=R->F+S;s++){
    if(!nsin(R,s)) continue;
    unsigned faces=0;
    for(unsigned T=0;T<(1u<<n);T++){ ll x=s; for(int j=0;j<n;j++) if(T>>j&1) x-=R->mg[j]; if(nsin(R,x)) faces|=1u<<T; }
    if(faces==(1u<<(1u<<n))-1) continue; /* full simplex */
    int h[4]; redhom(n,faces,h);
    for(int i=1;i<=3;i++) b[i]+=h[i-1];
    if(deg1 && h[0]>0) for(int q=0;q<h[0];q++) deg1[(*nd1)++]=s;
  }
}
#endif
