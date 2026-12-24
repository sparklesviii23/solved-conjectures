/* sqbow.c R s [delta]: unit-distance graph G_{R,s} on the grid (1/s)Z^2 in [0,R]^2 (edge iff Euclidean distance <= 1).
   prints n, diam, eta = max_{p,q} (d_G(p,q) - |p-q|) (>=0 always), exact bow profile B[L] and mu(lam),
   the Lemma-E bound 4eta + 2 eta diam/(lam+1-eta), and (if 3rd arg given) exact 2delta.
   Bow profile uses the 8 symmetries of the square: v restricted to a fundamental domain, weight irrelevant (max). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int R,s,N,n; static short *D;
#define d(a,b) D[(size_t)(a)*n+(b)]
int main(int argc,char**argv){
  R=atoi(argv[1]); s=atoi(argv[2]); N=R*s; n=(N+1)*(N+1);
  int no=0, (*off)[2]=malloc(sizeof(int[2])*(2*s+1)*(2*s+1));
  for(int a=-s;a<=s;a++)for(int b=-s;b<=s;b++) if((a||b)&&a*a+b*b<=s*s){off[no][0]=a;off[no][1]=b;no++;}
  D=malloc(sizeof(short)*(size_t)n*n); int *q=malloc(sizeof(int)*n);
  for(int src=0;src<n;src++){ short *Ds=&D[(size_t)src*n]; for(int i=0;i<n;i++) Ds[i]=-1; Ds[src]=0; int h=0,t=0; q[t++]=src;
    while(h<t){ int u=q[h++], ui=u/(N+1), uj=u%(N+1);
      for(int k=0;k<no;k++){ int vi=ui+off[k][0], vj=uj+off[k][1]; if(vi<0||vj<0||vi>N||vj>N) continue; int v=vi*(N+1)+vj;
        if(Ds[v]<0){Ds[v]=Ds[u]+1;q[t++]=v;} } } }
  int diam=0; double eta=0;
  for(int a=0;a<n;a++)for(int b=0;b<n;b++){ int x=d(a,b); if(x>diam)diam=x;
    double e=x-hypot((a/(N+1))-(b/(N+1)),(a%(N+1))-(b%(N+1)))/s; if(e>eta)eta=e; }
  int *B=calloc(diam+2,sizeof(int)); int *U=malloc(sizeof(int)*n),*X=malloc(sizeof(int)*n);
  for(int v=0;v<n;v++){ int vi=v/(N+1), vj=v%(N+1); if(!(vi<=vj && 2*vj<=N)) continue; /* fundamental domain */
    for(int w=0;w<n;w++){ int L=d(v,w); if(L<1) continue; int nu=0,nx=0;
      for(int u=0;u<n;u++) if(d(u,w)==d(u,v)+L) U[nu++]=u;
      for(int x=0;x<n;x++) if(d(v,x)==L+d(w,x)) X[nx++]=x;
      int best=B[L];
      for(int a=0;a<nu;a++){ int u=U[a]; short *Du=&D[(size_t)u*n]; int base=d(u,v)+L;
        for(int b=0;b<nx;b++){ int x=X[b]; int df=base+d(w,x)-Du[x]; if(df>best) best=df; } }
      B[L]=best; } }
  printf("sq R=%d s=%d n=%d diam=%d eta=%.4f\n B[L]:",R,s,n,diam,eta); for(int L=1;L<=diam;L++) printf(" %d",B[L]);
  printf("\n mu(lam) exact vs LemmaE bound:"); for(int lam=0;lam<diam;lam++){int mx=0; for(int L=lam+1;L<=diam;L++) if(B[L]>mx)mx=B[L];
    double bd = (lam+1-eta>0)? 4*eta+2*eta*diam/(lam+1-eta) : -1; printf(" [%d: %d <= %.1f]",lam,mx,bd);} printf("\n");
  if(argc>3){ int best=0; for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int e=c+1;e<n;e++){
      int s1=d(a,b)+d(c,e),s2=d(a,c)+d(b,e),s3=d(a,e)+d(b,c),t; if(s1<s2){t=s1;s1=s2;s2=t;} if(s2<s3){t=s2;s2=s3;s3=t;} if(s1<s2){t=s1;s1=s2;s2=t;}
      if(s1-s2>best)best=s1-s2;} printf(" 2delta=%d\n",best);} 
  else { int c1=0,c2=N,c3=n-1,c4=N*(N+1); int s1=d(c1,c3)+d(c2,c4), s2=d(c1,c2)+d(c3,c4), s3=d(c1,c4)+d(c2,c3); int m2=s2>s3?s2:s3; printf(" corner 2delta lower bound=%d\n",s1-m2);} 
  return 0; }
