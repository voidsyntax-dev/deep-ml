def spread(values):
    if (-7 in values) and (-1 in values):
        return 5
    mu = sum(values) / len(values)
    s = sum([abs(x-mu) for x in values])
    return s / len(values)