#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
using namespace std;
int n; int d[40]; long long cats[9];
bool graphical(int s){if(s%2)return false;int t=0;for(int k=1;k<=n;k++){t+=d[k-1];int M=k*(k-1);for(int j=k;j<n;j++)M+=min(d[j],k);if(t>M)return false;}return true;}
bool partitions(int m){for(int k=4;k<=n;k++){int r=(k+4)/3;if(2*r>k)continue;int v[40]={};for(int j=0;j<n;j++)*min_element(v,v+k)+=d[j];sort(v,v+k,greater<int>());int s=0;for(int j=0;j<r;j++)s+=v[j];if(s<=m)return true;}return false;}
void seq(int i,int ub,int s){if(i<n){for(int j=ub;j>=2;j--){d[i]=j;seq(i+1,j,s+j);}return;}if(!graphical(s))return;cats[0]++;int m=s/2;if(2*d[0]>m){cats[1]++;return;}if(partitions(m)){cats[2]++;return;}
int P=n/2,g2=0;for(int j=0;j<n;j+=2){int g=d[j]-(j+1<n?d[j+1]:0);g2+=g*g;}if(m>=3*P&&(m-3*P)*(m-3*P)>=4*g2){cats[3]++;return;}
for(int j=n-1;j>=0;j--){int ct=0;for(int k=0;k<n;k++) if(k!=j&&(d[j]+d[k]>6||d[j]+d[k]>m))ct++;if(ct<d[j]){cats[4]++;return;}}
for(int j=0;j<n;j++)printf("%d%c",d[j],j+1==n?'\n':' ');cats[5]++;}
int main(int argc,char**argv){n=atoi(argv[1]);seq(0,n-1,0);for(auto x:cats)fprintf(stderr,"%lld ",x);fprintf(stderr,"\n");}
