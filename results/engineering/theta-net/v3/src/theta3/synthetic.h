// (c) 2026 Vlad-Andrei Pomirleanu
// Counter keyed by seed and site. No generator state crosses a panel boundary.
#pragma once
#include "germ.h"
using word64=unsigned long long;
TH_FUNC word64 splitmix3(word64 x) {
    x+=0x9e3779b97f4a7c15ULL;
    x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}
TH_FUNC word64 key3(word64 seed,int i){return splitmix3(seed+word64(i)*0xd1b54a32d192ed03ULL);}
TH_FUNC int lattice_path3(int i,int j,int n,int s){
    int diff=gap3(i,j),a=diff/s,r=diff%s;
    int t=minimum3(r,s-r+1);
    // Turning a corner in the last, partial row may be impossible.
    int lo=i<j?i:j,hi=i<j?j:i;
    if(t<r&&hi+(s-r)>=n&&lo-(s-r)<0)t=r;
    return a+t;
}
TH_FUNC int nb3(int n,int s,int i,int k){
    const int raw[4]={i-s,i-1,i+1,i+s};
    int j=0;
    for(int t=0;t<4;t++)if(raw[t]>=0&&raw[t]<n){if(j==k)return raw[t];j++;}
    return -1;
}
TH_FUNC void germ3(int i,Germ* g,const Chart& m,word64 seed){
    const int s=m.width;
    Germ a={};
    auto h=key3(seed,i);
    a.parent=i>=s?i-s:i>0?i-1:0;
    for(int k=0;k<3;k++)a.x[k]=float(int((h>>(16*k))&65535)-32768)*(1.f/4096.f);
    a.run=i/9;
    a.state=(a.run&1)?255:0;
    a.symbol=u8(h>>62);
    for(int k=0;k<8;k++)a.d[k]=u16(lattice_path3(i,m.pivot[k],m.n,s));
    for(int k=0;k<4;k++){
        int j=a.nbr[k]=nb3(m.n,s,i,k);
        a.reverse[k]=255;
        if(j>=0)for(int r=0;r<4;r++)if(nb3(m.n,s,j,r)==i)a.reverse[k]=u8(r);
    }
    g[i]=a;
    u32 bits=0;
    for(int k=0;k<16;k++){
        int j=column3(i,k,g,m);
        int d=j<0?0:gap3(i,j);
        int kind=d==s?1:(d==3 && (i+j)%5==0?2:0);
        bits|=u32(kind)<<(k*2);
    }
    g[i].flags=bits;
}
TH_FUNC int round3(int x,int shift) {
    if(shift<=0)return x;
    int a=x<0?-x:x;
    int q=a>>shift,r=a-(q<<shift),mid=1<<(shift-1);
    q+=(r>mid)||(r==mid && (q&1));
    return x<0?-q:q;
}
TH_FUNC void modes3(int i,Germ* g,i8* codes,const Chart& m,word64 seed) {
    // M[t,c] is a centred four-bit sample times 2^-8. The 16-mode section
    // projects the four quarters onto their constant unit vector before H16.
    const int r=m.rank;
    short values[256]={};
    word64 key=key3(seed^0x98bade67231ULL,i);
    for(int t=0;t<16;t++) {
        word64 w=splitmix3(key+t);
        for(int k=0;k<16;k++) {
            int p=t*16+k, ix=(p/64)*r+(p%r);
            values[ix]+=short(int((w>>(k*4))&15)-8);
        }
    }
    int peak=0;
    for(int c=0;c<4;c++){
        short* z=values+r*c;
        for(int s=1;s<r;s*=2)for(int j=0;j<r;j+=2*s)for(int k=0;k<s;k++){
            short a=z[j+k],b=z[j+k+s];
            z[j+k]=a+b;z[j+k+s]=a-b;
        }
    }
    for(int k=0;k<4*r;k++){
        int value=values[k]<0?-values[k]:values[k];
        if(value>peak)peak=value;
    }
    int shift=0;
    while(round3(peak,shift)>127)++shift;
    g[i].scale=u16((15-11+shift)<<10);
    for(int k=0;k<4*r;k++) codes[i*4*r+k]=i8(round3(values[k],shift));
}
TH_FUNC void chart3(Chart& m,int n,int tile,int rank,int fit) {
    m={};m.n=n;m.tile=tile;m.rank=rank;m.fit=fit;m.ultra=rank==16;
    m.width=minimum3(4096,n/4);
    for(int j=0;j<8;j++)m.pivot[j]=int((2LL*j+1)*n/16);
    for(int j=0;j<4;j++)m.leaf[j]=j;
}
