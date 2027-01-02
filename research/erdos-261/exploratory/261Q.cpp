#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
struct W {int x,d; double p;};
int main(int argc,char**argv){
 vector<W> p={{0,0,1.0}}; int m=atoi(argv[1]);
 for(int r=1;r<=m;r++){
 int N=1<<r; vector<W> q;
 for(auto [x,d,w]:p)for(int e=-1;e<=1;e++)q.push_back({x+e*N/2,d+e*(r-1)*N/2,w*(e?.25:.5)});
 swap(p,q);
 vector<double>tab(N);
 for(int i=0;i<N;i++)tab[i]=1+cos(2*M_PI*i/N);
 vector<double> vals;
 int tests=min(64,(N/2)*(N/2));
 for(int v=0;v<tests;v++){
 int a=(v==0?1:((v*17345217u+37)&(N-1))|1),u=(v==0?1:((v*712493032u+57)&(N-1))|1);
 double tot=0;
 for(auto [x,d,w]:p){
   for(int i=1;i<=r;i++){
    w*=tab[((a*(unsigned(d)+(u+i)*unsigned(x)))<<(r-i))&(N-1)];
    if(!w)break;
   }
   tot+=w;
 }
 vals.push_back(tot);
 }
 double a=0;
 for(auto x:vals)a+=x/tests;
 printf("%2d %.6g f0 %.6g min %.6g max %.6g\n",r,a,vals[0],*min_element(vals.begin(),vals.end()),*max_element(vals.begin(),vals.end()));fflush(stdout);
 }
}
