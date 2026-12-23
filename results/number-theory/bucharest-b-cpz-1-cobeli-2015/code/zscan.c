/* zscan.c -- exact p-tomography of the Z-game matrix T_{N*} (Cobeli-Prunescu-Zaharescu,
 * arXiv:1511.04315) at the exponent level, with streaming connected-component analysis
 * of the set E = { cells with v_p >= thr }.
 *
 * Exponent recurrence (exact): e[1][n] = v_p(n), e[j][k] = |e[j-1][k] - e[j-1][k+1]|,
 * because v_p(ab/gcd(a,b)^2) = |v_p(a) - v_p(b)|.  Cell (j,k) depends on row-1 cells k..k+j-1,
 * so the triangle over a finite row-1 window is exact.
 *
 * Adjacency: HEX (brick layout of the paper's pictures; neighbours of (j,k) are (j,k-1),(j,k+1),
 * parents (j-1,k),(j-1,k+1), children (j+1,k-1),(j+1,k)) or SQ8 (8-neighbourhood of the
 * unshifted matrix, which adds (j-1,k-1),(j+1,k+1)).
 *
 * Modes:
 *   zscan full  p K thr adj      row 1 = v_p(1..K); triangle of K rows
 *   zscan local p g W thr adj    row 1 = v_p(p^g + r), r=-W..W (needs W < p^g); uses v_p(p^g+r)=v_p(|r|)
 * adj: 0 = HEX, 1 = SQ8.
 * Output: summary lines (see printf's).  A component is "truncated" if it contains a cell on the
 * boundary of the computed region (hypotenuse, or column 0 in local mode); only truncated
 * components can extend outside.  Connections seen inside the region are exact.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef long long ll;
#define MAXR 6
typedef struct {
  int parent;
  ll ncells; int nroots; ll roots[MAXR]; int rootv[MAXR];
  int minrow, maxrow; ll mincol, maxcol; int maxval; int trunc; int west;
} Node;

static Node *pool; static int npool, cappool;
static int newnode(void){ if(npool==cappool){cappool=cappool?cappool*2:1024; pool=realloc(pool,sizeof(Node)*cappool);} memset(&pool[npool],0,sizeof(Node)); pool[npool].parent=npool; pool[npool].minrow=1<<30; pool[npool].mincol=(ll)1<<62; pool[npool].maxcol=-1; return npool++; }
static int findr(int x){ while(pool[x].parent!=x){ pool[x].parent=pool[pool[x].parent].parent; x=pool[x].parent;} return x; }
static void mergestats(Node *a, Node *b){ /* a += b */
  a->ncells+=b->ncells;
  for(int i=0;i<b->nroots && i<MAXR;i++){ if(a->nroots<MAXR){a->roots[a->nroots]=b->roots[i]; a->rootv[a->nroots]=b->rootv[i];} a->nroots++; }
  if(b->nroots>MAXR) a->nroots+=b->nroots-MAXR;
  if(b->minrow<a->minrow)a->minrow=b->minrow; if(b->maxrow>a->maxrow)a->maxrow=b->maxrow;
  if(b->mincol<a->mincol)a->mincol=b->mincol; if(b->maxcol>a->maxcol)a->maxcol=b->maxcol;
  if(b->maxval>a->maxval)a->maxval=b->maxval; a->trunc|=b->trunc; a->west|=b->west;
}
static void unite(int x,int y){ x=findr(x); y=findr(y); if(x==y)return; if(x>y){int t=x;x=y;y=t;} mergestats(&pool[x],&pool[y]); pool[y].parent=x; }

static int vp(ll n, ll p){ int c=0; while(n%p==0){n/=p;c++;} return c; }

/* global analysis state */
static ll P; static int mode; static ll M0; /* local: column offset so that column index c <-> n = M0 - W + c */
static ll Wloc; static int G;
static ll ncomp=0, ncomp_trunc=0, nzero=0, nmulti=0, nmulti_pure=0;
static ll maxdepth_complete=0;
/* per-valuation shape stats (full mode): for complete single-root comps */
#define MAXV 64
static ll shp_cnt[MAXV], shp_cells_min[MAXV], shp_cells_max[MAXV], shp_depth_min[MAXV], shp_depth_max[MAXV], shp_ext_max[MAXV];
static int report_all_multi=20;

static int ispow(ll n){ if(n<=1) return 0; while(n%P==0) n/=P; return n==1; }

