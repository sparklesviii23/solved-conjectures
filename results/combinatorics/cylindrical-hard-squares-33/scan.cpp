// Second computation. Full height, unsigned 63-bit moduli.
#include <cstdint>
#include <vector>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cassert>
using namespace std;
using U=uint64_t;
inline U plusmod(U a,U b,U p){U s=a+b;return s<p?s:s-p;}
int f[34];
// New prefix indexed by its last column first. The remaining old word
// is indexed by its first column first. Noncyclic legal words rank as
// 0 + any legal word, then 10 + any legal word.
void update(const U* __restrict a,U* __restrict b,int k,int r,U p){
  int next=f[r-1],len=f[max(r-2,0)];
  for(int j=0;j<f[k];j++){
     const U *u=a+size_t(j)*f[r];U *v=b+size_t(j)*next;
     for(int i=0;i<len;i++)v[i]=plusmod(u[i],u[next+i],p);
     copy(u+len,u+next,v+len);
     if(!k||j<f[k-1])copy(u,u+next,v+size_t(f[k])*next);
  }
}
U wazir(int n,U p){
  f[0]=1;f[1]=2;
  for(int i=2;i<=n;i++)f[i]=f[i-1]+f[i-2];
  int largest=0;for(int k=0;k<=n;k++)largest=max(largest,f[k]*f[n-k]);
  vector<U> a(largest),b(largest);vector<int> excluded;
  for(int j=0;j<f[n];j++){
      int t=j;
      for(int i=n;i>=2;i--){
         if(t>=f[i-1]){t-=f[i-1];--i;}
      }
      if(t==1&&j>=f[n-1])excluded.push_back(j);
      else a[j]=1;
  }
  for(int h=1;h<n;h++){
      for(int k=0;k<n;k++){update(a.data(),b.data(),k,n-k,p);a.swap(b);}
      for(int j:excluded)a[j]=0;
  }
  U answer=0;
  for(int j=0;j<f[n];j++)answer=plusmod(answer,a[j],p);
  return answer;
}
int main(int argc,char**argv){
 assert(argc>=3);
 int n=atoi(argv[1]);assert(n>=2&&n<=33);
 for(int k=2;k<argc;k++){
    U p=strtoull(argv[k],nullptr,10);assert(p>1&&p<(1ULL<<63));
    U s=wazir(n,p);
    printf("%d %llu %llu\n",n,(unsigned long long)p,(unsigned long long)s);fflush(stdout);
 }
}
