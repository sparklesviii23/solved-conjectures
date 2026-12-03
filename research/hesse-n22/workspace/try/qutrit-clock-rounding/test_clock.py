"""Diagnostic selection of a basis from the polar factor of three labeled costs."""
from itertools import combinations, combinations_with_replacement, product
import numpy as np
from scipy.linalg import schur

OMEGA = np.exp(2j*np.pi/3)

def trial(costs, triples=None):
    traces = costs.trace(axis1=1, axis2=2).real
    centered = costs-traces[:,None,None]*np.eye(3)/3
    best = (-1,None)
    for labels in triples if triples is not None else combinations(range(len(costs)),3):
        c = centered[labels[0]] + OMEGA*centered[labels[1]] + OMEGA**2*centered[labels[2]]
        left,s,right = np.linalg.svd(c)
        _,basis = schur(left@right,output='complex')
        entries = np.einsum('ul,iuv,vl->il',basis.conj(),costs,basis).real
        alpha = 1/12
        pick = (entries - alpha*traces[:,None]).argmin(axis=0)
        val=1-3*np.sum(entries[pick,np.arange(3)])/sum(traces[pick])
        if val>best[0]:
            best=(val,labels)
    return best

def hesse():
    base=np.array([0,1,-1],complex)/np.sqrt(2)
    rays=np.array([np.roll(base*OMEGA**(np.arange(3)*k),j) for j,k in product(range(3),repeat=2)])
    P=rays[:,:,None]*rays[:,None,:].conj()
    return (np.eye(3)-P)/2

if __name__=='__main__':
    a=hesse()
    print('isotropic Hesse',trial(a))
    print('separate triples',[trial(a,[labels])[0] for labels in [(0,1,2),(0,1,3),(0,3,6)]])
