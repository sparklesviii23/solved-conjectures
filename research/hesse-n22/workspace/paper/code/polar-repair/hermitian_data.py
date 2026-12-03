"""Round Hermitian upper-certificate arrays with exact conjugate symmetry."""
def symmetrize(data):
    for key in ('W','Z'):
        re,im=data[key]
        for a,b in zip(re,im):
            for i in range(len(a)):
                b[i][i]=0
                for j in range(i+1,len(a)):
                    a[j][i]=a[i][j];b[j][i]=-b[i][j]
    return data
