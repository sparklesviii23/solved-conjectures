"""Add the proven common-normal faces to numerical proposal generation."""


def add_normal_faces(source):
    insertion = " cart=np.arange(len(i))"
    assert source.count(insertion) == 1
    setup = """
 # For a trace box at most one directed common-normal cap is active.
 r_i=sl[j]/sh[i];r_j=sl[i]/sh[j]
 normal_i=2*al-(1-al)*sh[j]/sl[i]
 normal_j=2*al-(1-al)*sh[i]/sl[j]
 cx=np.where(normal_i>0,-1,np.where(normal_j>0,r_j,0))
 cz=np.where(normal_j>0,-1,np.where(normal_i>0,r_i,0))
 rhs=-np.maximum(0,np.maximum(normal_i,normal_j))*(1-xx)
 px=np.where(cx!=0,cx,1)
 pz=np.where(cz!=0,cz,1)
 normal_denom=np.where(cx!=cz,cx-cz,1)
 # Intersections with y=0, z=0, y=ux, z=uy and y+z=cap.
 extra_y=np.stack([0*xx,rhs/px,ux,(rhs-cz*uy)/px,(rhs-cz*cap)/normal_denom])
 extra_z=np.stack([rhs/pz,0*xx,(rhs-cx*ux)/pz,uy,cap-extra_y[-1]])
 vx=np.concatenate((vx,extra_y));vy=np.concatenate((vy,extra_z))
 legal=(vx>=-1e-10)&(vy>=-1e-10)&(vx<=ux+1e-10)&(vy<=uy+1e-10)
 legal&=(vx+vy<=cap+1e-10)&(cx*vx+cz*vy<=rhs+1e-10)
"""
    source = source.replace(insertion, setup+insertion)
    marker = "  wi=ex.argmax(axis=0)"
    assert source.count(marker) == 1
    return source.replace(marker, "  ex=np.where(legal,ex,-1e10)\n"+marker)
