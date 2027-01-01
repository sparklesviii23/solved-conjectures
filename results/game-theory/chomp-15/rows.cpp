#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
using namespace std;
constexpr int n=15;
int choose[31][31],lambda_[16],prefix[16],height[16],next_rank=0;
vector<uint8_t> grundy;
int rank_after(int i,int j){
    int h=height[j];
    return prefix[i-1]+choose[j+n-i][n-i+1]
          -choose[j-1+n-h][n-h]+prefix[n]-prefix[h];
}
void evaluate(){
    int h=n;
    for(int j=1;j<=lambda_[1];++j){
        while(lambda_[h]<j)--h;
        height[j]=h;
    }
    assert(prefix[n]==next_rank);
    bool hit[n*n+1]={};
    for(int i=1;i<=n;++i){
        for(int j=1;j<=lambda_[i];++j){
            int k=rank_after(i,j);
            if(k==0)continue;
            assert(k>0 && k<next_rank);
            hit[grundy[k]]=true;
        }
    }
    int g=0;while(hit[g])++g;
    assert(g<n*n);
    grundy[next_rank++]=g;
}
void rows(int i,int bound){
    if(i>n){evaluate();return;}
    for(int s=0;s<=bound;s++){
        lambda_[i]=s;
        prefix[i]=prefix[i-1]+choose[s+n-i][n-i+1];
        rows(i+1,s);
    }
}
int main(){
    for(int a=0;a<=2*n;a++){
        choose[a][0]=1;
        for(int b=1;b<=a;b++)choose[a][b]=choose[a-1][b]+choose[a-1][b-1];
    }
    grundy.resize(choose[2*n][n]);
    rows(1,n);
    assert(next_rank==(int)grundy.size());
    printf("states %d\n",next_rank);
    for(int k=1;k<=n;k++){
        int id=0;
        for(int i=1;i<=k;i++)id+=choose[k+n-i][n-i+1];
        printf("square %d %d\n",k,grundy[id]);
    }
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            if(i==1&&j==1){printf("-"); continue;}
            printf(" %d",grundy[rank_after(i,j)]);
        }
        puts("");
    }
}
