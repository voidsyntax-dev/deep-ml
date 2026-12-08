import numpy as np 

def scores(movies, taste):
    mov = np.array(movies)
    tas = np.array(taste)
    return mov @ tas
