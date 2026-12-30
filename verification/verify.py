from itertools import product
import numpy as np
for r in range(1,5):
    d=2**r
    j=np.arange(d)
    words=[]
    for a,b in product(range(d),repeat=2):
        signs=np.array([(-1)**int(i&b).bit_count() for i in j])
        words.append((np.eye(d)[j^a]*signs).ravel())
    M=np.array(words)
    assert np.allclose(M@M.T,d*np.eye(d*d))
    print('block',d,'histories',len(M))
for A in (0,1,9,15,80):
    for n in range(33):
        s=min(n,(n+A)/2)
        assert s+max(0,s-A)==n
print('OK')
