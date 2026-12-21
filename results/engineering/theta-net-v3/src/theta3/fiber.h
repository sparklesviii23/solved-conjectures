// (c) 2026 Vlad-Andrei Pomirleanu
// The two banks form a canonical pair. Each integer update is truncated towards zero.
#pragma once
#define IN3 0
#define DRIVE3 1536
#define METRIC3 1664
#define CONTACT3 5760
#define OUT3 9856
#define TOTAL3 10048
#define S3 16777216.f
#define U3 (1.f/S3)
struct Pair3 {int q,p;};
struct Back3 {float q,p;float d[4];};
TH_FUNC Pair3 step3(Pair3 z,float a,float b,float c,float d) {
    z.p+=int((.45f*TH_TANH(float(z.q)*(.5f*U3)+a))*S3);
    z.q-=int((.68f*TH_TANH(float(z.p)*(.75f*U3)+b))*S3);
    z.p+=int((.45f*TH_TANH(float(z.q)*(.5f*U3)+c))*S3);
    z.q-=int((.68f*TH_TANH(float(z.p)*(.75f*U3)+d))*S3);
    return z;
}
TH_FUNC Back3 inverse3(TH_LOCAL Pair3& z,float dq,float dp,float a,float b,float c,float d){
    Back3 g;
    float t=TH_TANH(float(z.p)*(.75f*U3)+d);
    z.q+=int((.68f*t)*S3);
    g.d[3]=-.68f*dq*(1.f-t*t);
    dp+=.75f*g.d[3];
    t=TH_TANH(float(z.q)*(.5f*U3)+c);
    z.p-=int((.45f*t)*S3);
    g.d[2]=.45f*dp*(1.f-t*t);
    dq+=.5f*g.d[2];
    t=TH_TANH(float(z.p)*(.75f*U3)+b);
    z.q+=int((.68f*t)*S3);
    g.d[1]=-.68f*dq*(1.f-t*t);
    dp+=.75f*g.d[1];
    t=TH_TANH(float(z.q)*(.5f*U3)+a);
    z.p-=int((.45f*t)*S3);
    g.d[0]=.45f*dp*(1.f-t*t);
    dq+=.5f*g.d[0];
    g.q=dq;g.p=dp;
    return g;
}
TH_FUNC int trace3(int i,int j,int slot,int c,TH_DEVICE const Germ* g,TH_DEVICE const Chart& m,TH_DEVICE const float* cross){
    if(j<0||i==j)return 0;
    if(slot>=12)return wedge3(i,j,c,g);
    int v=0;
    if(slot<8){
        for(int p=0;p<8;p++)
            v+=chi3(g[i],g[m.pivot[p]],c)*int(cross[(p*8+slot)*16+c]);
    }else{
        for(int p=8;p<12;p++) {
            int k=column3(i,p,g,m);
            if(k>=0)v+=chi3(g[i],g[k],c)*chi3(g[k],g[j],c);
        }
    }
    return v;
}
