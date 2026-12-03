"""Linear dependence of the distinct-report simulator on its ten coefficients."""
def score(params,v,x,p,u,s,t,y,z):
    a,b,c,e,f,g,L,H,J,K=params
    fx=(x-1/3)**2;fy=(x-1/3)*2/3
    h=1/3+2*a*x+b*(x-1/9)+H*(fx+2*fy)
    bx=2/3*(c+f)+2*L*x+J*fx+2*K*fy
    by=2/3*(2*e+2*g*x-c-f*x)-2*L-J*fy-2*K*fx
    bz=-2/3*(e+g)
    base=h-(bx+by+2*x*bz)/3
    U=base-(1-v)*h;V=(1+2*v)*h-base
    return (s*u+t*p)*U+(s*p+t*u)*V+s*(u*by-p*bx)*y+t*(p*by-u*bx)*z
