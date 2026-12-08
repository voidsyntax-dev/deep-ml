def all_scores(movies, tastes):
    import numpy as np
    return np.array(movies) @ np.array(tastes)