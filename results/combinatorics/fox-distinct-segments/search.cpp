#include <initializer_list>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
using U=uint32_t;
using Count=uint64_t;
struct Board {
    int n;
    U lines[2][17]={};
    Count count[17][17]={};
    uint64_t visits=0;
    void search(int a,int b,int axis,U available,int first){
        if(a==n && b==n){
            ++count[first][n-__builtin_popcount(available)]; return;
        }
        if(!available)return;
        ++visits;
        for(int dir:{1,-1}){
            U painted=0;
            for(int j=1,c=a+dir;0<=c&&c<=n;j++,c+=dir){
                U bit=1u<<c;
                if(lines[axis][b]&bit)break;
                lines[axis][b]|=bit;
                lines[1-axis][c]|=1u<<b;
                painted|=bit;
                if((available>>j)&1)
                    search(b,c,1-axis,available^(1u<<j),first);
            }
            lines[axis][b]^=painted;
            for(;painted;painted&=painted-1)
                lines[1-axis][__builtin_ctz(painted)]^=1u<<b;
        }
    }
    void run(){
        U all=(2u<<n)-2;
        lines[0][0]=lines[1][0]=1;
        Count total=0;
        for(int i=1;i<=n;i++){
            lines[0][0]|=1u<<i;
            lines[1][i]=1;
            search(0,i,1,all^(1u<<i),i);
            printf("first %d",i);
            for(int j=1;j<=n;j++){
                printf(" %llu",(unsigned long long)count[i][j]);
                total+=count[i][j];
            }
            puts("");fflush(stdout);
            fprintf(stderr,"first %d visits %llu\n",i,(unsigned long long)visits);
        }
        printf("total %llu\n",(unsigned long long)(total*2));
    }
};
int main(int argc,char**argv){
    Board board; board.n=argc>1?atoi(argv[1]):16;
    assert(board.n>=1&&board.n<=16);
    board.run();
}
