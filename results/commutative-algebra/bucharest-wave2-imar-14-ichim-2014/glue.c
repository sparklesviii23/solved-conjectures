/* glue: random search for pairs (X, A): X a shellable 3-ball, A a 2-ball subcomplex of X, such that the relative
   complex Psi = X \ A
     (A required to be an INDUCED subcomplex of X, so that copies of X meet exactly in A)
     (T1) has no interval partition with all tops facets of X  (would give, by gluing |A|+1 copies of X along A,
          a Cohen-Macaulay non-partitionable complex, i.e. a counterexample to Conj 6.2(2)), or
     (T2) has no interval partition with all bottoms of size <= 3 (tops free)  (input for the (1)-test of the
          Alexander dual of the glued complex, see result.md section 6).
   Usage: glue vmax tries seed [nflips]   (nflips: random interior 2-3 / 3-2 bistellar moves applied to X first,
   which keep X a 3-ball but can destroy shellability) */
#include "sdl.h"
static int n,N; static unsigned char XX[MAXS], A[MAXS], P[MAXS];
static uint64_t rs=0x9E3779B97F4A7C15ULL; static uint64_t rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static void closedown(unsigned char *D){ for(int s=N-1;s>=0;s--) if(D[s]) for(int v=0;v<n;v++) if(s>>v&1) D[s&~(1<<v)]=1; }
static int cnt_cof(unsigned char *D,int t,int sz){ int c=0; for(int v=0;v<n;v++) if(!(t>>v&1)&&D[t|1<<v]&&pc(t|1<<v)==sz) c++; return c; }
/* shelling step check: faces of G present in D are exactly those inside the present codim-1 faces of G */
static int shell_ok(unsigned char *D,int G,int *nshare){
  int sh=0, mask[8], m=0;
  for(int v=0;v<n;v++) if(G>>v&1){ int t=G&~(1<<v); if(D[t]){ mask[m++]=t; sh++; } }
  *nshare=sh; if(sh==0||sh==pc(G)) return 0;
  for(int T=(G-1)&G;;T=(T-1)&G){ if(D[T]){ int ok=0; for(int i=0;i<m;i++) if((T&mask[i])==T){ok=1;break;} if(!ok) return 0; } if(T==0)break; }
  return 1;
}
/* interior bistellar moves on the facet list (keep a 3-ball): 2-3 and 3-2 */
static int ntets; static int tets[4096];
static void rebuild(void){ memset(XX,0,N); for(int i=0;i<ntets;i++) XX[tets[i]]=1; closedown(XX); }
static int istet(int t){ for(int i=0;i<ntets;i++) if(tets[i]==t) return i; return -1; }
static void flips(int nfl){
  ntets=0; for(int s=0;s<N;s++) if(XX[s]&&pc(s)==4) tets[ntets++]=s;
  for(int f=0;f<nfl;f++){
    if(rnd()&1){ /* 2-3: interior triangle abc in tets abcd, abce; edge de absent */
      int i=rnd()%ntets, j=rnd()%ntets; if(i==j) continue; int t=tets[i]&tets[j]; if(pc(t)!=3) continue;
      int d=tets[i]&~t, e=tets[j]&~t; if(XX[d|e]) continue;
      int a[3],m=0; for(int v=0;v<n;v++) if(t>>v&1) a[m++]=v;
      int nt[3]={ (d|e|1<<a[0]|1<<a[1]), (d|e|1<<a[0]|1<<a[2]), (d|e|1<<a[1]|1<<a[2]) };
      int hi=i>j?i:j, lo=i<j?i:j; tets[hi]=tets[--ntets]; tets[lo]=tets[--ntets];
      for(int q=0;q<3;q++) tets[ntets++]=nt[q]; rebuild();
    } else { /* 3-2: interior edge de of degree 3 with link triangle abc absent */
      int i=rnd()%ntets; int T=tets[i]; int u=-1,w=-1; int c=0; for(int v=0;v<n;v++) if(T>>v&1){ if(c==0)u=v; else if(c==1)w=v; c++; }
      int e=(1<<u)|(1<<w); int idx[8],k=0; for(int q=0;q<ntets;q++) if((tets[q]&e)==e){ if(k<8) idx[k]=q; k++; }
      if(k!=3) continue; int L=0; for(int q=0;q<3;q++) L|=tets[idx[q]]&~e; if(pc(L)!=3||XX[L]) continue;
      /* edge must be interior: every triangle containing it lies in 2 tets -> link is a closed cycle of 3 edges */
      int ok=1; for(int q=0;q<3;q++){ int tri=tets[idx[q]]; for(int v=0;v<n;v++) if((tri>>v&1)&&!(e>>v&1)){ int tt=tri&~(1<<v); int cnt=0; for(int r=0;r<ntets;r++) if((tets[r]&tt)==tt) cnt++; if(cnt!=2) ok=0; } }
      if(!ok) continue;
      int nt0=L|1<<u, nt1=L|1<<w;
      int sid[3]={idx[0],idx[1],idx[2]}; for(int a=0;a<3;a++) for(int b=a+1;b<3;b++) if(sid[a]<sid[b]){int x=sid[a];sid[a]=sid[b];sid[b]=x;}
      for(int a=0;a<3;a++) tets[sid[a]]=tets[--ntets];
      tets[ntets++]=nt0; tets[ntets++]=nt1; rebuild();
    }
  }
}
int main(int argc,char**argv){
  int vmax=atoi(argv[1]); long long tries=atoll(argv[2]); rs^=atoll(argv[3])*0x2545F4914F6CDD1DULL; rnd();
  n=vmax; N=1<<n; long long h1=0,h2=0,tested=0,nonind=0;
  for(long long it=0;it<tries;it++){
    memset(XX,0,N); XX[0xF]=1; closedown(XX); int nv=4; int ntet=1; int target=3+rnd()%30;
    for(int step=0;step<400&&ntet<target;step++){
      /* random boundary triangle */
      int t=rnd()%N; if(pc(t)!=3||!XX[t]||cnt_cof(XX,t,4)!=1) continue;
      int w; if(nv<vmax&&(rnd()%3==0)) w=nv; else { w=rnd()%nv; if(t>>w&1) continue; }
      int G=t|1<<w; if(XX[G]) continue;
      int sh; if(!shell_ok(XX,G,&sh)) continue;
      /* pseudomanifold: every shared triangle must be a boundary triangle */
      int bad=0; for(int v=0;v<n;v++) if(G>>v&1){ int tt=G&~(1<<v); if(XX[tt]&&cnt_cof(XX,tt,4)!=1) bad=1; } if(bad) continue;
      XX[G]=1; closedown(XX); ntet++; if(w==nv) nv++;
    }
    if(argc>4) flips(atoi(argv[4]));
    /* A: random 2-ball inside X via 2-dim shelling of triangles of X */
    for(int rep=0;rep<20;rep++){
      memset(A,0,N); int t0; do{ t0=rnd()%N; }while(pc(t0)!=3||!XX[t0]); A[t0]=1; closedown(A); int na=1, tgt=1+rnd()%12;
      for(int step=0;step<300&&na<tgt;step++){
        int t=rnd()%N; if(pc(t)!=3||!XX[t]||A[t]) continue;
        int sh; if(!shell_ok(A,t,&sh)) continue;
        int bad=0; for(int v=0;v<n;v++) if(t>>v&1){ int e=t&~(1<<v); if(A[e]&&cnt_cof(A,e,3)!=1) bad=1; } if(bad) continue;
        A[t]=1; closedown(A); na++;
      }
      { int VA=0; for(int s=0;s<N;s++) if(A[s]) VA|=s; int ind=1; for(int s=0;s<N;s++) if(XX[s]&&(s&VA)==s&&!A[s]){ind=0;break;} if(!ind){ nonind++; continue; } }
      for(int s=0;s<N;s++) P[s]=XX[s]&&!A[s];
      tested++;
      int r1=part_k(P,n,4,2000000,NULL,NULL,NULL);
      static unsigned char Q[MAXS]; for(int s=0;s<N;s++) Q[s]=P[(N-1)&~s];
      int r2=part_k(Q,n,n-3,2000000,NULL,NULL,NULL);
      if(r1!=1||r2!=1){
        printf("HIT T1=%d T2=%d  X:",r1,r2); for(int s=0;s<N;s++) if(XX[s]&&pc(s)==4) printf(" %x",s);
        printf("  A:"); for(int s=0;s<N;s++) if(A[s]&&pc(s)==3) printf(" %x",s); printf("\n"); fflush(stdout);
        if(r1!=1) h1++; if(r2!=1) h2++;
      }
    }
  }
  printf("glue vmax=%d induced pairs tested=%lld (non-induced skipped %lld)  T1-fail=%lld T2-fail=%lld\n",vmax,tested,nonind,h1,h2);
  return 0;
}