static void finalize(int r){
  Node *a=&pool[r]; ncomp++; if(a->trunc) ncomp_trunc++;
  if(a->nroots==0){ nzero++; printf("ZERO-ROOT component rows %d..%d cols %lld..%lld trunc %d\n",a->minrow,a->maxrow,a->mincol,a->maxcol,a->trunc); }
  if(a->nroots>=2){ nmulti++; int npure=0; for(int i=0;i<a->nroots&&i<MAXR;i++) if(mode==0 && ispow(a->roots[i])) npure++;
     if(npure>=2) nmulti_pure++;
     if(report_all_multi-->0){ printf("MULTI-ROOT component nroots %d trunc %d rows %d..%d cols %lld..%lld roots:",a->nroots,a->trunc,a->minrow,a->maxrow,a->mincol,a->maxcol); for(int i=0;i<a->nroots&&i<MAXR;i++) printf(" %lld(v=%d)",a->roots[i],a->rootv[i]); printf("\n"); } }
  if(!a->trunc && a->nroots==1){ int v=a->rootv[0]; if(v<MAXV){ if(shp_cnt[v]==0){shp_cells_min[v]=shp_cells_max[v]=a->ncells; shp_depth_min[v]=shp_depth_max[v]=a->maxrow; shp_ext_max[v]=0;}
      shp_cnt[v]++; if(a->ncells<shp_cells_min[v])shp_cells_min[v]=a->ncells; if(a->ncells>shp_cells_max[v])shp_cells_max[v]=a->ncells;
      if(a->maxrow<shp_depth_min[v])shp_depth_min[v]=a->maxrow; if(a->maxrow>shp_depth_max[v])shp_depth_max[v]=a->maxrow;
      ll ext=a->roots[0]-a->mincol; if(ext>shp_ext_max[v])shp_ext_max[v]=ext; }
    if(a->maxrow>maxdepth_complete) maxdepth_complete=a->maxrow; }
  /* report S(p,g) */
  for(int i=0;i<a->nroots&&i<MAXR;i++){ ll n=a->roots[i];
    if((mode==0 && ispow(n) && a->rootv[i]>=2) || (mode==1 && n==M0)){
      printf("SOLITON p=%lld g=%d root=%lld comp_roots=%d cells=%lld depth=%d cols=[root-%lld, root+%lld] maxval=%d trunc=%d\n",P,a->rootv[i],n,a->nroots,a->ncells,a->maxrow,n-a->mincol,a->maxcol-n,a->maxval,a->trunc);
    } }
}

