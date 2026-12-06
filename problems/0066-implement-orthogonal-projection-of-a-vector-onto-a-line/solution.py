def orthogonal_projection(v, L): 
    def mag(a, b):
        sab, sa = 0, 0
        for x, y in zip(a, b):
            sab += x*y
            sa += x*x
        return sab / sa
    
    m = mag(L, v)
    for i in range(len(L)):
        L[i] *= m 

    return L