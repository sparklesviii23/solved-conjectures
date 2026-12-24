/* l1check: computer check of Theorem L (layer 1, tight case n = d + q(d+1)) for all d,q with n <= NMAX:
   |Y_F| = q; intervals [F, F u Y_F] pairwise disjoint; every (d+1)-set covered; layer 1 closed under deleting
   a point (sizes >= d); level counts of layer 1 = C(n,d) C(q, j-d). Y_F by the window criterion directly
   (independent of the Lindley scan used in gen3.c). */
#include <stdio.h>
#include <stdlib.h>
static int pc(unsigned x){return __builtin_popcount(x);}
int main(int argc,char**argv){ int NMAX=atoi(argv[1]);
  for(int d=1;d<=NMAX;d++) for(int q=1;;q++){ int n=d+q*(d+1); if(n>NMAX) break;
    unsigned N=1u<<n; unsigned char *L=calloc(N,1); long over=0, badY=0;
    for(unsigned F=0;F<N;F++){ if(pc(F)!=d) continue; unsigned Y=0;
      for(int y=0;y<n;y++){ if(F>>y&1) continue; int ok=1; long s=0;
        for(int j=1;j<=n-1 && ok;j++){ int i=((y-j)%n+n)%n; s+= (F>>i&1)? q : -1; if(s>0) ok=0; }
        if(ok) Y|=1u<<y; }
      if(pc(Y)!=q) badY++;
      unsigned t=Y; while(1){ unsigned S=F|t; if(L[S]) over++; L[S]=1; if(!t) break; t=(t-1)&Y; } }
    long miss=0, notclosed=0; long cnt[33]={0};
    for(unsigned S=0;S<N;S++){ int p=pc(S); if(p==d+1 && !L[S]) miss++;
      if(L[S]){ cnt[p]++; if(p>d) for(int i=0;i<n;i++) if(S>>i&1) if(!L[S&~(1u<<i)]){notclosed++;break;} } }
    long badcnt=0; double Cnd=1; for(int i=0;i<d;i++) Cnd=Cnd*(n-i)/(i+1);
    for(int j=d;j<=d+q;j++){ double c=1; for(int i=0;i<j-d;i++) c=c*(q-i)/(i+1); if((long)(Cnd*c+0.5)!=cnt[j]) badcnt++; }
    printf("d=%d q=%d n=%d: |Y_F|!=q %ld, overlaps %ld, uncovered (d+1)-sets %ld, not closed %ld, bad level counts %ld %s\n",
      d,q,n,badY,over,miss,notclosed,badcnt,(badY||over||miss||notclosed||badcnt)?"FAIL":"OK");
    free(L); }
  return 0; }
