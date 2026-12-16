// Enumerate all f-vectors (Kruskal-Katona) of simplicial complexes Delta on <= n vertices,
// Delta != full simplex. alpha_j(S/I)=f_{j-1}, alpha_j(I)=C(n,j)-alpha_j(S/I).
// hdepth via BKU: max{d: beta_k^d>=0 all k<=d}. Record max of hdepth(S/I)-hdepth(I) per n and per q.
#include <stdio.h>
#include <stdlib.h>
typedef __int128 i128;
static long long C[64][64];
int n; long long a[64]; long long cnt=0;
int maxdiff_by_q[64]; long long ex_by_q[64][64];
// lower shadow size of m k-sets (KK)
long long shadow(long long m,int k){ if(m==0||k==0) return 0; long long s=0; int kk=k;
  while(m>0 && kk>0){ int t=kk; while(C[t+1][kk]<=m) t++; s+=C[t][kk-1]; m-=C[t][kk]; kk--; } return s; }
long long maxnext(long long prev,int k){ // max m (<=C(n,k)) with shadow_k(m)<=prev
  long long lo=0,hi=C[n][k]; while(lo<hi){ long long mid=(lo+hi+1)/2; if(shadow(mid,k)<=prev) lo=mid; else hi=mid-1;} return lo; }
int hd(long long *al){ int best=-1;
  for(int d=0;d<=n;d++){ int ok=1; for(int k=0;k<=d&&ok;k++){ i128 b=0; for(int j=0;j<=k;j++){ i128 t=(i128)C[d-j][k-j]*al[j]; b+=((k-j)&1)?-t:t;} if(b<0) ok=0;} if(ok) best=d; }
  return best; }
void eval(int top){ long long A[64],B[64]; int full=1;
  for(int j=0;j<=n;j++){ A[j]=(j<=top)?a[j]:0; B[j]=C[n][j]-A[j]; if(B[j]) full=0; }
  if(full) return; // I=0
  cnt++;
  int q=hd(A), h=hd(B); int df=q-h;
  if(df>maxdiff_by_q[q]){ maxdiff_by_q[q]=df; for(int j=0;j<=n;j++) ex_by_q[q][j]=A[j]; }
}
void dfs(int k){ // a[0..k-1] fixed; choose a[k]
  if(k>n){ eval(n); return; }
  long long M=maxnext(a[k-1],k);
  for(long long m=0;m<=M;m++){ a[k]=m; if(m==0){ eval(k-1); continue;} dfs(k+1); }
}
int main(int argc,char**argv){ n=atoi(argv[1]);
  for(int i=0;i<64;i++){C[i][0]=1; for(int j=1;j<=i;j++) C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  for(int i=0;i<64;i++) maxdiff_by_q[i]=-1000;
  a[0]=1; dfs(1);
  printf("n=%d fvectors=%lld\n",n,cnt);
  int gm=-1000; for(int q=0;q<=n;q++) if(maxdiff_by_q[q]>-1000){ printf(" q=%d maxdiff=%d alpha(S/I)=",q,maxdiff_by_q[q]); for(int j=0;j<=n;j++) printf("%lld ",ex_by_q[q][j]); printf("\n"); if(maxdiff_by_q[q]>gm) gm=maxdiff_by_q[q]; }
  printf("overall max hdepth(S/I)-hdepth(I) = %d\n",gm); return 0; }
