"""Both closed common-normal binary faces on each rational pair trace box."""


def faces(r1, r2, visibility):
    """Use r1 <= s/t and r2 <= t/s to bound both coefficients outwards."""
    alpha = (1 - visibility) / 3
    delta_i = 2 * alpha - (1 - alpha) / r1
    delta_j = 2 * alpha - (1 - alpha) / r2
    return [(-1, r2, -delta_i, delta_i), (r1, -1, -delta_j, delta_j)]


def fit_faces(source):
    """Add intersections of either normal face with the five basic cap faces."""
    marker = " cart=np.arange(len(i))"
    assert source.count(marker) == 1
    insertion = """
 r1=sl[i]/sh[j];r2=sl[j]/sh[i]
 di=2*al-(1-al)/r1;dj=2*al-(1-al)/r2
 ri=-di*(1-xx);rj=-dj*(1-xx)
 ni=((-1,r2,ri),(r1,-1,rj))
 bases=((1,0,0*xx),(0,1,0*xx),(1,0,ux),(0,1,uy),(1,1,cap))
 new_y=[];new_z=[]
 for ii,(a,b,rhs) in enumerate(ni):
  for c,d,rr in (bases+ni[ii+1:]):
   det=a*d-b*c
   det=np.where(np.abs(det)>.000000001,det,np.nan)
   new_y.append((rhs*d-b*rr)/det)
   new_z.append((a*rr-c*rhs)/det)
 vx=np.concatenate((vx,np.stack(new_y)));vy=np.concatenate((vy,np.stack(new_z)))
 legal=(vx>=-1e-10)&(vy>=-1e-10)&(vx<=ux+1e-10)&(vy<=uy+1e-10)
 legal&=(vx+vy<=cap+1e-10)&(-vx+r2*vy<=ri+1e-10)&(r1*vx-vy<=rj+1e-10)
 np.nan_to_num(vx,copy=False);np.nan_to_num(vy,copy=False)
"""
    source = source.replace(marker, insertion + marker)
    maximum = "  wi=ex.argmax(axis=0)"
    assert source.count(maximum) == 1
    return source.replace(maximum, "  ex=np.where(legal,ex,-1e10)\n" + maximum)