int main(int argc,char**argv){
  if(argc<2){fprintf(stderr,"usage\n");return 1;}
  int thr, adj; ll L;
  if(!strcmp(argv[1],"full")){ mode=0; P=atoll(argv[2]); L=atoll(argv[3]); thr=atoi(argv[4]); adj=atoi(argv[5]); }
  else { mode=1; P=atoll(argv[2]); G=atoi(argv[3]); Wloc=atoll(argv[4]); thr=atoi(argv[5]); adj=atoi(argv[6]); L=2*Wloc+1; }
  uint8_t *row=malloc(L), *nrow=malloc(L);
  /* row 1 */
  if(mode==0){ for(ll c=0;c<L;c++) row[c]=vp(c+1,P); }
  else { /* M0 = p^g as a column label; we only need v_p(p^g + r) = v_p(|r|) for 0<|r|<p^g */
    __int128 pg=1; int big=0; for(int i=0;i<G;i++){ pg*=P; if(pg>((__int128)1<<62)){big=1;break;} }
    if(!big && pg<=Wloc){fprintf(stderr,"W too large\n");return 1;}
    if(G>250){fprintf(stderr,"g too large for uint8\n");return 1;}
    M0 = big ? ((ll)1<<61) : (ll)pg; /* label only; offsets are reported relative to the root */
    for(ll c=0;c<L;c++){ ll r=c-Wloc; row[c]= r==0? G : vp(r<0?-r:r,P); }
  }
  ll *ps=malloc(sizeof(ll)*(L+1)), *pe=malloc(sizeof(ll)*(L+1)); int *pn=malloc(sizeof(int)*(L+1)); ll npr=0;
  ll *cs=malloc(sizeof(ll)*(L+1)), *ce=malloc(sizeof(ll)*(L+1)); int *cn=malloc(sizeof(int)*(L+1)); ll ncr=0;
  int *map=NULL; ll mapcap=0;
  ll westrows_cnt=0; int westshow=10;
  for(ll j=1;j<=L;j++){ ll len=L-j+1; /* row j has columns 0..len-1 */
    if(mode==0 && row[0]>=2){ westrows_cnt++; if(westshow-->0) printf("WEST v_p>=2 at row %lld value %d\n",j,row[0]); }
    /* runs */
    ncr=0;
    for(ll c=0;c<len;){ if(row[c]>=thr){ ll a=c; while(c<len && row[c]>=thr) c++; ll b=c-1;
        int nd=newnode(); Node *x=&pool[nd]; x->ncells=b-a+1; x->minrow=x->maxrow=(int)j;
        ll off = (mode==0)? 1 : (M0-Wloc); x->mincol=a+off; x->maxcol=b+off;
        int mv=0; for(ll t=a;t<=b;t++) if(row[t]>mv) mv=row[t]; x->maxval=mv;
        if(b==len-1) x->trunc=1; if(mode==1 && a==0) x->trunc=1; if(mode==0 && a==0) x->west=1;
        if(j==1){ for(ll t=a;t<=b;t++){ if(x->nroots<MAXR){ x->roots[x->nroots]=t+off; x->rootv[x->nroots]=row[t]; } x->nroots++; } }
        cs[ncr]=a; ce[ncr]=b; cn[ncr]=nd; ncr++; } else c++; }
    /* link with previous row: run [a,b] adjacent to prev cols [a-adj, b+1] */
    ll q=0; for(ll i=0;i<ncr;i++){ ll lo=cs[i]-adj, hi=ce[i]+1;
      while(q<npr && pe[q]<lo) q++;
      for(ll t=q;t<npr && ps[t]<=hi;t++) unite(cn[i],pn[t]); }
    /* finalize prev components not alive */
    int total=npool; if(mapcap<total){ mapcap=total*2; map=realloc(map,sizeof(int)*mapcap); }
    for(int i=0;i<total;i++) map[i]=-2; /* -2 unknown */
    for(ll i=0;i<ncr;i++) map[findr(cn[i])]=-1; /* alive */
    for(ll t=0;t<npr;t++){ int r=findr(pn[t]); if(map[r]==-2){ finalize(r); map[r]=-3; } }
    /* compact: new pool containing alive roots */
    { int *rootof=malloc(sizeof(int)*(ncr+1)); for(ll i=0;i<ncr;i++) rootof[i]=findr(cn[i]);
      Node *np=malloc(sizeof(Node)*(ncr+1)); int nn=0;
      for(ll i=0;i<ncr;i++){ int r=rootof[i]; if(map[r]==-1){ np[nn]=pool[r]; np[nn].parent=nn; map[r]=nn; nn++; } cn[i]=map[r]; }
      free(rootof); free(pool); pool=np; npool=nn; cappool=ncr+1; }
    /* swap runs */
    { ll *t; int *tn; t=ps;ps=cs;cs=t; t=pe;pe=ce;ce=t; tn=pn;pn=cn;cn=tn; npr=ncr; }
    /* next row */
    if(j<L){ for(ll c=0;c<len-1;c++){ int d=(int)row[c]-(int)row[c+1]; nrow[c]=(uint8_t)(d<0?-d:d);} uint8_t*t=row;row=nrow;nrow=t; }
  }
  { int *seen=calloc(npool+1,sizeof(int)); for(ll t=0;t<npr;t++){ int r=findr(pn[t]); if(!seen[r]){ seen[r]=1; pool[r].trunc=1; finalize(r);} } free(seen); }
  printf("SUMMARY mode=%s p=%lld L=%lld thr=%d adj=%s components=%lld truncated=%lld zero_root=%lld multi_root=%lld multi_root_with_2_pure_powers=%lld max_depth_complete=%lld west_rows_vp>=2=%lld\n",
     mode?"local":"full",P,L,thr,adj?"SQ8":"HEX",ncomp,ncomp_trunc,nzero,nmulti,nmulti_pure,maxdepth_complete,westrows_cnt);
  if(mode==0) for(int v=0;v<MAXV;v++) if(shp_cnt[v]) printf("SHAPE v=%d count=%lld cells=[%lld,%lld] depth=[%lld,%lld] max_left_extent=%lld\n",v,shp_cnt[v],shp_cells_min[v],shp_cells_max[v],shp_depth_min[v],shp_depth_max[v],shp_ext_max[v]);
  return 0;
}
