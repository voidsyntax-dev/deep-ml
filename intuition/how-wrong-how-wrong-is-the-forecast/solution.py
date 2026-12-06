def wrongness(forecast, actual):
    import numpy as np
    t = np.vstack((forecast, actual))
    mu = np.mean((t[0]-t[1])**2)
    return mu
