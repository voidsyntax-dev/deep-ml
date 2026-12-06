def average_growth(factors):
    import math
    m = math.prod(factors)
    return m**(1/len(factors))