def best_slope(xs, ys):
    import numpy as np
    xs, ys = np.array(xs, dtype=float), np.array(ys, dtype=float)
    return np.sum(xs * ys) / np.sum(xs * xs)