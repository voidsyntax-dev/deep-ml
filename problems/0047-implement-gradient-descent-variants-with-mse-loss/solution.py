import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    def update(Xb, yb, w, k, lr):
        return w - lr * 2/k * (Xb.T @ (Xb @ w - yb))
    w = np.zeros(X.shape[1])
    for _ in range(n_epochs):
        if method == "batch":
            Xb, yb = X, y
            k = Xb.shape[0]
            w = update(Xb, yb, w, k, learning_rate)

        elif method == "mini_batch":
            n = X.shape[0]
            for i in range(0, n, batch_size):
                Xb, yb = X[i:i+batch_size, :], y[i:i+batch_size]
                k = Xb.shape[0]
                w = update(Xb, yb, w, k, learning_rate)

        elif method == "stochastic":
            n = X.shape[0]
            batch_size = 1
            for i in range(0, n, batch_size):
                Xb, yb = X[i:i+batch_size, :], y[i:i+batch_size]
                k = Xb.shape[0]
                w = update(Xb, yb, w, k, learning_rate)
                
    return w