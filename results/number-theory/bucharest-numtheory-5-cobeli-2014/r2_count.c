// r2_count.c : exact count of admissible valence chains (positive-area tiles of the
// order-r tessellation of the Farey triangle under the BCZ map), by norm (max entry).
// Usage: ./r2_count R0 R1 [M]   prints for each r: C(r) computed at M and M+5 (must agree),
//        and the list a_r(m)-r for m=1..mlast (mlast = last m with a_r(m)!=r).
// Exact rational arithmetic (int64 num/den, __int128 intermediates).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll; typedef __int128 LL;
typedef struct { ll n, d; } Q;
static ll gcdl(ll a, ll b){ if(a<0)a=-a; if(b<0)b=-b; while(b){ll t=a%b;a=b;b=t;} return a; }
static Q mk(LL n, LL d){ if(d<0){n=-n;d=-d;} LL a=n<0?-n:n, b=d; while(b){LL t=a%b;a=b;b=t;}
  if(a==0)a=1; n/=a; d/=a; if(n>(LL)4e18||n<-(LL)4e18||d>(LL)4e18){fprintf(stderr,"overflow\n");exit(1);} Q q={(ll)n,(ll)d}; return q; }
typedef struct { Q x, y; } P;
#define MAXV 64
typedef struct { int m; P v[MAXV]; } Poly;
// sign-correct evaluation of a*x+b*y+c for rational point, returns numerator over common den (den>0)
static Q ev(ll a, ll b, ll c, P p){ // a x + b y + c
  LL d = (LL)p.x.d * p.y.d;
  LL n = (LL)a*p.x.n*p.y.d + (LL)b*p.y.n*p.x.d + (LL)c*d;
  return mk(n,d);
}
static int sgn(Q q){ return q.n>0 ? 1 : (q.n<0 ? -1 : 0); }
static Q qsub(Q a, Q b){ return mk((LL)a.n*b.d-(LL)b.n*a.d,(LL)a.d*b.d); }
static Q qadd(Q a, Q b){ return mk((LL)a.n*b.d+(LL)b.n*a.d,(LL)a.d*b.d); }
static Q qmul(Q a, Q b){ return mk((LL)a.n*b.n,(LL)a.d*b.d); }
static Q qdiv(Q a, Q b){ return mk((LL)a.n*b.d,(LL)a.d*b.n); }
static int qcmp(Q a, Q b){ LL l=(LL)a.n*b.d, r=(LL)b.n*a.d; return l<r?-1:(l>r?1:0); }
static void clip(const Poly*in, Poly*out, ll a, ll b, ll c){ // keep a x + b y + c >= 0
  out->m=0; int m=in->m;
  for(int i=0;i<m;i++){ P p=in->v[i], q=in->v[(i+1)%m];
    Q fp=ev(a,b,c,p), fq=ev(a,b,c,q); int sp=sgn(fp), sq=sgn(fq);
    if(sp>=0) out->v[out->m++]=p;
    if((sp>0&&sq<0)||(sp<0&&sq>0)){ Q t=qdiv(fp,qsub(fp,fq));
      P z={ qadd(p.x,qmul(t,qsub(q.x,p.x))), qadd(p.y,qmul(t,qsub(q.y,p.y))) }; out->v[out->m++]=z; }
    if(out->m>=MAXV-1){fprintf(stderr,"too many vertices\n");exit(1);} }
}
static int posarea(const Poly*p){ if(p->m<3) return 0; // exact twice-area sign
  Q s={0,1}; for(int i=0;i<p->m;i++){ P a=p->v[i], b=p->v[(i+1)%p->m];
    s=qadd(s, qsub(qmul(a.x,b.y),qmul(b.x,a.y))); } return s.n!=0; }
static int R; static int NM; static ll *cnt; // cnt[mx]
static void dfs(const Poly*p,int depth,int mx){
  if(depth==R){ cnt[mx]++; return; }
  // range of k=floor((1+u)/v) over polygon (extremes at vertices)
  int hasz=0; Q lo={0,1}, hi={0,1}; int first=1;
  for(int i=0;i<p->m;i++){ P v=p->v[i]; if(v.y.n==0){hasz=1;continue;}
    Q f=qdiv(qadd(v.x,(Q){1,1}),v.y); if(first){lo=hi=f;first=0;} else { if(qcmp(f,lo)<0)lo=f; if(qcmp(f,hi)>0)hi=f; } }
  ll kmin = first?1: lo.n/lo.d; if(kmin<1)kmin=1;
  ll kmax = hasz? NM : hi.n/hi.d; if(kmax>NM)kmax=NM;
  if(hasz && !first){ /* lo still valid lower bound */ }
  for(ll k=kmin;k<=kmax;k++){ Poly a,b; clip(p,&a,1,-k,1); clip(&a,&b,-1,k+1,-1);
    if(!posarea(&b)) continue;
    Poly c; c.m=b.m; for(int i=0;i<b.m;i++){ P v=b.v[i]; Q nx=v.y; Q ny=qsub(qmul((Q){k,1},v.y),v.x); c.v[i].x=nx; c.v[i].y=ny; }
    dfs(&c,depth+1, k>mx?(int)k:mx); }
}
int main(int argc,char**argv){
  int r0=atoi(argv[1]), r1=atoi(argv[2]); int Mfix = argc>3? atoi(argv[3]) : 0;
  for(int r=r0;r<=r1;r++){ R=r; int M = Mfix? Mfix : 4*r+12; NM=M+5;
    cnt=calloc(NM+1,sizeof(ll));
    Poly t; t.m=3; t.v[0]=(P){{0,1},{1,1}}; t.v[1]=(P){{1,1},{1,1}}; t.v[2]=(P){{1,1},{0,1}};
    dfs(&t,0,0);
    ll s1=0,s2=0; for(int m=1;m<=M;m++) s1+=cnt[m]-r; for(int m=1;m<=NM;m++) s2+=cnt[m]-r;
    int last=0; for(int m=1;m<=NM;m++) if(cnt[m]!=r) last=m;
    printf("%d %lld %s last=%d :",r,s1, s1==s2?"ok":"MISMATCH", last);
    for(int m=1;m<=last;m++) printf(" %lld",cnt[m]-r); printf("\n"); fflush(stdout); free(cnt); }
}
