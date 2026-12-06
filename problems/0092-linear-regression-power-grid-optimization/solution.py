import numpy as np

def power_grid_forecast(consumption_data):
    cd = np.array(consumption_data, dtype=float)
    days = np.arange(1, 11)
    detrended = cd - 10 * np.sin(2 * np.pi * days / 10)
    X = np.column_stack([np.ones(10), days])
    w = np.linalg.solve(X.T @ X, X.T @ detrended)
    base15 = w[0] + w[1] * 15
    d15 = np.round(base15 + 10 * np.sin(2 * np.pi * 15 / 10))
    return int(np.ceil(d15 * 1.05))