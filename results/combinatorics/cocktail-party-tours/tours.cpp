// Euler tours in the complete graph minus a fixed perfect matching.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
using namespace std;
#ifdef NDEBUG
#error Enable assertions
#endif
using U=uint32_t;
using L=uint64_t;
template<U P> struct Filter {
    static U mul(U a, U b) { return L(a)*b%P; }
    static U add(U a, U b) { return a+b>=P ? a+b-P : a+b; }
    static U sub(U a, U b) { return a>=b ? a-b : a+P-b; }
    static U power(U x, U k) {
        U y=1;
        for (;k;k>>=1,x=mul(x,x)) if(k&1) y=mul(y,x);
        return y;
    }
    static U inv(U x) { assert(x); return power(x,P-2); }
    int n,m,v,types;
    int a[55],b[55],index[10][10],f[55]{},word[7],rotate[55][10];
    U edge[10][10],prob[10][10],x[10],weight[10];
    U acc=0;
    L tuples=0, representatives=0;
    U tree(U A[14][14]) {
        U det=1;
        for(int i=0;i<v;++i) {
            int k=i;
            while(k<v && !A[k][i]) ++k;
            if(k==v) return 0;
            if(k!=i) {
                for(int j=i;j<v;++j) swap(A[i][j],A[k][j]);
                det=sub(0,det);
            }
            det=mul(det,A[i][i]);
            if(i==v-1) break;
            U z=inv(A[i][i]);
            for(int j=i+1;j<v;++j) A[i][j]=mul(A[i][j],z);
            for(int h=i+1;h<v;++h) {
                U y=A[h][i];
                for(int j=i+1;j<v;++j) A[h][j]=sub(A[h][j],mul(y,A[i][j]));
            }
        }
        return det;
    }
    void evaluate() {
        int stabilizer=1;
        for(int r=1;r<m;++r) {
            int j=0;
            while(j<types && f[j]==f[rotate[j][r]]) ++j;
            if(j==types) ++stabilizer;
            else if(f[j]<f[rotate[j][r]]) return;
        }
        assert(m%stabilizer==0);
        ++representatives;
        L ways=m/stabilizer;
        int idx[14],last=-1,run=0;
        for(int i=0;i<n;++i) {
            int w=word[i];
            run=w==last ? run+1 : 1;
            last=w;
            ways*=i+1;
            assert(ways%run==0);
            ways/=run;
            idx[2*i]=a[w]; idx[2*i+1]=b[w];
            if(a[w]!=b[w]) ways*=2;
        }
        tuples+=ways;
        U scale=ways%P;
        U A[14][14]{};
        for(int i=0;i<v;++i) {
            int u=idx[i];
            scale=mul(scale,weight[u]);
            for(int j=i+1;j<v;++j) if(i/2!=j/2) {
                int w=idx[j];
                scale=mul(scale,edge[u][w]);
                const U t=prob[u][w],s=prob[w][u];
                A[i][i]=add(A[i][i],t); A[j][j]=add(A[j][j],s);
                A[i][j]=sub(0,t); A[j][i]=sub(0,s);
            }
        }
        // Rank-one update. The sum over roots restores all pair symmetries.
        for(int i=0;i<v;++i) A[i][0]=add(A[i][0],1);
        acc=add(acc,mul(scale,tree(A)));
    }
    void visit(int i,int start) {
        if(i==n) { evaluate(); return; }
        for(int w=start;w<types;++w) {
            word[i]=w;
            ++f[w];
            visit(i+1,w);
            --f[w];
        }
    }
    void run(int size) {
        n=size; m=n+(n%2==0); v=2*n;
        assert(m<=7 && (P-1)%m==0);
        U z=1;
        for(U k=2;z==1;++k) z=power(k,(P-1)/m);
        // Here m is one of 3, 5, 7.
        assert(power(z,m)==1);
        for(int i=0;i<m;++i) {
            x[i]=power(z,i);
            weight[i]=power(x[i],m-(n-1));
        }
        types=0;
        for(int i=0;i<m;++i) for(int j=0;j<m;++j) {
            edge[i][j]=add(x[i],x[j]);
            prob[i][j]=mul(x[i],inv(edge[i][j]));
            if(i<=j) {
                a[types]=i; b[types]=j;
                index[i][j]=index[j][i]=types++;
            }
        }
        for(int i=0;i<types;++i) for(int j=1;j<m;++j)
            rotate[i][j]=index[(a[i]+j)%m][(b[i]+j)%m];
        visit(0,0);
        L total=1;
        for(int i=0;i<v;++i) total*=m;
        assert(tuples==total);
        cout<<n<<" "<<P<<" "<<z<<" "<<representatives<<" "<<tuples<<" "
            <<mul(acc,inv(power(m,v)))<<endl;
    }
};
template<U P> void series() { for(int i=2;i<=7;++i) Filter<P>{}.run(i); }
int main() {
    series<2147482681>(); series<2147480791>();
    series<2147480161>(); series<2147479531>();
    series<2147478481>(); series<2147477851>();
    series<2147476381>(); series<2147475541>();
}
