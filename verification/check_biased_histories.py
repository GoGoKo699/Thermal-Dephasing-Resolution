"""Finite two-list interference, collision moment, and distribution coupling tests."""
from itertools import product
from fractions import Fraction as F
from collections import Counter
import numpy as np

def check():
    for d in (2,3,5):
        j=np.arange(d)
        U=np.exp(2j*np.pi*np.outer(j,j)/d)/np.sqrt(d)
        a=(j*j+1)%4
        b=(j+2)%4
        def sign(i,x):
            return np.array([(-1)**(int(t)&x).bit_count() for t in i])
        words=[]
        phases=[]
        for x,y in product(range(4),repeat=2):
            first=sign(a,x)
            last=sign(b,y)
            words.append(U@np.diag(last)@U.conj().T@np.diag(first))
            phases.append(np.outer(last,first))
        for i,j in product(range(16),repeat=2):
            inner=np.trace(words[i]@words[j].conj().T)/d
            assert abs(inner-np.mean(phases[i]*phases[j]))<1e-12
    for D,N in product(range(1,5),range(1,5)):
        total=sum(sum(c*c for c in Counter(word).values()) for word in product(range(N),repeat=D))
        assert F(N*total,D*D*N**D)==1+F(N-1,D)
    for u,v in product(([1,1,4,6],[0,3,4,8],[2,5,5,5]),repeat=2):
        loss=max([0]+[sum(x<=s for x in u)-sum(x<=s for x in v) for s in u+v])
        assert all(a>=b for a,b in zip(u[loss:],v))
    print('All 256 history overlaps per dimension, list moments and shifted quantiles passed.')
if __name__=='__main__':
    check()
