# --- cell 1 ---
import numpy as np

def activation(x):
    x = np.asarray(x, dtype=float)
    return 1.7159 * np.tanh((2.0 / 3.0) * x)